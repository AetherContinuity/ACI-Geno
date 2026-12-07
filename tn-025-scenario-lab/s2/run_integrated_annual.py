"""Historical chronological screening; not calibrated or optimized dispatch.
Input is the existing annual baseline JSON (verified weather/price alignment upstream).
Run with --hours 168 for a smoke test, omit for all 8784 hours.
"""
import argparse,json
from pathlib import Path
from datetime import datetime,timedelta
from dataclasses import replace
from integrated_hour import Snapshot,hour
from diagnostic_ledger import source_rows, storage_row, electricity_row
from diagnostic_validation import validate_source, validate_storage
from predictive import reserve_target
from commitment import Limits
from engine_fleet import Fleet
from s1_chemical_storage import ChemicalStorage
from s1_synthesis import Synthesis
from s1_electrochemistry import Cell,plant_point
from s1_chp_units import unit_offers
from s1_hourly import kuopio_upper_bound_offers,kuopio_storage_config,HAAPANIEMI_SOURCE,ELECTRIC_BOILER_SOURCE
from heat_balance.types import HeatBalanceConfig

def main():
    a=argparse.ArgumentParser()
    a.add_argument("baseline");a.add_argument("output")
    a.add_argument("--hours",type=int,default=8784)
    a.add_argument("--engine-prices",type=float,nargs="+",default=[70,100,150,200])
    a.add_argument("--import-limit",type=float,default=None,help="Explicit import cap MW; default no binding artificial cap")
    a.add_argument("--return-offset",type=float,default=0.)
    a.add_argument("--capture-fraction",type=float,default=.9)
    a.add_argument("--co2-buffer-tonnes",type=float,default=300.)
    a.add_argument("--capture-sweep",action="store_true")
    a.add_argument("--technology",choices=["pem","alk","pa","soec"],default=None)
    a.add_argument("--steam-capacity",type=float,default=10.)
    a.add_argument('--engine-units',type=int,default=0)
    a.add_argument('--unavailable-engines',type=int,default=0)
    a.add_argument('--hp-steam-limit',type=float,default=0.)
    a.add_argument("--volaghy-heat-mw",type=float,default=0.)
    a.add_argument("--mustakorpi-heat-mw",type=float,default=0.)
    a.add_argument("--smr-heat-mw",type=float,choices=[0.,50.,100.,150.],default=0.)
    a.add_argument("--harvest-hours",type=int,default=0)
    a.add_argument("--harvest-order",choices=("before","between"),default="before")
    a.add_argument("--stress-hours",type=int,default=0)
    a.add_argument("--stress-import-mw",type=float,default=None,help="Explicit import cap for stress experiment")
    a.add_argument("--stress-price-floor",type=float,default=0.)
    a.add_argument("--storage-sweep-gwh",type=float,nargs="+")
    a.add_argument("--engine-policy",choices=["price","deficit","reserve","predictive"],default="price")
    a.add_argument("--initial-stock-gwh",type=float)
    a.add_argument("--scale-chain",action="store_true")
    a.add_argument("--chain-scale",type=float,default=None)
    a.add_argument("--electrolyser-capacity-mw",type=float,default=None)
    a.add_argument("--methanation-kg-h",type=float,default=None)
    a.add_argument("--electric-growth",type=float,default=0.)
    a.add_argument("--warmup-year",action="store_true")
    a.add_argument("--observed-two-years",action="store_true")
    a.add_argument("--reserve-up-bid",type=float)
    a.add_argument("--reserve-up-share",type=float,default=.1)
    a.add_argument("--reserve-down-bid",type=float)
    a.add_argument("--reserve-down-share",type=float,default=.1)
    a.add_argument("--dynamic-reserve-bids",action="store_true")
    a.add_argument("--network-buffer-mwh",type=float,default=0.)
    a.add_argument("--network-buffer-mw",type=float,default=10.)
    a.add_argument("--heat-control",choices=("price","recovery","predictive"),default="price")
    a.add_argument("--diagnostics",action="store_true")
    a.add_argument("--stress-start",default=None,help="K-TALVI: fixed ISO UTC start of stress window instead of max-heat selection")
    a.add_argument("--release-signal",default=None,help="K-TALVI v0.3: CSV timestamp_utc,flag; flag=1 releases reserve (engines full, no reserve floor)")
    args=a.parse_args()
    if args.stress_hours and args.stress_import_mw is None:
        a.error("--stress-hours requires explicit --stress-import-mw")
    if args.import_limit is None: args.import_limit=1e9  # numerical nonbinding ceiling, not network capacity
    if args.stress_import_mw is None: args.stress_import_mw=args.import_limit
    if not 0<=args.network_buffer_mwh<=1000 or not 0<=args.network_buffer_mw<=100: raise ValueError("network buffer limits")
    down_market={}
    if args.reserve_down_bid is not None:
        assert 0<=args.reserve_down_share<=1
        root=Path(__file__).resolve().parents[1]/"evidence"
        prices={datetime.fromisoformat(r["startTime"]):r["value"] for r in json.loads(next((root/"raw/fingrid/2024").glob("106_*.json")).read_text())}
        for f in (root/"derived/fingrid-mfrr-energy-2024").glob("part-*.json"):
            for m in json.loads(f.read_text()):
                t=datetime.fromisoformat(m["start_time"])
                if m["status"]=="observed" and t in prices: down_market[t]=(prices[t],-m["dataset_33_down_regulation_mwh_per_h"])
    market={}
    if args.reserve_up_bid is not None:
        assert 0<=args.reserve_up_share<=1
        root=Path(__file__).resolve().parents[1]/"evidence"
        prices={datetime.fromisoformat(r["startTime"]):r["value"] for r in json.loads(next((root/"raw/fingrid/2024").glob("244_*.json")).read_text())}
        for f in (root/"derived/fingrid-mfrr-energy-2024").glob("part-*.json"):
            for m in json.loads(f.read_text()):
                t=datetime.fromisoformat(m["start_time"])
                if m["status"]=="observed" and t in prices: market[t]=(prices[t],m["dataset_34_up_regulation_mwh_per_h"])
    if args.observed_two_years and args.warmup_year: raise ValueError("choose observed or replay")
    if not 0<=args.electric_growth<=2: raise ValueError("growth")
    if args.scale_chain and (not args.technology or args.engine_units<1): raise ValueError("scaled chain requires technology and fleet")
    if args.chain_scale is not None and (not args.scale_chain or not 0 < args.chain_scale <= 10): raise ValueError("invalid explicit chain scale")
    scale=args.chain_scale if args.chain_scale is not None else args.engine_units/4 if args.scale_chain else 1.
    for v in (args.electrolyser_capacity_mw,args.methanation_kg_h):
        if v is not None and not 0 < v < 100000: raise ValueError("invalid PtX capacity")
    discharge=145. if not args.scale_chain else args.engine_units*18.434/.502
    if args.storage_sweep_gwh and not all(0<v<1000 for v in args.storage_sweep_gwh): raise ValueError("storage sweep")
    if not 0<=args.stress_hours<=args.hours or not 0<=args.stress_import_mw<=args.import_limit or not 0<=args.stress_price_floor<1e6: raise ValueError("stress parameters")
    if not all(0<=v<1e6 for v in (args.volaghy_heat_mw,args.mustakorpi_heat_mw)): raise ValueError("invalid external heat")
    fleet=Fleet(units=args.engine_units) if args.engine_units else None
    rows=json.loads(Path(args.baseline).read_text())["rows"]
    release=set()
    if args.release_signal:
        import csv as _csv
        with open(args.release_signal) as _f:
            release={datetime.fromisoformat(r["timestamp_utc"].replace("Z","+00:00")) for r in _csv.DictReader(_f) if r["flag"]=="1"}
    series=[r for r in rows if r["mode"]=="D0_B_exit"]
    if args.observed_two_years: args.hours=17544
    if len(series)!=(17544 if args.observed_two_years else 8784) or not 1<=args.hours<=len(series): raise ValueError("coverage")
    times=[datetime.fromisoformat(r["timestamp"]) for r in series]
    if any(b-a!=timedelta(hours=1) for a,b in zip(times,times[1:])): raise ValueError("chronology")
    if args.warmup_year:
        if args.hours!=8784: raise ValueError("warmup requires full year")
        series=series+[dict(r,timestamp=(datetime.fromisoformat(r["timestamp"])+timedelta(days=366)).isoformat()) for r in series]
        times=[datetime.fromisoformat(r["timestamp"]) for r in series]
        args.hours=len(series)
    # Same retrospective cold-window selection as S1; not a forecast.
    start=max(range(8784 if args.warmup_year or args.observed_two_years else 0,args.hours-args.stress_hours+1),key=lambda j:sum(r["heat_demand"] for r in series[j:j+args.stress_hours])) if args.stress_hours else 0
    if args.stress_start:
        if not args.stress_hours: raise ValueError("--stress-start requires --stress-hours")
        fixed=datetime.fromisoformat(args.stress_start)
        if fixed not in times or times.index(fixed)+args.stress_hours>args.hours: raise ValueError("stress window outside series")
        start=times.index(fixed)
    # Recover service demand from baseline net import, excluding heat-production effects.
    units=unit_offers()
    base=tuple(o for o in kuopio_upper_bound_offers() if o.source!=HAAPANIEMI_SOURCE)
    nominal=units+base
    by_name={o.source:o for o in nominal}
    def demand(r):
        q=r["heat"]
        return (1+args.electric_growth)*(r["net_import_requirement"]-q.get(ELECTRIC_BOILER_SOURCE,0)+sum(q.get(o.source,0)*o.coupled_electricity_mw/o.available_mwth for o in units))
    cell=Cell("PEM",12000,1,333,1.23,1.48,.00012,.08,.001,.98,500,2000)
    p=plant_point(cell,2000,temperature_k=333,rectifier_efficiency=.96,auxiliary_mw=.5,heat_available_mw=0)
    results=[]
    cases=[(True,0,0,1e99),(False,0,0,1e99)]+[(retain,capacity,fill,price) for retain,capacity in [(True,10400),(False,10400),(False,24266.6667),(False,48533.3333)] for fill in (0.,.5) for price in args.engine_prices]
    if args.storage_sweep_gwh:
        cases=[(False,0,0,1e99)]+[(False,v*1000,.5,price) for v in args.storage_sweep_gwh for price in args.engine_prices]
    if args.capture_sweep:
        cases=[(False,24266.6667,.5,price) for price in args.engine_prices]
    cases=[(*case,f) for case in cases for f in ([0.,.25,.5,.75,.9] if args.capture_sweep else [args.capture_fraction])]
    for retain,capacity,fill,engine_price,capture_fraction in cases:
        initial=min(capacity,args.initial_stock_gwh*1000) if capacity and args.initial_stock_gwh is not None else capacity*fill
        state=Snapshot(methane_mwh=initial)
        ledger=[]
        observed=[]
        network_stock=0.
        recovery_history=[]
        for i,r in enumerate(series[:args.hours]):
            offers=tuple(o for o in units if times[i].month not in (6,7,8) and (retain or o.source!="haapaniemi_2"))+tuple(replace(o,available_mwth=60.) if o.source==ELECTRIC_BOILER_SOURCE else o for o in base)
            # Explicit delivered-grade heat sensitivity; no implied project or heat pump.
            external=tuple(replace(offers[0],source=name,available_mwth=q,coupled_electricity_mw=0.,fuel_mw_lhv=0.,electricity_mw_per_mwth=0.) for name,q in (("volaghy_heat",args.volaghy_heat_mw),("mustakorpi_heat",args.mustakorpi_heat_mw),("smr_heat",args.smr_heat_mw)) if q>0)
            offers=external+offers
            priority=[o.source for o in offers]
            # Fixed priority is a physical screening policy, not cost optimization.
            config=HeatBalanceConfig(kuopio_storage_config(),None,("satama_recovered",))
            summer=times[i].month in (6,7,8)
            supply_c=75. if summer else 100.
            return_c=(45. if summer else 50.)+args.return_offset
            if args.harvest_hours and (not args.stress_hours or start<args.harvest_hours or start+args.stress_hours+args.harvest_hours>args.hours): raise ValueError("harvest window outside series")
            split=start+args.stress_hours//2
            harvest=(start-args.harvest_hours<=i<start if args.harvest_order=="before" else split<=i<split+args.harvest_hours) if args.harvest_hours else False
            stressed=(start<=i<start+args.stress_hours+(args.harvest_hours if args.harvest_order=="between" else 0)) and not harvest
            spot=5.18 if harvest else max(r["spot"],args.stress_price_floor) if stressed else r["spot"]
            limit=args.stress_import_mw if stressed else args.import_limit
            target=reserve_target(observed,capacity,seasonal_floor=.8 if times[i].month in (10,11,12,1,2,3) else .25) if args.engine_policy=="predictive" else capacity*.5 if args.engine_policy=="reserve" else 0.
            up_bid,down_bid=args.reserve_up_bid,args.reserve_down_bid
            if args.dynamic_reserve_bids and capacity:
                fill=state.methane_mwh/capacity
                up_bid,down_bid=next((u,d) for ceiling,u,d in ((.15,500,50),(.35,300,30),(.60,150,20),(.90,100,0),(2.,100,-20)) if fill<ceiling)
            mp,mq=market.get(times[i],(None,0.))
            reserve_request=min(mq*args.reserve_up_share,args.engine_units*18.434) if capacity and mp is not None and mp>=up_bid and not stressed else 0.
            dp,dq=down_market.get(times[i],(None,0.))
            down_request=min(dq*args.reserve_down_share,args.electrolyser_capacity_mw or 0.) if capacity and dp is not None and dp<=down_bid and not stressed and not reserve_request else 0.
            kwargs=dict(spot=spot,heat_demand=r["heat_demand"],electric_demand=demand(r),
                offers=offers,heat_priority=priority,heat_config=config,
                storage=ChemicalStorage("methane",capacity,target,0,100*scale,discharge),
                reactor=Synthesis("CH4",args.methanation_kg_h if args.methanation_kg_h is not None else 1000*scale,.3,.5,1),
                engine_limits=Limits(fleet.unit_mw*fleet.minimum_fraction,fleet.unit_mw*args.engine_units,fleet.unit_mw*args.engine_units,1,1,1) if fleet else Limits(13,65,65,1,1,1),fleet=fleet,unavailable_engines=args.unavailable_engines,hp_steam_limit_t_h=args.hp_steam_limit,
                hydrogen_capacity=p["hydrogen_kg_h"]*24*scale if capacity else 0,
                co2_capacity=args.co2_buffer_tonnes*1000*scale if capacity else 0,hydrogen_rate=p["hydrogen_kg_h"],
                electrolyser_mw=((args.electrolyser_capacity_mw if args.electrolyser_capacity_mw is not None else 30.*scale) if args.technology and capacity else p["ac_mw"] if not args.technology else 0.),technology=args.technology if capacity else None,steam_capacity_mwh=args.steam_capacity,co2_in=3000*scale if capacity and times[i].hour<16 else 0,
                biomethane_in=0,price_threshold=100,engine_price=engine_price,
                electrolyser_heat_mw=p["heat_rejection_mw"] if not args.technology else 0.,supply_c=supply_c,return_c=return_c,capture_fraction=capture_fraction,import_limit=limit,emergency=stressed and limit<args.import_limit,release=times[i] in release,engine_policy="reserve" if args.engine_policy=="predictive" else args.engine_policy,export_limit=1e6)
            x=hour(state,reserve_down_request_mw=down_request,reserve_request_mw=reserve_request,**kwargs)
            network_loss=network_stock*.002
            network_open=network_stock-network_loss
            network_flow=0.
            if args.network_buffer_mwh:
                cap=args.network_buffer_mwh*(.5 if times[i].month in (12,1,2) else 1.)
                flow=min(args.network_buffer_mw,max(0.,cap-network_open)) if spot<=20 and not stressed else -min(args.network_buffer_mw,network_open,r["heat_demand"]) if spot>=100 or stressed else 0.
                if args.heat_control!="price":
                    surplus=x["heat"].rejected_by_source_mwth.get("satama_recovered",0.)
                    reserve_room=min(cap,sum(recovery_history[-6:])) if args.heat_control=="predictive" else 0.
                    if surplus>1e-8:
                        flow=min(args.network_buffer_mw,surplus,max(0.,cap-network_open))
                    elif flow>0:
                        flow=min(flow,max(0.,cap-network_open-reserve_room))
                    if flow<0 and x["heat"].rejected_by_source_mwth.get("satama_recovered",0.)>1e-8: flow=0.
                if flow:
                    trial=hour(state,reserve_down_request_mw=down_request,reserve_request_mw=reserve_request,**dict(kwargs,heat_demand=r["heat_demand"]+flow))
                    if trial["heat"].unmet_heat_mwth<=1e-8 and trial["power"].unmet_mw<=x["power"].unmet_mw+1e-8:
                        x=trial
                        network_flow=flow
            recovery_history.append(x["heat"].rejected_by_source_mwth.get("satama_recovered",0.))
            network_stock=network_open+network_flow
            assert -1e-8<=network_stock<=args.network_buffer_mwh+1e-8
            up_response=down_response=net_response=0.
            if reserve_request or down_request:
                counterfactual=hour(state,**dict(kwargs,heat_demand=r["heat_demand"]+network_flow))
                net_response=(x["engine_output"]["electricity_mwh"]-x["ptx_mwh"])-(counterfactual["engine_output"]["electricity_mwh"]-counterfactual["ptx_mwh"])
                up_response=min(reserve_request,max(0.,net_response))
                down_response=min(down_request,max(0.,-net_response))

            h=x["heat"]; power=x["power"]
            diagnostic=None
            if args.diagnostics:
                sources=source_rows(x["diagnostic_offers"],x["diagnostic_selected"],h,1.)
                stores={"methane":storage_row(state.methane_mwh,x["storage"]["accepted_mwh"],x["storage"]["used_mwh"],x["storage"]["loss_mwh"],x["methane_mwh"]),
                        "network":storage_row(network_open+network_loss,max(0.,network_flow),max(0.,-network_flow),network_loss,network_stock)}
                for v in sources.values(): validate_source(v)
                for v in stores.values(): validate_storage(v)
                diagnostic=dict(schema_version="K00.1",timestamp_utc=times[i].isoformat(),duration_h=1.,sources=sources,storage=stores,economics=electricity_row(power,spot,1.),generation_mwh=x["diagnostic_generation_mw"],rule_triggered=None,rule_effective=None,binding_constraint=None)
            observed.append(max(0.,power.unmet_mw+x["engine_output"]["electricity_mwh"] if stressed else power.unmet_mw))
            state=Snapshot(x["hydrogen_kg"],x["co2_kg"],x["methane_mwh"],h.storage.closing_mwhth if h.storage else 0.,x["engine"],x["electrolysis"],x["steam_mwh"])
            ledger.append(dict(network_stock_mwh=network_stock,network_flow_mwh=network_flow,network_loss_mwh=network_loss,active_up_bid=up_bid,active_down_bid=down_bid,reserve_up_response_mwh=up_response,reserve_down_response_mwh=down_response,reserve_net_response_mwh=net_response,reserve_down_request_mw=down_request,reserve_down_market_price=dp,reserve_request_mw=reserve_request,reserve_market_price=mp,harvest=harvest,reserve_target_mwh=target,timestamp=r["timestamp"],spot=spot,original_spot=r["spot"],stress=stressed,import_limit_mw=limit,heat_demand=r["heat_demand"],electric_demand=demand(r),h2=state.hydrogen_kg,co2=state.co2_kg,ch4=state.methane_mwh,thermal=state.heat_mwh,steam=state.steam_mwh,steam_used=x["steam_used_mwh"],steam_charge=x["steam_charge_mwh"],exhaust_steam=x["exhaust_steam_mwh"],hp_steam=x["hp_steam_mwh"],hp_e_loss=x["hp_e_loss_mwh"],hp_q_loss=x["hp_q_loss_mwh"],heat_by_source=dict(h.base.delivered_by_source_mwth),heat_charge_by_source=dict(h.charge_by_source_mwth),engine_exhaust=x["engine_exhaust_mwh"],unit_powers=x["unit_powers_mw"],engine_mode=state.engine.mode,engine_mwh=x["engine_output"]["electricity_mwh"],engine_trip=x["engine_trip"],ptx=x["ptx_mwh"],supply_c=supply_c,return_c=return_c,direct_preheat=x["direct_preheat_mwh"],external_co2=(3000*scale if capacity and times[i].hour<16 else 0)-x["rejected_co2_kg"],captured_co2=x["captured_co2_kg"],emitted_co2=x["emitted_co2_kg"],capture_heat=x["capture_heat_mwh"],capture_power=x["capture_power_mwh"],electrolyser_heat=x["electrolyser_heat_mwh"],recovered_heat=x["recovered_heat_mwh"],rejected_heat=h.rejected_by_source_mwth.get("satama_recovered",0.),import_mwh=power.imported_mw,unmet_heat=h.unmet_heat_mwth,unmet_electric=power.unmet_mw))
            if args.diagnostics: ledger[-1]["diagnostic"]=diagnostic
        streak=longest=0
        for row in ledger:
            streak=streak+1 if row["unmet_electric"]>1e-8 else 0
            longest=max(longest,streak)
        summary=dict(heat_control=args.heat_control,network_buffer_mwh=args.network_buffer_mwh,network_closing_mwh=network_stock,network_charge_mwh=sum(max(0.,r["network_flow_mwh"]) for r in ledger),network_discharge_mwh=sum(max(0.,-r["network_flow_mwh"]) for r in ledger),network_loss_mwh=sum(r["network_loss_mwh"] for r in ledger),dynamic_reserve_bids=args.dynamic_reserve_bids,reserve_up_response_mwh=sum(r["reserve_up_response_mwh"] for r in ledger),reserve_down_response_mwh=sum(r["reserve_down_response_mwh"] for r in ledger),reserve_down_bid=args.reserve_down_bid,reserve_down_share=args.reserve_down_share,reserve_down_requested_mwh=sum(r["reserve_down_request_mw"] for r in ledger),reserve_up_bid=args.reserve_up_bid,reserve_up_share=args.reserve_up_share,reserve_requested_mwh=sum(r["reserve_request_mw"] for r in ledger),harvest_hours=args.harvest_hours,harvest_order=args.harvest_order,harvest_ptx_mwh=sum(r["ptx"] for r in ledger if r["harvest"]),harvest_ch4_delta=sum(r["ch4"]-(ledger[i-1]["ch4"] if i else initial) for i,r in enumerate(ledger) if r["harvest"]),observed_two_years=args.observed_two_years,warmup_year=args.warmup_year,chain_scale=scale,electrolyser_capacity_mw=args.electrolyser_capacity_mw,methanation_kg_h=args.methanation_kg_h,electric_growth=args.electric_growth,discharge_mw=discharge,longest_unmet_hours=longest,stress_unmet_mwh=sum(r["unmet_electric"] for r in ledger if r["stress"]),stress_opening_ch4=(ledger[start-1]["ch4"] if start else initial) if args.stress_hours else None,stress_min_ch4=min((r["ch4"] for r in ledger if r["stress"]),default=None),stress_hours=args.stress_hours,stress_start=times[start].isoformat() if args.stress_hours else None,stress_import_mw=args.stress_import_mw,stress_price_floor=args.stress_price_floor,smr_heat_mw=args.smr_heat_mw,volaghy_heat_mw=args.volaghy_heat_mw,mustakorpi_heat_mw=args.mustakorpi_heat_mw,engine_units=args.engine_units,unavailable_engines=args.unavailable_engines,hp_steam_limit=args.hp_steam_limit,technology=args.technology if capacity else None,steam_capacity_mwh=args.steam_capacity,capture_fraction=capture_fraction,co2_buffer_tonnes=args.co2_buffer_tonnes,return_offset_c=args.return_offset,summer_direct_preheat=sum(r["direct_preheat"] for i,r in enumerate(ledger) if times[i].month in (6,7,8)),engine_price=engine_price if capacity else None,import_limit_mw=args.import_limit,retain_hp2=retain,capacity_mwh=capacity,initial_fill=initial/capacity if capacity else 0.,engine_policy=args.engine_policy,opening_ch4=initial,net_ch4_change=state.methane_mwh-initial,hours=len(ledger),closing_ch4=state.methane_mwh,peak_ch4=max(r["ch4"] for r in ledger),**{k:sum(r[k] for r in ledger) for k in ("engine_mwh","ptx","import_mwh","unmet_heat","unmet_electric","engine_trip","external_co2","captured_co2","emitted_co2","capture_heat","capture_power","direct_preheat","electrolyser_heat","recovered_heat","rejected_heat","steam_used","steam_charge","exhaust_steam","hp_steam","engine_exhaust")})
        print(json.dumps(summary));results.append(dict(summary=summary,ledger=ledger))
    Path(args.output).write_text(json.dumps(results))
if __name__=="__main__":main()
