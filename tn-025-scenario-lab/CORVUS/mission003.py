import csv,json,sys,hashlib
from pathlib import Path
from datetime import datetime,timedelta
from math import isfinite
root=Path(sys.argv[1])
raw=(root/"stress-hourly.csv").read_bytes()
summary=json.loads((root/"stress-result.json").read_text())
cases={}
for key,s in summary["cases"].items():
    if s["stress_duration_h"]==336:
        cases[key]=dict(start=datetime.fromisoformat(s["stress_start"]),rows=[])
for r in csv.DictReader(raw.decode().splitlines()):
    if r["case"] not in cases: continue
    c=cases[r["case"]]; t=datetime.fromisoformat(r["timestamp_utc"])
    if c["start"]<=t<c["start"]+timedelta(hours=336):
        c["rows"].append(r)
out={}
for key,c in cases.items():
    rows=sorted(c["rows"],key=lambda r:r["timestamp_utc"])
    if len(rows)!=336: raise ValueError("coverage")
    stock=33600.; before=after=delivered=peak=0.; hours=0
    for j,r in enumerate(rows):
        if datetime.fromisoformat(r["timestamp_utc"])!=c["start"]+timedelta(hours=j) or float(r["duration_h"])!=1: raise ValueError("chronology")
        imp,limit=map(float,(r["import_required_mw"],r["limit_mw"]))
        if not all(isfinite(x) and x>=0 for x in (imp,limit)): raise ValueError("invalid power")
        gap=max(0,imp-limit); p=min(gap,50,stock*.5)
        stock-=p/.5; before+=gap; delivered+=p; after+=gap-p
        peak=max(peak,gap-p); hours+=gap-p>1e-8
    if abs(before-summary["cases"][key]["excess_mwh"])>1e-5: raise ValueError("archive baseline mismatch")
    out[key]=dict(before_mwh=before,after_mwh=after,delivered_mwh=delivered,remaining_fuel_mwh=stock,peak_residual_mw=peak,residual_hours=hours)
print(json.dumps(dict(mission="003",hourly_sha256=hashlib.sha256(raw).hexdigest(),cases=out,limitations=["post-dispatch hourly overlay, no heat redispatch","full initial stock and availability assumed","no startup or auxiliary loads","not physical islanding proof"]),indent=2,allow_nan=False))
