import json, hashlib, subprocess, time, math
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlencode
out=Path("fingrid-flight")
out.mkdir(exist_ok=True)
start="2026-12-03T14:00:00Z"
end="2026-12-03T20:00:00Z"
base="https://aci-fingrid-proxy.ruotsalainen-marko.workers.dev/"
report={}
for ds,metric,minutes in [(124,"consumption",15),(74,"production",None),(75,"wind",15),(201,"district_heat_chp",3),(202,"industrial_chp",3)]:
    url=base+"?"+urlencode(dict(ds=ds,start=start,end=end,size=380))
    p=out/f"{ds}.json"
    t=datetime.now(timezone.utc).isoformat()
    status=subprocess.check_output(["curl","-sS","--max-time","30","--max-filesize","2000000","-D",str(out/f"{ds}.headers"),"-o",str(p),"-w","%{http_code}",url],text=True)
    raw=p.read_bytes()
    receipt=dict(dataset=ds,url=url,started_at=t,retrieved_at=datetime.now(timezone.utc).isoformat(),status=status,sha256=hashlib.sha256(raw).hexdigest())
    (out/f"{ds}.receipt.json").write_text(json.dumps(receipt))
    if status!="200": raise RuntimeError(f"HTTP {status}")
    d=json.loads(raw)
    if isinstance(d,dict) and d.get("error"): raise ValueError(str(d["error"]))
    rows=d.get("data") if isinstance(d,dict) else d
    if not isinstance(rows,list) or not rows or len(rows)>=380: raise ValueError("empty or potentially truncated series")
    points={}
    for row in rows:
        stamp=row.get("startTime",row.get("start_time"))
        dt=datetime.fromisoformat(stamp.replace("Z","+00:00"))
        val=row["value"]
        if not isinstance(val,(float,int)) or isinstance(val,bool) or not math.isfinite(val): raise ValueError("invalid value")
        if not datetime.fromisoformat(start.replace("Z","+00:00"))<=dt<=datetime.fromisoformat(end.replace("Z","+00:00")) or dt in points: raise ValueError("wrong interval or duplicate")
        points[dt]=val
    stamps=sorted(points)
    steps=sorted(set((b-a).total_seconds()/60 for a,b in zip(stamps,stamps[1:])))
    report[metric]=dict(receipt=receipt,n=len(points),first=stamps[0].isoformat(),last=stamps[-1].isoformat(),steps_minutes=steps,expected_step_minutes=minutes,min=min(points.values()),max=max(points.values()),mean=sum(points.values())/len(points),coverage_verified=False)
    print(metric,json.dumps(report[metric]))
    time.sleep(2)
(out/"report.json").write_text(json.dumps({"series":report,"limitations":["national aggregates, not Kuopio measurements","coverage and units require source metadata verification","six-hour exploratory window, not selected as extreme","no causal attribution"]},indent=2))
