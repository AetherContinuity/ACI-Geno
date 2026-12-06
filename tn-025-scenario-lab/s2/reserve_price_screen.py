"""Independent hourly opportunity screen, not awards or chronological dispatch."""
import json, glob, math
from pathlib import Path
from datetime import datetime
def ts(s): return datetime.fromisoformat(s.replace("Z","+00:00"))
root=Path("tn-025-scenario-lab/evidence")
prices={}
for id in (106,244):
    a=json.loads(next((root/"raw/fingrid/2024").glob(f"{id}_*.json")).read_text())
    d={}
    for r in a:
        t=ts(r["startTime"])
        assert r["datasetId"]==id and t not in d
        assert (ts(r["endTime"])-t).total_seconds()==3600
        assert isinstance(r["value"],(int,float)) and math.isfinite(r["value"])
        d[t]=r["value"]
    prices[id]=d
    print("PRICE_COVERAGE",id,len(d))
market={}
for f in (root/"derived/fingrid-mfrr-energy-2024").glob("part-*.json"):
    for r in json.loads(f.read_text()):
        market[ts(r["start_time"])]=r
rows=[]
for f in glob.glob("tech/**/observed-*.json",recursive=True):
    for c in json.loads(Path(f).read_text()):
        s=c["summary"]
        if not s["capacity_mwh"] or s["technology"].lower()!="alk": continue
        for direction,thresholds in (("up",[50,100,150,200,300,500]),("down",[-50,-20,0,10,20,50])):
            for bid in thresholds:
                prev=0
                matched=missing=hours=0
                energy=value=0.
                for r in c["ledger"][:8784]:
                    t=ts(r["timestamp"]); m=market.get(t)
                    fuel=max(0,min(prev,r["ch4"])-r["reserve_target_mwh"])*.502
                    prev=r["ch4"]
                    p=prices[244 if direction=="up" else 106].get(t)
                    if p is None or not m or m["status"]!="observed":
                        missing+=1
                        continue
                    matched+=1
                    if direction=="up":
                        q=min(max(0,(s["engine_units"]-s["unavailable_engines"])*18.434-r["engine_mwh"]),fuel,m["dataset_34_up_regulation_mwh_per_h"]) if p>=bid else 0
                    else:
                        q=min(max(0,s["electrolyser_capacity_mw"]-r["ptx"]),max(0,r["import_limit_mw"]-r["import_mwh"]),-m["dataset_33_down_regulation_mwh_per_h"]) if p<=bid else 0
                    hours+=q>0
                    energy+=q
                    value+=q*p
                row=dict(electrolyser=s["electrolyser_capacity_mw"],outage=s["unavailable_engines"],direction=direction,bid=bid,matched=matched,missing=missing,hours=hours,overlap_mwh=energy,price_weighted_overlap_eur=value)
                rows.append(row)
                print("PRICE_RESULT "+json.dumps(row))
assert rows
Path("reserve-price-screen.json").write_text(json.dumps({"limitations":["Independent hourly overlap, not awards or feasible sequential activation","Down threshold is maximum purchase price; weighted overlap is signed purchase value, not revenue","No capacity payments, ramp, heat or buffer feasibility; no double counting with baseline economics"],"rows":rows},indent=2))
