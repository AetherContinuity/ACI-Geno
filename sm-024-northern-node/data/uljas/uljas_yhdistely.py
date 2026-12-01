"""Yhdistely: (1) Uljas ULJAS_MAAKUNTA, vienti/tuonti arvo maakunnittain 2025;
(2) Uljas ULJAS_KTAPA2, maantiekuljetuksen arvo rajalla 2025; (3) Digitraffic LAM-asemat (metatiedot).
Ajetaan Actionsissa."""
import json, urllib.request, urllib.parse
B = "https://uljas.tulli.fi/uljas/graph/api.aspx?"
OUT = "sm-024-northern-node/data/uljas/"
def get(url):
    try:
        r = urllib.request.Request(url, headers={"User-Agent": "aci-geno", "Accept-Encoding": "identity"})
        return json.loads(urllib.request.urlopen(r, timeout=180).read().decode("utf-8-sig"))
    except Exception as e:
        return {"virhe": str(e)}
def uljas(params):
    return get(B + urllib.parse.urlencode(params, quote_via=urllib.parse.quote))
res = {"maakunta": {}, "ktapa_arvo": {}}
FM = "/DATABASE/01 ULKOMAANKAUPPATILASTOT/12 MAAKUNTA/ULJAS_MAAKUNTA"
for mk in ["16", "17", "18", "21"]:
    for s in ["1", "2"]:
        r = uljas({"lang": "fi", "atype": "data", "konv": "json", "ifile": FM, "Aika": "202512",
                   "Maakunta": mk, "1 Suunta": s, "Indikaattorit": "V1"})
        res["maakunta"][f"{mk}|{s}"] = r if isinstance(r, dict) else r[0]["vals"][0]
FK = "/DATABASE/02 LOGISTIIKKATILASTOT/07 KULJETUSMUOTO/ULJAS_KTAPA2"
for maa in ["AA", "SE", "NO"]:
    for k in ["3", "*0-9"]:
        for s in ["1", "2"]:
            r = uljas({"lang": "fi", "atype": "data", "konv": "json", "ifile": FK, "Tavaraluokitus SITC 1": "0-9",
                       "Aika": "=FIRST*;12", "Maa": maa, "Kuljetusmuoto": k, "Suunta": s, "Indikaattorit": "V1"})
            res["ktapa_arvo"][f"{maa}|{k}|{s}"] = r if isinstance(r, dict) else sum(x["vals"][0] or 0 for x in r)
json.dump(res, open(OUT + "yhdistely-2025.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False))
st = get("https://tie.digitraffic.fi/api/tms/v1/stations")
keep = []
for f in st.get("features", []):
    p = f.get("properties", {}); c = f.get("geometry", {}).get("coordinates", [0, 0])
    if c[1] > 64.3:
        keep.append({"id": p.get("id"), "tmsNumber": p.get("tmsNumber"), "name": p.get("name"), "lon": c[0], "lat": c[1]})
json.dump(keep, open(OUT + "lam-asemat-pohjoinen.json", "w"), ensure_ascii=False, indent=1)
print("LAM pohjoinen", len(keep), [(k["tmsNumber"], k["name"]) for k in keep][:80])
