import json, hashlib, subprocess
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlencode
out=Path("kallavesi-evidence")
out.mkdir(exist_ok=True)
base="https://aci-nve-proxy.ruotsalainen-marko.workers.dev/syke?"
def fetch(name,params):
    url=base+urlencode(params)
    p=out/(name+".json")
    t=datetime.now(timezone.utc).isoformat()
    status=subprocess.check_output(["curl","-sS","--max-time","40","--max-filesize","5000000","-D",str(out/(name+".headers")),"-o",str(p),"-w","%{http_code}",url],text=True)
    raw=p.read_bytes()
    (out/(name+".receipt.json")).write_text(json.dumps(dict(url=url,started_at=t,retrieved_at=datetime.now(timezone.utc).isoformat(),status=status,sha256=hashlib.sha256(raw).hexdigest())))
    if status!="200": raise RuntimeError("HTTP "+status)
    d=json.loads(raw)
    rows=d.get("value",d.get("d",{}).get("results"))
    if not isinstance(rows,list): raise ValueError("unexpected schema")
    return rows
# Discover schema before assuming station field names.
rows=fetch("station-schema",{"entity":"Paikka","$top":1})
if not rows: raise ValueError("empty station schema")
print("Station fields:",list(rows[0]))
print(json.dumps(rows,ensure_ascii=False))
# Candidate search uses fields actually returned by the source.
fields=[k for k,v in rows[0].items() if isinstance(v,str) and ("nimi" in k.lower() or "name" in k.lower())]
if not fields: raise ValueError("station name field not identified")
for n,k in enumerate(fields):
    candidates=fetch("candidates-"+str(n),{"entity":"Paikka","$filter":f"substringof('Kallavesi',{k})","$top":100})
    print(json.dumps(candidates,ensure_ascii=False))
# Discovery only: no automatic station selection or datum conversion.
