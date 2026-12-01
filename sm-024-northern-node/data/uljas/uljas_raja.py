"""Tulli rajaliikennetilasto: kuorma-autot ja perävaunut rajanylityspaikoittain (satamat)
rekisteröintimaan mukaan. Vaihe 1: luokitukset; vaihe 2: data. Ajetaan Actionsissa."""
import json, urllib.request, urllib.parse, sys
B = "https://uljas.tulli.fi/uljas/graph/api.aspx?"
F = "/DATABASE/02 LOGISTIIKKATILASTOT/09 RAJALIIKENNE/ULJAS_RAJALIIKENNE"
OUT = "sm-024-northern-node/data/uljas/"
def get(params):
    q = urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    r = urllib.request.Request(B + q, headers={"User-Agent": "aci-geno uljas"})
    t = urllib.request.urlopen(r, timeout=180).read().decode("utf-8-sig")
    try: return json.loads(t)
    except ValueError: return {"raaka": t[:3000]}
classes = get({"lang": "fi", "atype": "class", "konv": "json", "ifile": F})
json.dump(classes, open(OUT + "raja_class.json", "w"), ensure_ascii=False, indent=1)
yritykset = {}
for nimi, par in {
    "vuosi": {"Liikenneväline": "*", "Vuosi": "2025", "Rajanylityspaikka": "*", "1 Rekisteröintimaa": "*", "Liikenteen suunta": "*"},
    "aika": {"Liikenneväline": "*", "Aika": "=FIRST*;1", "Rajanylityspaikka": "*", "1 Rekisteröintimaa": "*", "Liikenteen suunta": "*"},
}.items():
    try:
        d = get({"lang": "fi", "atype": "data", "konv": "json-stat", "ifile": F, **par})
    except Exception as e:
        d = {"virhe": str(e)}
    json.dump(d, open(OUT + f"raja_data_{nimi}.json", "w"), ensure_ascii=False)
    yritykset[nimi] = str(d)[:300]
print(json.dumps(yritykset, ensure_ascii=False, indent=1))
