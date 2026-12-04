"""One approved catalogue acquisition, no automatic retries or scheduling."""
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.request import urlopen
from situation import Observation, situation
from planner import Capability, plan
from executor import Handler, execute
from geo import BBox, sentinel_catalogue

KEY=("kuopio","sentinel_catalogue_count","count","observed")
URL="https://aci-metsa-proxy.ruotsalainen-marko.workers.dev/?s2search&bbox=27.62,62.86,27.72,62.92&datetime=2026-06-01/2026-06-15&cloud=30&limit=10"
def main():
    directory=Path("evidence")
    picture=situation([],datetime.now(timezone.utc),[KEY])
    c=Capability("sentinel_catalogue",KEY,"metsa",1,1)
    proposed=plan(picture,[c],1,enabled_sources=("metsa",))
    def acquire():
        with urlopen(URL,timeout=30) as r:
            if r.status!=200: raise ValueError("HTTP status")
            raw=r.read(1000001)
            if len(raw)>1000000: raise ValueError("response too large")
            return raw
    def validate(raw):
        t=datetime.now(timezone.utc)
        d=sentinel_catalogue(json.loads(raw),BBox(27.62,62.86,27.72,62.92),t)
        if not d["scenes"]: raise ValueError("empty catalogue")
        for s in d["scenes"]:
            if not "2026-06-01"<=s["acquired_at"].date().isoformat()<="2026-06-15" or s["cloud_pct_scene"]>=30:
                raise ValueError("query mismatch")
        return dict(count=len(d["scenes"]),retrieved_at=t.isoformat(),query=URL,
                    catalogue=json.loads(json.dumps(d,default=str)))
    result=execute(proposed["tasks"],{c.id:Handler(c.id,c.source,1,acquire,validate)},[c.id],1,directory)
    record=result["results"][0]
    if record["status"]!="validated": raise RuntimeError("acquisition failed; see journal")
    d=record["derived"]
    t=datetime.fromisoformat(d["retrieved_at"])
    o=Observation(*KEY[:2],d["count"],KEY[2],KEY[3],record["raw_sha256"],t,t,t,t+timedelta(hours=1))
    after=situation([o],datetime.now(timezone.utc),[KEY])
    next_plan=plan(after,[c],result["remaining_budget"],enabled_sources=("metsa",))
    report=dict(before_missing=picture["missing"],after_missing=after["missing"],result=result,next_plan=next_plan)
    (directory/"cycle.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
    if after["missing"] or next_plan["tasks"]: raise RuntimeError("cycle not closed")
if __name__=="__main__": main()
