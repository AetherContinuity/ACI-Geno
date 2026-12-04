import json
import hashlib
import html
import subprocess
import sys
from pathlib import Path
from datetime import datetime, timezone
from math import isfinite
ROOT=Path(__file__).resolve().parent

def build():
    raw=(ROOT/"pilot002-context.json").read_bytes()
    ctx=json.loads(raw)
    sim=json.loads(subprocess.check_output([sys.executable,str(ROOT/"pilot001.py")]))
    w=ctx["evidence"]["wem"]["data"]
    i=ctx["evidence"]["institution"]["data"]
    day=w["record"]["vrk"]
    if day["n_h"]!=24 or abs(day["kulutus_ka"]-day["tuotanto_ka"]-day["gap_ka"])>1:
        raise ValueError("incomplete or inconsistent WEM day")
    now=datetime.now(timezone.utc)
    for stamp in (w["record"]["haettu"],i["generated_at"]):
        if datetime.fromisoformat(stamp.replace("Z","+00:00"))>now:
            raise ValueError("future archive")
    eco_raw=(ROOT/"mission005-ecological-baseline.json").read_bytes()
    eco=json.loads(eco_raw)
    hem=eco["hem"]
    rows=hem["monthly"]["rows"]
    if len(rows)!=791 or len({r["month"] for r in rows})!=len(rows):
        raise ValueError("HEM archive coverage")
    if not all(isfinite(r["hepp"]) and 0<=r["hepp"]<=1 for r in rows):
        raise ValueError("HEM values")
    latest=max(rows,key=lambda r:r["month"])
    obs=hem["current"]["data"]["observed"]
    return {"schema":"corvus/situation-room/0.1","generated_at":now.isoformat(),
            "context_sha256":hashlib.sha256(raw).hexdigest(),
            "ecological_archive_sha256":hashlib.sha256(eco_raw).hexdigest(),
            "layers":[
              {"name":"HEM","scope":"Iisvesi (not Kallavesi)","kind":"derived_archive","date":latest["month"],
               "metrics":{"Monthly HEPP":latest["hepp"],"Archive months":len(rows)},
               "source":hem["monthly"]["blob"]},
              {"name":"HEM water level","scope":"Iisvesi","kind":"provisional_observation","date":obs["observed_date"],
               "metrics":{"Water level m":obs["observed_m"],"Daily normal m":obs["doy_avg_m"],"Flow m3/s":obs["flow_m3s"]},
               "source":{"blob":hem["current"]["blob"],"quality":obs["observed_provisional"]}},
              {"name":"WEM","scope":"Finland","kind":"derived_archive","date":w["date"],
               "metrics":{"Consumption MW":day["kulutus_ka"],"Generation MW":day["tuotanto_ka"],
                          "Gap MW":day["gap_ka"],"EPP W168":w["record"]["w168"]["epp_v3"]},
               "source":ctx["evidence"]["wem"]["git_blob_sha"]},
              {"name":"OGAS3","scope":"Finland","kind":"derived_archive","date":i["generated_at"],
               "metrics":{"Snapshot records (not unique)":sum(m["events"] for m in i["months"])},
               "source":ctx["evidence"]["institution"]["git_blob_sha"]},
              {"name":"SATAMA","scope":"Kuopio model","kind":"simulated","date":"2024 inputs / 2035 counterfactual",
               "metrics":{"Reference residual MWh":sim["stress_residual_mwh"]["reference"],
                          "CHP exit residual MWh":sim["stress_residual_mwh"]["exit"]},
               "source":sim["sources"]}],
            "missing":["local weather","Kallavesi hydrology","BEM regional observation archive","satellite pixel analysis","verified local grid",
                       "fuel stocks","plant availability","Kuopio-specific institutional evidence"],
            "limitations":ctx["limitations"]+sim["limitations"]+eco["limitations"]+["static archive, not live posture"]}

def render(report):
    e=lambda x:html.escape(str(x))
    cards=[]
    for layer in report["layers"]:
        metrics="".join(f"<dt>{e(k)}</dt><dd>{e(round(v,3))}</dd>" for k,v in layer["metrics"].items())
        cards.append(f"<section><h2>{e(layer['name'])}</h2><p>{e(layer['scope'])} | {e(layer['kind'])}</p><p>{e(layer['date'])}</p><dl>{metrics}</dl><details><summary>Provenance</summary><pre>{e(json.dumps(layer['source'],indent=2))}</pre></details></section>")
    missing="".join("<li>"+e(x)+"</li>" for x in report["missing"])
    limits="".join("<li>"+e(x)+"</li>" for x in report["limitations"])
    return '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>CORVUS Situation Room</title><style>body{background:#101820;color:#e5edf2;font:16px system-ui;margin:2rem auto;max-width:1100px;padding:0 1rem}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem}section{background:#1c2933;border:1px solid #405461;border-radius:12px;padding:1rem}dd{font-size:1.5rem;margin:0 0 1rem}dt,p{color:#b6c8d3}pre{white-space:pre-wrap;overflow-wrap:anywhere}</style><h1>CORVUS Situation Room</h1><p>Kuopio Pilot | archived research view | '+e(report["generated_at"])+'</p><main>'+''.join(cards)+'</main><h2>Missing evidence</h2><ul>'+missing+'</ul><h2>Limitations</h2><ul>'+limits+'</ul></html>'

if __name__=="__main__":
    out=Path(sys.argv[1] if len(sys.argv)>1 else "situation-room")
    out.mkdir(parents=True,exist_ok=True)
    report=build()
    (out/"snapshot.json").write_text(json.dumps(report,indent=2,allow_nan=False),encoding="utf-8")
    (out/"index.html").write_text(render(report),encoding="utf-8")
