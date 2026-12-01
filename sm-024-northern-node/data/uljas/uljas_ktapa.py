"""Tulli Uljas ULJAS_KTAPA: ulkomaankauppa SITC1 × maa × kuljetusmuoto (rajalla), vuosi 2025.
Ensin luokitukset (ktapa_class.json), sitten data yksi arvo per dimensio per kysely.
Ajetaan GitHub Actionsissa (Uljas ei vastaa työtilasta)."""
import json, urllib.request, urllib.parse, time, sys
B = "https://uljas.tulli.fi/uljas/graph/api.aspx?"
F = "/DATABASE/02 LOGISTIIKKATILASTOT/07 KULJETUSMUOTO/ULJAS_KTAPA"
OUT = "sm-024-northern-node/data/uljas/"
def get(params):
    q = urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    err = None
    for i in range(3):
        try:
            r = urllib.request.Request(B + q, headers={"User-Agent": "aci-geno uljas"})
            return json.loads(urllib.request.urlopen(r, timeout=180).read().decode("utf-8-sig"))
        except Exception as e:
            err = str(e); time.sleep(3)
    return {"virhe": err}
cl = get({"lang": "fi", "atype": "class", "konv": "json", "ifile": F})
json.dump(cl, open(OUT + "ktapa_class.json", "w"), ensure_ascii=False, indent=1)
dims = {c["id"]: c for c in cl["classification"]}
def find(label_part):
    return next(c for c in cl["classification"] if label_part.lower() in c["label"].lower())
sitc = find("SITC 1"); moodi = find("Kuljetusmuoto"); suunta = next((c for c in cl["classification"] if "suunta" in c["label"].lower()), None)
ind = next(c for c in cl["classification"] if c["id"].startswith("V"))
print("SITC1", [(x["code"], x["text"]) for x in sitc["class"]])
print("moodit", [(x["code"], x["text"]) for x in moodi["class"]])
print("suunta", suunta and [(x["code"], x["text"]) for x in suunta["class"]])
print("indikaattorit", [(x["code"], x["text"][:60]) for x in ind["class"]])
print("muut", [(c["id"], c["label"], len(c["class"])) for c in cl["classification"]])
paino = next(x["code"] for x in ind["class"] if "kg" in x["text"].lower() or "paino" in x["text"].lower())
arvo = next(x["code"] for x in ind["class"] if "arvo" in x["text"].lower() or "eur" in x["text"].lower())
maa_lab = next(c["label"] for c in cl["classification"] if c["label"].lower().endswith("maa") or c["label"] == "Maa")
vuosi = find("Vuosi")
v2025 = next(x["code"] for x in vuosi["class"] if x["code"].startswith("2025"))
out = {"lahde": "Tulli, Uljas, ULJAS_KTAPA, CC BY 4.0", "vuosi": v2025, "paino": paino, "arvo": arvo, "data": {}}
for s in [x["code"] for x in sitc["class"]]:
    for m in ["AA", "SE", "NO", "DE", "EE"]:
        for k in [x["code"] for x in moodi["class"]]:
            for d in ([x["code"] for x in suunta["class"]] if suunta else [None]):
                p = {"lang": "fi", "atype": "data", "konv": "json", "ifile": F, sitc["label"]: s,
                     vuosi["label"]: v2025, maa_lab: m, moodi["label"]: k, ind["label"]: paino}
                if suunta: p[suunta["label"]] = d
                r = get(p)
                key = f"{s}|{m}|{k}|{d}"
                out["data"][key] = r if isinstance(r, dict) else [x["vals"] for x in r]
json.dump(out, open(OUT + "ktapa-2025.json", "w"), ensure_ascii=False)
print("valmis", len(out["data"]), "virheitä", sum(1 for v in out["data"].values() if isinstance(v, dict)))
