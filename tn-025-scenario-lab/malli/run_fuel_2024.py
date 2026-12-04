"""Counterfactual 2026+ plant configuration replaying 2024 weather and prices."""
import csv, json, hashlib, sys
from pathlib import Path
from datetime import datetime
from run_s1_manifest import _read_hourly_inputs
from demand.temperature_demand import calibrate_demand, calculate_demand
from s1_hourly import kuopio_upper_bound_offers, kuopio_storage_config, HAAPANIEMI_SOURCE, ELECTRIC_BOILER_SOURCE
from s1_chp_units import unit_offers, unit_heat_cost
from s1_market import MarketHour
from s1_market_run import MarketStep
from s1_fuel import Inventory
from s1_fuel_run import FuelStep, run_fuel_steps

def main():
    path=Path(sys.argv[1])
    if hashlib.sha256(path.read_bytes()).hexdigest() != "71c57ef1011f11b8c41d6a4a1e7c814f7e6ad7b61330b54b97466633742477b1":
        raise ValueError("unexpected price data")
    with path.open() as f:
        prices=[(datetime.fromisoformat(r["timestamp_utc"]),float(r["price_eur_mwh"])) for r in csv.DictReader(f)]
    inputs=_read_hourly_inputs(Path("tieto/syotteet/kuopio-savilahti-fmi-2024.csv"))
    if [p.step.start_utc for p in inputs] != [t for t,p in prices]:
        raise ValueError("unaligned prices")
    points=calculate_demand(inputs,calibrate_demand(inputs,heat_annual_mwh=1015600,
        heat_base_mw=35,electricity_annual_mwh=606700,electricity_temperature_share=.3,balance_temperature_c=17))
    units=unit_offers()
    offers=units+tuple(o for o in kuopio_upper_bound_offers() if o.source not in (HAAPANIEMI_SOURCE,ELECTRIC_BOILER_SOURCE))
    peak=max(range(len(points)),key=lambda i:points[i].heat_mwth) if hasattr(points[0],"heat_mwth") else None
    # Fixed window contains the previously reproduced Jan 5 peak; no selection on outcomes.
    start=72
    cases={"F0":(0,False,False),"F1":(24,False,False),"F2":(72,False,False),
           "F3":(168,False,False),"F4":(168,True,False),
           "F5":(168,False,False),"F6":(168,False,True)}
    report={"assumptions":{"opening_wood_mwh":20000,"opening_chips_mwh":10000,
        "opening_oil_mwh":10000,"wood_delivery_mwh_per_hour":100,"chip_delivery_mwh_per_hour":360,
        "oil_delivery_mwh_per_hour":410,"chipping_mw":100,"oil_efficiency":.9,
        "all_values_scenario_not_observed":True,"site":"Haapaniemi on-site wood and chips, user observation",
        "F4":"chipping outage only","F5":"same cold-window transport interruption as F3, explicit alias",
        "F6":"transport interruption and electric boiler unavailable, not full grid outage",
        "window_start_utc":prices[start][0].isoformat(),"storage_charge":False},"cases":{}}
    for name,(length,chipper,grid) in cases.items():
        steps=[]
        for i,(d,(_,p)) in enumerate(zip(points,prices)):
            event=start<=i<start+length
            cut=event and not chipper
            costs=tuple((o.source,unit_heat_cost(o,fuel_eur_mwh=30,taxable_co2_t_per_mwh_fuel=.2,
                ets_eur_t=80,other_eur_mwhth=5,electricity_revenue_eur_mwh=p) if o in units else 100.) for o in offers)
            market=MarketHour(p,5,min(c for n,c in costs if n in {u.source for u in units}),0 if event and grid else 60,60)
            steps.append(FuelStep(MarketStep(d,market,offers,costs),
                Inventory(0,0,0) if cut else Inventory(100,360,410),
                0 if event and chipper else 100))
        rows=run_fuel_steps(steps,opening_inventory=Inventory(20000,10000,10000),
            storage=kuopio_storage_config(),opening_storage_mwhth=0,charge_boiler=False,oil_efficiency=.9)
        report["cases"][name]={"unmet_heat_mwh":sum(r["heat_balance"].unmet_heat_mwth for r in rows),
            "unmet_hours":sum(r["heat_balance"].unmet_heat_mwth>1e-8 for r in rows),
            "min_chips_mwh":min(r["closing_inventory"].chips for r in rows),
            "min_oil_mwh":min(r["closing_inventory"].oil for r in rows),
            "chip_use_mwh":sum(r["chip_consumption_mwh"] for r in rows),
            "oil_use_mwh":sum(r["oil_consumption_mwh"] for r in rows),
            "closing_inventory":vars(rows[-1]["closing_inventory"])}
    Path(sys.argv[2]).write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
if __name__=="__main__":
    main()
