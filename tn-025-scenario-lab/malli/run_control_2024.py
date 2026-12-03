import csv,json,hashlib,sys
from pathlib import Path
from datetime import datetime
from run_s1_manifest import _read_hourly_inputs
from demand.temperature_demand import calibrate_demand,calculate_demand
from s1_hourly import kuopio_upper_bound_offers,kuopio_storage_config,HAAPANIEMI_SOURCE,ELECTRIC_BOILER_SOURCE
from s1_chp_units import unit_offers,unit_heat_cost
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
    points=calculate_demand(inputs,calibrate_demand(inputs,heat_annual_mwh=1015600,heat_base_mw=35,electricity_annual_mwh=606700,electricity_temperature_share=.3,balance_temperature_c=17))
    units=tuple(unit_offers())
    base=units+tuple(o for o in kuopio_upper_bound_offers() if o.source not in (HAAPANIEMI_SOURCE,ELECTRIC_BOILER_SOURCE))
    cases={}
    for mode in ("A","B","C"):
        soc=0.
        totals=dict(cost=0.,electricity=0.,generation=0.,fuel=0.,charge=0.,discharge=0.,unmet=0.,charge_hours=0,discharge_hours=0)
        heat={}
        for i,(point,(_,p)) in enumerate(zip(points,prices)):
            boiler=MarketHour(p,5,1e9,60,60).boiler_offer()
            offers=base+(boiler,)
            costs={o.source:unit_heat_cost(o,fuel_eur_mwh=30,taxable_co2_t_per_mwh_fuel=.2,ets_eur_t=80,other_eur_mwhth=5,electricity_revenue_eur_mwh=p) if o in units else (p+5 if o.source==ELECTRIC_BOILER_SOURCE else 100.) for o in offers}
            # Trailing 24-hour boiler cost proxy, no future observations.
            past=prices[max(0,i-24):i]
            forecast=sum(v+5 for _,v in past)/len(past) if past else p+5
            r=control_hour(point,offers,costs,storage=kuopio_storage_config(),opening_mwh=soc,future_cost=forecast,spread=10.,reserve_mwh=200.,mode=mode)
            soc=r["closing_mwh"]
            b=r["balance"]; h=point.step.duration_h
            for o in offers:
                q=(b.base.delivered_by_source_mwth[o.source]+b.charge_by_source_mwth[o.source])*h
                heat[o.source]=heat.get(o.source,0.)+q
                totals["cost"]+=q*costs[o.source]
                totals["electricity"]+=q*o.electricity_mw_per_mwth
                if o.available_mwth:
                    totals["generation"]+=q/o.available_mwth*o.coupled_electricity_mw
                    totals["fuel"]+=q/o.available_mwth*o.fuel_mw_lhv
            totals["charge"]+=r["charge_mwh"]
            totals["discharge"]+=r["total_discharge_mw"]*h
            totals["unmet"]+=r["unmet_heat_mw"]*h
            totals["charge_hours"]+=r["charge_mwh"]>0
            totals["discharge_hours"]+=r["total_discharge_mw"]>0
        if abs(sum(heat.values())-soc+totals["unmet"]-1015600)>1e-4:
            raise ValueError("annual heat residual")
        cases[mode]=dict(totals,heat_by_source_mwh=heat,closing_storage_mwh=soc)
    report=dict(cases=cases,price_sha256=digest,notes="2024 replay, hypothetical full availability and costs; C trailing 24h boiler-cost proxy, not forecast validation. No fuel constraints, local grid or capital costs. Zero storage losses; final stock reported, not equalized.")
    Path(sys.argv[2]).write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
if __name__=="__main__":
    main()
