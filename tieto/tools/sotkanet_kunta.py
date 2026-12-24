#!/usr/bin/env python3
"""Hae THL:n Sotkanetin rajapinnasta (REST 1.1, CC BY 4.0) yhden kunnan indikaattorit avainsanoilla.

Vain vakiokirjasto. Ajetaan GitHub Actionsissa (workflow `sotkanet-kunta`): työtila ei pääse sotkanet.fi:hin.

  python3 sotkanet_kunta.py --kunta Kuopio --vuodet 2015-2025 --avainsanat asumistu toimeentulotu --ulos tulos.json

Rajaus: indikaattori valitaan, jos sen suomenkielinen nimi sisältää jonkin avainsanan (pienillä kirjaimilla).
Kaikki osumat tallennetaan nimineen ja metatietoineen; valinta tulkintaan tehdään myöhemmin käsin.
Rajapinta: https://sotkanet.fi/sotkanet/fi/ohje (indicators, regions, json?indicator=&years=&genders=).
"""
import argparse
import json
import time
import urllib.parse
import urllib.request

BASE = "https://sotkanet.fi/rest/1.1/"
UA = "ACI-Geno sotkanet_kunta.py (github.com/AetherContinuity/ACI-Geno)"


def hae(polku, params=None, yritykset=3):
    url = BASE + polku + ("?" + urllib.parse.urlencode(params, doseq=True) if params else "")
    viim = None
    for n in range(yritykset):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return url, r.status, json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa: BLE001 — kirjataan ja yritetään uudelleen
            viim = e
            time.sleep(5 * (n + 1))
    raise RuntimeError(f"{url}: {viim}")


def nimi(o):
    t = o.get("title")
    return (t.get("fi") if isinstance(t, dict) else t) or ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kunta", required=True)
    ap.add_argument("--vuodet", default="2015-2025")
    ap.add_argument("--avainsanat", nargs="+", required=True)
    ap.add_argument("--ulos", required=True)
    a = ap.parse_args()
    v0, v1 = (int(x) for x in a.vuodet.split("-"))
    loki = []

    url, st, alueet = hae("regions")
    loki.append({"url": url, "http": st, "rivit": len(alueet)})
    osumat = [r for r in alueet if nimi(r) == a.kunta and r.get("category") == "KUNTA"]
    if len(osumat) != 1:
        raise SystemExit(f"kunta {a.kunta}: {len(osumat)} osumaa")
    alue = osumat[0]

    url, st, indit = hae("indicators")
    loki.append({"url": url, "http": st, "rivit": len(indit)})
    avs = [s.lower() for s in a.avainsanat]
    valitut = [i for i in indit if any(s in nimi(i).lower() for s in avs)]

    tulos = []
    for i in valitut:
        time.sleep(1)
        url, st, rivit = hae("json", {"indicator": i["id"], "years": list(range(v0, v1 + 1)), "genders": "total"})
        loki.append({"url": url, "http": st, "rivit": len(rivit)})
        arvot = sorted(({"vuosi": r.get("year"), "arvo": r.get("value"), "absarvo": r.get("absValue")}
                        for r in rivit if r.get("region") == alue["id"]), key=lambda x: x["vuosi"])
        time.sleep(1)
        _, _, meta = hae(f"indicators/{i['id']}")
        tulos.append({"id": i["id"], "nimi": nimi(i), "kuvaus": (meta.get("description") or {}).get("fi"),
                      "tuottaja": meta.get("organization"),
                      "paivitetty": meta.get("data-updated"), "arvot": arvot})

    out = {"lahde": "THL Sotkanet REST 1.1 (CC BY 4.0)", "kunta": {"nimi": a.kunta, "id": alue["id"], "koodi": alue.get("code")},
           "vuodet": [v0, v1], "avainsanat": a.avainsanat, "indikaattorit": tulos, "haut": loki}
    json.dump(out, open(a.ulos, "w"), ensure_ascii=False, indent=1)
    print(f"{len(tulos)} indikaattoria, {sum(len(t['arvot']) for t in tulos)} arvoa")
    for t in tulos:
        print(t["id"], t["nimi"], [(x["vuosi"], x["arvo"]) for x in t["arvot"][-3:]])


if __name__ == "__main__":
    main()
