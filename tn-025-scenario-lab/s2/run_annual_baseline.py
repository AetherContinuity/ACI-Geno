"""E01 reference benchmark, not yet commitment-constrained S2 dispatch."""
import csv, json, hashlib, sys
from dataclasses import replace
from pathlib import Path
from datetime import datetime
from run_s1_manifest import _read_hourly_inputs
from demand.temperature_demand import calibrate_demand, calculate_demand
from s1_hourly import kuopio_upper_bound_offers, kuopio_storage_config, HAAPANIEMI_SOURCE, ELECTRIC_BOILER_SOURCE
from s1_chp_units import unit_offers, unit_heat_cost
from s1_market import MarketHour
from s1_control import control_hour

def main():
    path=Path(sys.argv[1])
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    if digest!="71c57ef1011f11b8c41d6a4a1e7c814f7e6ad7b61330b54b97466633742477b1":
        raise ValueError("price hash")
    with path.open() as f:
        prices=[(datetime.fromisoformat(r["timestamp_utc"]),float(r["price_eur_mwh"])) for r in csv.DictReader(f)]
    inputs=_read_hourly_inputs(Path("tieto/syotteet/kuopio-savilahti-fmi-2024.csv"))
    if len(inputs)!=8784 or [p.step.start_utc for p in inputs]!=[t for t,v in prices]:
        raise ValueError("alignment")
    calibration=calibrate_demand(inputs,heat_annual_mwh=1015600,heat_base_mw=35,electricity_annual_mwh=606700,electricity_temperature_share=.3,balance_temperature_c=17)
    if len(sys.argv)==5:
        extra=_read_hourly_inputs(Path(sys.argv[3]),year=2025)
        with open(sys.argv[4]) as f:
            more=[(datetime.fromisoformat(r["timestamp_utc"]),float(r["price_eur_mwh"])) for r in csv.DictReader(f)]
        if len(extra)!=8760 or [p.step.start_utc for p in extra]!=[t for t,v in more]: raise ValueError("2025 alignment")
        inputs=list(inputs)+list(extra)
        prices+=more
    points=calculate_demand(inputs,calibration)
    start=max(range(len(points)-167),key=lambda i:sum(p.heat_demand_mwth for p in points[i:i+168]))
    units=tuple(unit_offers())
    base=units+tuple(o for o in kuopio_upper_bound_offers() if o.source not in (HAAPANIEMI_SOURCE,ELECTRIC_BOILER_SOURCE))
    rows=[]
    for label, reduction, extra in (("D0",0,0),):
      for mode in ("B","B_exit"):
        soc=0.
        for i in range(len(points)):
            point=replace(points[i],heat_demand_mwth=points[i].heat_demand_mwth*(1-reduction),electricity_demand_mw=points[i].electricity_demand_mw+extra); p=prices[i][1]
            offers=tuple(o for o in base if not ((mode.endswith("_exit") and o.source=="haapaniemi_2") or (prices[i][0].month in (6,7,8) and o in units)))+(MarketHour(p,5,1e9,60,60).boiler_offer(),)
            costs={o.source:unit_heat_cost(o,fuel_eur_mwh=30,taxable_co2_t_per_mwh_fuel=.2,ets_eur_t=80,other_eur_mwhth=5,electricity_revenue_eur_mwh=p) if o in units else (p+5 if o.source==ELECTRIC_BOILER_SOURCE else 100.) for o in offers}
            past=prices[max(0,i-24):i]
            forecast=sum(v+5 for _,v in past)/len(past) if past else p+5
            r=control_hour(point,offers,costs,storage=kuopio_storage_config(),opening_mwh=soc,future_cost=forecast,mode=mode[0])
            b=r["balance"]; soc=r["closing_mwh"]
            q={o.source:b.base.delivered_by_source_mwth[o.source]+b.charge_by_source_mwth[o.source] for o in offers}
            generation=sum(q[o.source]/o.available_mwth*o.coupled_electricity_mw for o in offers if o.available_mwth)
            load=point.electricity_demand_mw+sum(q[o.source]*o.electricity_mw_per_mwth for o in offers)
            rows.append(dict(mode=label+"_"+mode,timestamp=prices[i][0].isoformat(),spot=p,heat_demand=point.heat_demand_mwth,heat=q,storage=soc,unmet_heat=r["unmet_heat_mw"],net_import_requirement=load-generation,net_heat_cost=sum(q[k]*costs[k] for k in q)))
    Path(sys.argv[2]).write_text(json.dumps(dict(notes="Annual baseline with illustrative June-August CHP outage; no hard grid cap or redispatch for power scarcity; not forecasts",price_sha256=digest,rows=rows),indent=2))
if __name__=="__main__":
    main()
