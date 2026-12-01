"""Uljas (Tulli) metadata: list statistics files and dimensions of those about regions or transport.
Metadata only, no values. Run in GitHub Actions (Uljas is not reachable from the workspace)."""
import json, urllib.request, urllib.parse
B = "https://uljas.tulli.fi/uljas/graph/api.aspx?lang=fi&konv=json&"
def get(q):
    r = urllib.request.Request(B + q, headers={"User-Agent": "aci-geno uljas-meta"})
    return json.loads(urllib.request.urlopen(r, timeout=120).read().decode("utf-8-sig"))
stats = get("atype=stats")
json.dump(stats, open("sm-024-northern-node/data/uljas/stats.json", "w"), ensure_ascii=False, indent=1)
def walk(o, out):
    if isinstance(o, dict):
        for v in o.values(): walk(v, out)
    elif isinstance(o, list):
        for v in o: walk(v, out)
    elif isinstance(o, str) and o.startswith("/DATABASE/"): out.add(o)
files = set(); walk(stats, files)
KEY = ("MAAKUN", "ALUE", "KULJETUS", "LOGIST", "RAJA", "SATAMA", "REGION", "TRANSPORT")
dims = {}
for f in sorted(files):
    if any(k in f.upper() for k in KEY):
        try:
            dims[f] = get("atype=dims&ifile=" + urllib.parse.quote(f))
        except Exception as e:
            dims[f] = {"virhe": str(e)}
json.dump({"tiedostot": sorted(files), "dims": dims}, open("sm-024-northern-node/data/uljas/dims.json", "w"), ensure_ascii=False, indent=1)
print(len(files), "tiedostoa;", len(dims), "aluetta/kuljetusta koskevaa")
