"""Illustrative annual dispatch comparison, not observed plant operation."""
import csv, json, hashlib, sys
from pathlib import Path
from datetime import datetime
from dataclasses import replace
from run_s1_manifest import _read_hourly_inputs
from demand.temperature_demand import calibrate_demand, calculate_demand
from s1_hourly import (kuopio_upper_bound_offers, kuopio_storage_config,
    balance_s1_hour, HAAPANIEMI_SOURCE, HEAT_CENTRES_SOURCE, ELECTRIC_BOILER_SOURCE)
from s1_market import MarketHour, chp_net_heat_cost
from s1_market_run import MarketStep, run_market_steps
from s1_chp_units import unit_offers, unit_heat_cost
from s1_smr import SMRScenario

def main():
    price_path = Path(sys.argv[1])
    output = Path(sys.argv[2])
    digest = hashlib.sha256(price_path.read_bytes()).hexdigest()
    if digest != "71c57ef1011f11b8c41d6a4a1e7c814f7e6ad7b61330b54b97466633742477b1":
        raise ValueError("Price artifact differs from validated acquisition")
    with price_path.open() as f:
        prices = [(datetime.fromisoformat(r["timestamp_utc"]), float(r["price_eur_mwh"])) for r in csv.DictReader(f)]
    inputs = _read_hourly_inputs(Path("tieto/syotteet/kuopio-savilahti-fmi-2024.csv"))
    if [p.step.start_utc for p in inputs] != [t for t,v in prices]:
        raise ValueError("Price alignment failed")
    points = calculate_demand(inputs, calibrate_demand(inputs, heat_annual_mwh=1015600,
        heat_base_mw=35, electricity_annual_mwh=606700,
        electricity_temperature_share=.3, balance_temperature_c=17))
    offers = tuple(replace(o, coupled_electricity_mw=120, fuel_mw_lhv=450)
        if o.source == HAAPANIEMI_SOURCE else o for o in kuopio_upper_bound_offers()
        if o.source != ELECTRIC_BOILER_SOURCE)
    def cost(p):
        return chp_net_heat_cost(fuel_eur_mwh=30, fuel_mwh_per_mwhth=1.5,
            taxable_co2_t_per_mwh_fuel=.2, ets_eur_t=80, other_eur_mwhth=5,
            electricity_mwh_per_mwhth=.4, electricity_revenue_eur_mwh=p)
    results = {}
    for case in ("A","B","C","C_storage"):
        rows = []
        if case.startswith("C"):
            steps = [MarketStep(d, MarketHour(p,5,cost(p),60,60),offers,
                tuple((o.source,cost(p) if o.source == HAAPANIEMI_SOURCE else 100.) for o in offers))
                for d,(_,p) in zip(points,prices)]
            rows = run_market_steps(steps,storage=kuopio_storage_config(),
                opening_storage_mwhth=0,charge_boiler=case=="C_storage")
        else:
            for d,(_,p) in zip(points,prices):
                boiler = MarketHour(p,5,1e9,60 if case=="B" else 0,60).boiler_offer()
                selected = offers+(boiler,)
                priority = (ELECTRIC_BOILER_SOURCE,)+tuple(o.source for o in offers) if case=="B" else tuple(o.source for o in selected)
                b = balance_s1_hour(d,offers=selected,priority=priority)
                h = b.base.delivered_by_source_mwth
                rows.append(dict(heat_balance=b,boiler_electricity_mwh=h[ELECTRIC_BOILER_SOURCE],
                    coupled_generation_mwh=.4*h[HAAPANIEMI_SOURCE],
                    coupled_fuel_mwh=1.5*h[HAAPANIEMI_SOURCE],
                    net_heat_cost_eur=h[HAAPANIEMI_SOURCE]*cost(p)+h[HEAT_CENTRES_SOURCE]*100+h[ELECTRIC_BOILER_SOURCE]*(p+5),
                    closing_storage_mwhth=0))
        results[case] = {k:sum(r[k] for r in rows) for k in ("boiler_electricity_mwh","coupled_generation_mwh","coupled_fuel_mwh","net_heat_cost_eur")}
        results[case].update(heat_by_source_mwhth={o.source:sum(r["heat_balance"].base.delivered_by_source_mwth[o.source] for r in rows) for o in offers+(boiler,)},
            unmet_heat_mwhth=sum(r["heat_balance"].unmet_heat_mwth for r in rows),
            storage_charge_mwhth=sum(sum(r["heat_balance"].charge_by_source_mwth.values()) for r in rows),
            storage_discharge_mwhth=sum(r["heat_balance"].storage_discharge_mwth for r in rows),
            final_storage_mwhth=rows[-1]["closing_storage_mwhth"])
    assert abs(results["A"]["heat_by_source_mwhth"][HAAPANIEMI_SOURCE]-1008420.582)<.0005
    report=dict(price_sha256=digest,hours=len(points),cases=results,assumptions=dict(
        heat_centres_cost=100, fuel_price=30, ets=80, taxable_factor=.2, other_chp_cost=5,
        boiler_adders=5, boiler_efficiency=1, boiler_grid_mw=60, chp_electric_ratio=.4,
        chp_fuel_ratio=1.5, note="All costs and coupling coefficients hypothetical. B boiler-first regardless of price. C storage only discharges on shortage. No local grid or actual unit availability model. Heat-centre fuel not quantified. A heat replay only; electricity and costs illustrative."))
    report["unit_cases"] = {}
    for label, availability, variant in (("HP2_HP3",1.,"historical"),("HP2_exit",0.,"historical"),("HP2_HP3_card",1.,"card")):
        units = tuple(o for o in unit_offers(hp2_availability=availability,hp3_variant=variant) if o.available_mwth>0)
        selected = units+tuple(o for o in offers if o.source != HAAPANIEMI_SOURCE)
        steps = []
        for d,(_,p) in zip(points,prices):
            costs = tuple((o.source,unit_heat_cost(o,fuel_eur_mwh=30,taxable_co2_t_per_mwh_fuel=.2,
                ets_eur_t=80,other_eur_mwhth=5,electricity_revenue_eur_mwh=p) if o in units else 100.) for o in selected)
            steps.append(MarketStep(d,MarketHour(p,5,min(c for n,c in costs if n in {u.source for u in units}),60,60),selected,costs))
        rows = run_market_steps(steps,storage=kuopio_storage_config(),opening_storage_mwhth=0,charge_boiler=False)
        summary = {k:sum(r[k] for r in rows) for k in ("boiler_electricity_mwh","coupled_generation_mwh","coupled_fuel_mwh","net_heat_cost_eur")}
        summary["heat_by_source_mwhth"] = {n:sum(r["heat_balance"].base.delivered_by_source_mwth[n] for r in rows) for n in [o.source for o in selected]+[ELECTRIC_BOILER_SOURCE]}
        summary["unmet_heat_mwhth"] = sum(r["heat_balance"].unmet_heat_mwth for r in rows)
        summary["heat_centres_peak_mwth"] = max(r["heat_balance"].base.delivered_by_source_mwth[HEAT_CENTRES_SOURCE] for r in rows)
        summary["heat_centres_hours"] = sum(r["heat_balance"].base.delivered_by_source_mwth[HEAT_CENTRES_SOURCE]>0 for r in rows)
        report["unit_cases"][label] = summary
    report["unit_case_note"] = "Compare with C. Same price and cost assumptions, no storage charging. HP2 exit retains existing electric boiler and nominal heat-centre capacity. Boiler enabled only below cheapest active CHP cost. No heat-centre fuel model, recovery, bypass or actual unit availability."
    report["smr_cases"] = {}
    for hp2 in (0., 1.):
        for count in (0, 1, 2, 3):
            scenario = SMRScenario(count, 50, 2035, .95, "LDR-50 example")
            smr = scenario.offer(scenario_year=2035, availability=1.)
            units = tuple(o for o in unit_offers(hp2_availability=hp2) if o.available_mwth > 0)
            selected = units + tuple(o for o in offers if o.source != HAAPANIEMI_SOURCE) + (smr,)
            steps = []
            for d, (_, p) in zip(points, prices):
                costs = tuple((o.source, unit_heat_cost(o, fuel_eur_mwh=30,
                    taxable_co2_t_per_mwh_fuel=.2, ets_eur_t=80, other_eur_mwhth=5,
                    electricity_revenue_eur_mwh=p) if o in units else
                    (20. if o.source == "smr" else 100.)) for o in selected)
                steps.append(MarketStep(d, MarketHour(p, 5,
                    min(c for n,c in costs if n in {u.source for u in units}),60,60),selected,costs))
            rows = run_market_steps(steps, storage=kuopio_storage_config(),
                opening_storage_mwhth=0, charge_boiler=False)
            heat = {n:sum(r["heat_balance"].base.delivered_by_source_mwth[n] for r in rows)
                for n in [o.source for o in selected]+[ELECTRIC_BOILER_SOURCE]}
            available = smr.available_mwth * len(rows)
            report["smr_cases"][f"HP2_{int(hp2)}_SMR_{count}"] = dict(
                heat_by_source_mwhth=heat, smr_available_mwhth=available,
                smr_unused_mwhth=available-heat["smr"],
                smr_utilisation=heat["smr"]/available if available else None,
                unmet_heat_mwhth=sum(r["heat_balance"].unmet_heat_mwth for r in rows),
                heat_centres_peak_mwth=max(r["heat_balance"].base.delivered_by_source_mwth[HEAT_CENTRES_SOURCE] for r in rows),
                **{k:sum(r[k] for r in rows) for k in ("boiler_electricity_mwh","coupled_generation_mwh","coupled_fuel_mwh","net_heat_cost_eur")})
    report["smr_case_note"] = "2035 counterfactual using 2024 weather and prices; 95% network delivery, 100% availability, assumed SMR marginal heat cost 20 EUR/MWh, no capital or auxiliary power costs. Unused offer is not evidence of feasible reactor turndown. Storage retained but no charging. CHP and boiler rules unchanged."
    output.write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
if __name__=="__main__":
    main()
