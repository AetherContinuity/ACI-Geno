"""Tulli rajaliikennetilasto (Uljas): kuormatut kuorma-autot ja kuormatut irtoperävaunut
rajanylityspaikoittain ja rekisteröintimaittain, 12 viimeisintä kuukautta.
Yksi arvo per dimensio per kysely (monivalinta ei toimi API:ssa). Ajetaan Actionsissa."""
import json, urllib.request, urllib.parse, time
B = "https://uljas.tulli.fi/uljas/graph/api.aspx?"
F = "/DATABASE/02 LOGISTIIKKATILASTOT/09 RAJALIIKENNE/ULJAS_RAJALIIKENNE"
AJ = {"3": "kuormattu kuorma-auto", "5": "kuormattu irtoperävaunu"}
PISTEET = ["HKI", "HKO", "TKU", "NLI", "KTK", "RAU", "VSA", "KLA", "RAA", "OLU", "KMI",
           "TOR_MERI", "TOR_MAA", "AAV", "PEL", "KOL", "KAR", "KIL", "AAA"]
MAAT = ["AA", "FI", "EE", "LT", "LV", "PL", "DE", "SE", "NL"]
def get(params):
    q = urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    for i in range(3):
        try:
            r = urllib.request.Request(B + q, headers={"User-Agent": "aci-geno uljas"})
            return json.loads(urllib.request.urlopen(r, timeout=180).read().decode("utf-8-sig"))
        except Exception as e:
            err = str(e); time.sleep(3)
    return {"virhe": err}
out = {"lahde": "Tulli, Uljas, rajaliikennetilasto (ULJAS_RAJALIIKENNE), CC BY 4.0",
       "jakso": "12 viimeisintä kuukautta (=FIRST*;12)", "data": {}}
for p in PISTEET:
    for a in AJ:
        for m in MAAT:
            for s in ("1", "2"):
                d = get({"lang": "fi", "atype": "data", "konv": "json", "ifile": F, "Liikenneväline": a,
                         "Aika": "=FIRST*;12", "Rajanylityspaikka": p, "1 Rekisteröintimaa": m,
                         "Liikenteen suunta": s, "Indikaattorit": "V1"})
                if isinstance(d, dict):
                    out["data"][f"{p}|{a}|{m}|{s}"] = d; continue
                kk = {r["keys"][1]: r["vals"][0] for r in d}
                out["data"][f"{p}|{a}|{m}|{s}"] = kk
json.dump(out, open("sm-024-northern-node/data/uljas/rajaliikenne-12kk.json", "w"), ensure_ascii=False)
print("valmis", len(out["data"]))
