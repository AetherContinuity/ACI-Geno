"""Uljas: luokitukset maakuntataulukolle (ULJAS_MAAKUNTA2) ja testikysely. Ajetaan Actionsissa."""
import json, urllib.request, urllib.parse
B = "https://uljas.tulli.fi/uljas/graph/api.aspx?"
OUT = "sm-024-northern-node/data/uljas/"
def get(params):
    q = urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    try:
        r = urllib.request.Request(B + q, headers={"User-Agent": "aci-geno uljas"})
        t = urllib.request.urlopen(r, timeout=180).read().decode("utf-8-sig")
        return json.loads(t)
    except Exception as e:
        return {"virhe": str(e)}
for f in ["/DATABASE/01 ULKOMAANKAUPPATILASTOT/12 MAAKUNTA/ULJAS_MAAKUNTA", "/DATABASE/01 ULKOMAANKAUPPATILASTOT/12 MAAKUNTA/ULJAS_MAAKUNTA2"]:
    c = get({"lang": "fi", "atype": "class", "konv": "json", "ifile": f})
    json.dump(c, open(OUT + f.split("/")[-1].lower() + "_class.json", "w"), ensure_ascii=False, indent=1)
    for x in c.get("classification", []):
        print(f.split("/")[-1], x["id"], x["label"], [(y["code"], y["text"][:70]) for y in x["class"]][:25])
