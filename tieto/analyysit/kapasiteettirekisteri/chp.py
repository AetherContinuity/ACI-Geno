"""CHP-teho tyypeittäin ja pääpolttoaineittain Energiaviraston voimalaitosrekisteristä.

Syöte: säävarma-CSV (sarakkeet nimi, yritys, laitospaikka, tyyppi, maksimi_mw, tunti_mw,
kayttovalmiudesta_poistettu_mw, paapolttoaine), sama muoto kuin ev-voimalaitosrekisteri-*-saavarma.csv.
Käyttö: python3 -I chp.py <saavarma.csv> <rekisterin_paiva> > chp-<paiva>.json
Ajetaan jokaisesta uudesta rekisteriversiosta; vertailu riveittäin päivän mukaan (aikasarjasääntö).
"""
import csv, json, sys
from collections import defaultdict

TYYPIT = ("Kaukolämpö CHP", "Teollisuus CHP")
polku, paiva = sys.argv[1], sys.argv[2]
rivit = [r for r in csv.DictReader(open(polku, encoding="utf-8")) if r["tyyppi"] in TYYPIT]
f = lambda x: float(x or 0)
out = {"rekisteri": paiva, "lahde": polku.split("/")[-1], "tyypeittain": {}}
for t in TYYPIT:
    pa = defaultdict(lambda: {"n": 0, "maksimi_mw": 0.0, "tunti_mw": 0.0, "poistettu_mw": 0.0})
    for r in rivit:
        if r["tyyppi"] != t:
            continue
        a = pa[r["paapolttoaine"] or "(ei ilmoitettu)"]
        a["n"] += 1; a["maksimi_mw"] += f(r["maksimi_mw"]); a["tunti_mw"] += f(r["tunti_mw"])
        a["poistettu_mw"] += f(r["kayttovalmiudesta_poistettu_mw"])
    rows = {k: {kk: round(vv, 1) if isinstance(vv, float) else vv for kk, vv in v.items()}
            for k, v in sorted(pa.items(), key=lambda x: -x[1]["maksimi_mw"])}
    out["tyypeittain"][t] = {"yhteensa": {k: round(sum(r[k] for r in rows.values()), 1) for k in ("maksimi_mw", "tunti_mw", "poistettu_mw")},
                             "polttoaineittain": rows}
json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
