"""Tulli Uljas ULJAS_KTAPA2: ulkomaankauppa SITC1 × maa × kuljetusmuoto (rajalla) × suunta, 12 viimeisintä kuukautta.
Ensin luokitukset (ktapa_class.json), sitten data yksi arvo per dimensio per kysely.
Ajetaan GitHub Actionsissa (Uljas ei vastaa työtilasta)."""
import json, urllib.request, urllib.parse, time, sys
B = "https://uljas.tulli.fi/uljas/graph/api.aspx?"
F = "/DATABASE/02 LOGISTIIKKATILASTOT/07 KULJETUSMUOTO/ULJAS_KTAPA2"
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
paino, arvo = "V3", "V1"
maa = find("Maa")
kaikki = next(x["code"] for x in maa["class"] if "kaikki" in x["text"].lower() or x["code"] in ("AA",))
print("maat yht", kaikki, [(x["code"], x["text"]) for x in maa["class"] if x["code"] in ("SE", "NO", "DE", "EE")])
suunnat = ["1", "2"]
out = {"lahde": "Tulli, Uljas, ULJAS_KTAPA2, CC BY 4.0", "jakso": "=FIRST*;12", "indikaattori": paino,
       "suunta": suunta and suunta["class"], "data": {}}
for s_ in [x["code"] for x in sitc["class"]]:
    for m in [kaikki, "SE", "NO"]:
        for k in ["1", "2", "3", "4"]:
            for d in suunnat:
                p = {"lang": "fi", "atype": "data", "konv": "json", "ifile": F, sitc["label"]: s_,
                     "Aika": "=FIRST*;12", maa["label"]: m, moodi["label"]: k, ind["label"]: paino}
                if d is not None: p[suunta["label"]] = d
                r = get(p)
                out["data"][f"{s_}|{m}|{k}|{d}"] = r if isinstance(r, dict) else {x["keys"][1]: x["vals"][0] for x in r}
    json.dump(out, open(OUT + "ktapa-12kk.json", "w"), ensure_ascii=False)
    print("SITC", s_, "valmis", flush=True)
json.dump(out, open(OUT + "ktapa-12kk.json", "w"), ensure_ascii=False)
print("valmis", len(out["data"]), "virheitä", sum(1 for v in out["data"].values() if isinstance(v, dict)))
