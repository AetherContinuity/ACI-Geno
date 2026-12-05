import json, hashlib, subprocess
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlencode
out=Path("statfin-evidence")
out.mkdir(exist_ok=True)
base="https://aci-pxweb-proxy.ruotsalainen-marko.workers.dev/?"
def get(path):
    url=base+urlencode({"up":"statfin","p":path})
    name=path.replace("/","_")
    p=out/(name+".json")
    status=subprocess.check_output(["curl","-sS","--max-time","40","--max-filesize","5000000","-D",str(out/(name+".headers")),"-o",str(p),"-w","%{http_code}",url],text=True)
    raw=p.read_bytes()
    (out/(name+".receipt.json")).write_text(json.dumps({"url":url,"status":status,"retrieved_at":datetime.now(timezone.utc).isoformat(),"sha256":hashlib.sha256(raw).hexdigest()}))
    if status!="200": raise RuntimeError(path+" HTTP "+status)
    return json.loads(raw)
catalog=get("StatFin")
if not isinstance(catalog,list): raise ValueError("catalog schema")
topics={"vaerak","tyokay","tyonv","kunt"}
selected=[]
for entry in catalog:
    if entry.get("id") not in topics: continue
    path="StatFin/"+entry["id"]
    tables=get(path)
    if not isinstance(tables,list): raise ValueError("table catalog schema")
    selected.append({"topic":entry,"tables":tables})
    print(json.dumps({"topic":entry,"tables":tables},ensure_ascii=False))
(out/"catalog-selection.json").write_text(json.dumps(selected,ensure_ascii=False,indent=2))
if not selected: raise ValueError("no target topics")
