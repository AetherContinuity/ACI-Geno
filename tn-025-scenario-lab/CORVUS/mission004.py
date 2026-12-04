import csv,json,sys,hashlib
from pathlib import Path
from datetime import datetime,timedelta
from math import isfinite
root=Path(sys.argv[1])
raw=(root/"stress-hourly.csv").read_bytes()
summary=json.loads((root/"stress-result.json").read_text())
cases={k:[] for k,v in summary["cases"].items() if v["stress_duration_h"]==336}
for r in csv.DictReader(raw.decode().splitlines()):
    k=r["case"]
    if k not in cases: continue
    start=datetime.fromisoformat(summary["cases"][k]["stress_start"])
    t=datetime.fromisoformat(r["timestamp_utc"])
    if start<=t<start+timedelta(hours=336): cases[k].append(r)
def evaluate(rows,extra,power):
    stock=33600.
    energy=peak=hours=0.
    for r in rows:
        imp,exp,limit=map(float,(r["import_required_mw"],r["export_required_mw"],r["limit_mw"]))
        if not all(isfinite(x) and x>=0 for x in (imp,exp,limit)): raise ValueError("power")
        gap=max(0,imp-exp+extra-limit)
        p=min(gap,power,stock*.5)
        stock-=p/.5
        residual=gap-p
        energy+=residual; peak=max(peak,residual); hours+=residual>1e-8
    return dict(residual_mwh=energy,peak_mw=peak,hours=hours,remaining_fuel_mwh=stock)
for k,rows in cases.items():
    rows.sort(key=lambda r:r["timestamp_utc"])
    start=datetime.fromisoformat(summary["cases"][k]["stress_start"])
    if len(rows)!=336 or any(datetime.fromisoformat(r["timestamp_utc"])!=start+timedelta(hours=i) or float(r["duration_h"])!=1 for i,r in enumerate(rows)): raise ValueError("coverage")
    if abs(evaluate(rows,0,0)["residual_mwh"]-summary["cases"][k]["excess_mwh"])>1e-5: raise ValueError("baseline")
out={}
for k,rows in cases.items():
    limit=k.split("-")[-1]
    ref=evaluate(cases["reference-336h-"+limit],0,0)
    for power in (0,50,75,100):
        def acceptable(x):
            r=evaluate(rows,x,power)
            return all(r[m]<=ref[m]+1e-7 for m in ("residual_mwh","peak_mw","hours"))
        cap=None
        if acceptable(0):
            lo,hi=0,200
            for _ in range(24):
                mid=(lo+hi)/2
                if acceptable(mid): lo=mid
                else: hi=mid
            cap=lo
        out[k+"-reserve"+str(power)]=dict(reference=ref,maximum_tested_growth_mw=cap,grid=[dict(extra_mw=x,**evaluate(rows,x,power)) for x in (0,25,50,100,200)])
print(json.dumps(dict(mission="004",hourly_sha256=hashlib.sha256(raw).hexdigest(),cases=out,limitations=["fixed dispatch replay, not connection approval","same 33.6 GWh fuel stock for all reserve ratings","growth constant and inflexible","reference residual energy, peak and hours must all not worsen","200 MW search ceiling","no network or annual adequacy validation"]),indent=2,allow_nan=False))
