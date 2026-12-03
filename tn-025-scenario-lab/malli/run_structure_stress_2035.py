import csv,json,hashlib,sys
from pathlib import Path
from datetime import datetime
from run_s1_manifest import _read_hourly_inputs
from demand.temperature_demand import calibrate_demand,calculate_demand
from s1_hourly import kuopio_upper_bound_offers,kuopio_storage_config,HAAPANIEMI_SOURCE,ELECTRIC_BOILER_SOURCE
from s1_chp_units import unit_offers,unit_heat_cost
from s1_market import MarketHour
from s1_control import control_hour
from s1_adaptive import adaptive_hour
from s1_grid import GridInterface
from core.types import PowerLedger
from s1_market import finite
from s1_smr import SMRScenario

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
    cases={}
    hourly=[]
    grid=GridInterface('hypothetical_common_boundary')
    for structure,hp2,modules in [('reference',1.,0),('exit',0.,0),('smr50',0.,1),('smr100',0.,2),('smr150',0.,3)]:
      units=tuple(o for o in unit_offers(hp2_availability=hp2) if o.available_mwth>0)
      smr=SMRScenario(modules,50,2035,.95).offer(scenario_year=2035,availability=1.)
      base=units+tuple(o for o in kuopio_upper_bound_offers() if o.source not in (HAAPANIEMI_SOURCE,ELECTRIC_BOILER_SOURCE))+(smr,)
      for duration in (168,336):
        for stress_limit in (75,50,0):
          mode="D"
          case=f"{structure}-{duration}h-{stress_limit}MW"
          # Retrospective coldest contiguous window by modeled heat demand.
          start=max(range(len(points)-duration+1),key=lambda j:sum(x.heat_demand_mwth for x in points[j:j+duration]))
          soc=0.
          totals=dict(cost=0.,electricity=0.,generation=0.,fuel=0.,charge=0.,discharge=0.,unmet=0.,charge_hours=0,discharge_hours=0)
          heat={}
          imports=exports=peak_import=peak_export=0.
          import_hours=0
          excess_energy=excess_hours=streak=longest=0.
          for i,(point,(_,p)) in enumerate(zip(points,prices)):
              limit=stress_limit if start<=i<start+duration else 150
              boiler=MarketHour(p,5,1e9,60,60).boiler_offer()
              offers=base+(boiler,)
              costs={o.source:unit_heat_cost(o,fuel_eur_mwh=30,taxable_co2_t_per_mwh_fuel=.2,ets_eur_t=80,other_eur_mwhth=5,electricity_revenue_eur_mwh=p) if o in units else (p+5 if o.source==ELECTRIC_BOILER_SOURCE else (20. if o.source=="smr" else 100.)) for o in offers}
              # Trailing 24-hour boiler cost proxy, no future observations.
              past=prices[max(0,i-24):i]
              forecast=sum(v+5 for _,v in past)/len(past) if past else p+5
              r=adaptive_hour(point,offers,costs,storage=kuopio_storage_config(),opening_mwh=soc,future_cost=forecast,import_limit_mw=limit)
              offers=r["offers"]
              soc=r["closing_mwh"]
              b=r["balance"]; h=point.step.duration_h
              loads={'base':point.electricity_demand_mw}
              generation={}
              for o in offers:
                  q=(b.base.delivered_by_source_mwth[o.source]+b.charge_by_source_mwth[o.source])*h
                  heat[o.source]=heat.get(o.source,0.)+q
                  totals["cost"]+=q*costs[o.source]
                  loads[o.source]=q/h*o.electricity_mw_per_mwth
                  totals["electricity"]+=q*o.electricity_mw_per_mwth
                  if o.available_mwth:
                      generation[o.source]=q/h/o.available_mwth*o.coupled_electricity_mw
                      totals["generation"]+=q/o.available_mwth*o.coupled_electricity_mw
                      totals["fuel"]+=q/o.available_mwth*o.fuel_mw_lhv
              a=grid.assess(loads_mw=loads,generation_mw=generation,year=2024)
              imp,exp=a["import_required_mw"],a["export_required_mw"]
              ledger=PowerLedger(generation,loads,imp,exp)
              if abs(ledger.residual_mw)>1e-8: raise ValueError("power residual")
              imports+=imp*h; exports+=exp*h
              excess=max(0.,imp-limit)
              excess_energy+=excess*h
              excess_hours+=h if excess>1e-8 else 0
              streak=streak+h if excess>1e-8 else 0
              longest=max(longest,streak)
              peak_import=max(peak_import,imp); peak_export=max(peak_export,exp)
              import_hours+=h if imp>0 else 0
              hourly.append(dict(case=case,mode=mode,limit_mw=limit,policy=r["policy"],timestamp_utc=point.step.start_utc.isoformat(),duration_h=h,base_mw=loads["base"],heat_electricity_mw=sum(loads.values())-loads["base"],chp_mw=sum(generation.values()),import_required_mw=imp,export_required_mw=exp,heat_unmet_mw=r["unmet_heat_mw"],storage_mwh=soc))
              totals["charge"]+=r["charge_mwh"]
              totals["discharge"]+=r["total_discharge_mw"]*h
              totals["unmet"]+=r["unmet_heat_mw"]*h
              totals["charge_hours"]+=r["charge_mwh"]>0
              totals["discharge_hours"]+=r["total_discharge_mw"]>0
          if abs(sum(heat.values())-soc+totals["unmet"]-1015600)>1e-4:
              raise ValueError("annual heat residual")
          if abs(imports-exports-(606700+totals["electricity"]-totals["generation"]))>1e-5: raise ValueError("annual power residual")
          cases[case]=dict(totals,structure=structure,smr_network_mw=smr.available_mwth,stress_start=points[start].step.start_utc.isoformat(),stress_duration_h=duration,stress_limit_mw=stress_limit,excess_mwh=excess_energy,exceedance_hours=excess_hours,longest_exceedance_h=longest,heat_by_source_mwh=heat,closing_storage_mwh=soc,import_required_mwh=imports,export_required_mwh=exports,peak_import_mw=peak_import,peak_export_mw=peak_export,import_hours=import_hours)
    report=dict(cases=cases,price_sha256=digest,notes="2035 structural counterfactual on fixed 2024 demand and prices; SMR 95% network fraction, 100% availability, assumed variable cost 20 EUR/MWh; no auxiliary electricity, CAPEX or FOAK risk. 2024 retrospective cold-window selection; imposed local limits, not observed wind or national scarcity. Hypothetical full availability and costs; C trailing 24h boiler-cost proxy, not forecast validation. Discrete adaptive dispatch with hypothetical import limits; residual excess is unresolved adjustment, not delivered power. No fuel constraints, physical grid or capital costs. Zero storage losses; final stock reported, not equalized.")
    Path(sys.argv[2]).write_text(json.dumps(report,indent=2))
    report["power_boundary"]="Hypothetical common boundary: base excludes modeled heating electricity; inclusion and physical grid topology unverified. Import/export requirements, not measured flows or adequacy."
    Path(sys.argv[2]).write_text(json.dumps(report,indent=2))
    with Path(sys.argv[3]).open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(hourly[0])); writer.writeheader(); writer.writerows(hourly)
    print(json.dumps(report,indent=2))
if __name__=="__main__":
    main()
