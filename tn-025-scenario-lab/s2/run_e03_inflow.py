"""E03.2 constant regional methane inflow sensitivity; no heat redispatch or PtX yet."""
import json,sys
from pathlib import Path
from s1_chemical_storage import ChemicalStorage,engine_output
rows=json.loads(Path(sys.argv[1]).read_text())["rows"]
results=[]
for case in ("D0_B_exit","D2_B_exit","D5_B_exit","D6_B_exit"):
    series=[r for r in rows if r["mode"]==case]
    assert len(series)==168
    for hours in (24,72,168,336):
        for annual_gwh in (0,35,80,160):
          for limit in (150,):
            rate=65/.45
            store=ChemicalStorage("methane",rate*hours,0,0,rate,rate)
            stock=store.capacity_mwh
            power=heat=excess=baseline=peak=accepted=rejected=0.
            for r in series:
                need=max(0,r["net_import_requirement"]-limit)
                baseline+=need
                step=store.step(opening_mwh=stock,production_mwh=annual_gwh*1000/8760,delivery_mwh=0,requested_fuel_mwh=min(65,need)/.45,duration_h=1,emergency=True)
                stock=step["closing_mwh"]
                accepted+=step["accepted_mwh"]
                rejected+=step["rejected_mwh"]
                out=engine_output(step["used_mwh"],.45,.40)
                power+=out["electricity_mwh"]
                heat+=out["recoverable_heat_mwh"]
                remaining=r["net_import_requirement"]-out["electricity_mwh"]
                excess+=max(0,remaining-limit)
                peak=max(peak,remaining)
            result=dict(annual_gwh=annual_gwh,accepted_mwh=accepted,rejected_mwh=rejected,case=case,stock_hours=hours,limit_mw=limit,opening_fuel_mwh=store.capacity_mwh,closing_fuel_mwh=stock,electricity_mwh=power,potential_heat_mwh=heat,baseline_excess_mwh=baseline,residual_excess_mwh=excess,peak_import_mw=peak)
            assert abs((store.capacity_mwh+accepted-stock)*.45-power)<1e-6
            results.append(result)
            print(json.dumps(result))
Path(sys.argv[2]).write_text(json.dumps(results,indent=2))
