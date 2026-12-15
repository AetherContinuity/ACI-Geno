"""Tuontivarmuus, vaihe 1b: säätösähkö (mFRR) samoina tiukkoina tunteina, talvi 2025-2026. Kuvaileva, ei Q-mittaus.

Syöte: WEM:n lukittu kalibrointiaineisto (sivuston repo tools/data/rp-margin-talvi-2025-2026.json, tiiviste
11b0dc5b68a2, rev 3, lukittu 16.9.2026): Fingrid DS 373 tarjottu ylössäätö (ei epäkäytettäviä tarjouksia),
DS 342 aktivoitu mFRR (+ ylös), DS 244 ylössäätöhinta, 15 min. Ei uutta hakua.
RP_margin = (tarjottu_ylös - max(0, aktivoitu)) / tarjottu_ylös (WEM § 14).
Tunnit ja joukot A/B/C sekä pisin A-jakso ja paras 144 h tuontijakso: analysoi.py / tulos.json.
Mittaa ennen MARIa: kotimainen korjauskyky (tarjottu ylössäätö) ja sen käyttö silloin, kun tuonti on suurimmillaan.
Vain vakiokirjasto."""
import json, sys, datetime as dt
from collections import defaultdict

RP, SYOTE, DSR, LAMPO, ULOS = sys.argv[1:6]
rp = json.load(open(RP))
assert rp["_content_hash"] == "11b0dc5b68a2", "kalibrointitiedosto muuttunut"
Q = rp["data"]
s, L = json.load(open(DSR)), json.load(open(LAMPO))

def tunneittain(m):
    h = defaultdict(list)
    for k, v in m.items():
        if v is not None:
            h[k[:13]].append(float(v))
    return {k: sum(v) / len(v) for k, v in h.items() if "2025-12-01" <= k < "2026-03-01"}

C, P = tunneittain(s["kulutus_mw_15min"]), tunneittain(s["hinta_eur_mwh"])
AS = ["Helsinki", "Jyvaskyla", "Kuopio", "Oulu"]
T = {}
for i, h in enumerate(L["tunnit"]):
    v = [L["lampotila_c"][a][i] for a in AS if L["lampotila_c"][a][i] is not None]
    if len(v) == len(AS):
        T[h] = sum(v) / len(v)
QH = defaultdict(list)
for k, v in Q.items():
    if "2025-12-01" <= k < "2026-03-01" and v.get("offered_up"):
        QH[k[:13]].append(v)
tunnit = sorted(h for h in C if h in P and h in QH)
xs = sorted(C[h] for h in tunnit); c95 = xs[int(0.95 * len(xs))]
ts = sorted(T[h] for h in tunnit if h in T); t10 = ts[int(0.10 * len(ts))]
tuonti = json.load(open(SYOTE.replace("syote.json", "tulos.json")))
pisin_alku = tuonti["pisin_A_jakso"]["alku"]; pisin_n = tuonti["pisin_A_jakso"]["tunteja"]
k144 = tuonti["kestotuonti_suurin_liukuva"]["144h"]["nettotuonti"]["alku"]

def jakso(alku, n):
    t0 = dt.datetime.strptime(alku, "%Y-%m-%dT%H")
    return [(t0 + dt.timedelta(hours=i)).strftime("%Y-%m-%dT%H") for i in range(n)]

JOUKOT = {
    "kaikki": tunnit,
    "A_hinta_ge150": [h for h in tunnit if P[h] >= 150],
    "B_kulutus_ylin5pct": [h for h in tunnit if C[h] >= c95],
    "C_kylmin10pct": [h for h in tunnit if T.get(h, 99) <= t10],
    "pisin_A_jakso": [h for h in jakso(pisin_alku, pisin_n) if h in QH],
    "paras_144h_tuontijakso": [h for h in jakso(k144, 144) if h in QH],
}

def kv(xs, q):
    xs = sorted(xs); return xs[min(len(xs) - 1, int(q * len(xs)))] if xs else None

def kuvaa(hs):
    q = [x for h in hs for x in QH[h]]
    up = [x["offered_up"] for x in q]; m = [x["margin"] for x in q]
    act = [max(0.0, x["activated"]) for x in q]; pr = [x["price"] for x in q if x["price"] is not None]
    da = [P[h] for h in hs]
    return {"tunteja": len(hs), "varttia": len(q),
            "tarjottu_ylos_mw": {"med": round(kv(up, .5)), "p10": round(kv(up, .1)), "min": round(min(up))},
            "aktivoitu_ylos_mw": {"ka": round(sum(act) / len(act)), "max": round(max(act))},
            "rp_margin": {"med": round(kv(m, .5), 3), "min": round(min(m), 3),
                          "alle_40pct_osuus": round(sum(1 for x in m if x < .4) / len(m), 4),
                          "alle_20pct_osuus": round(sum(1 for x in m if x < .2) / len(m), 4)},
            "ylossaatohinta": {"med": round(kv(pr, .5), 1), "max": round(max(pr), 1),
                               "ge500_varttia": sum(1 for x in pr if x >= 500)},
            "day_ahead_ka": round(sum(da) / len(da), 1)}

tulos = {"menetelma": __doc__, "rajat": {"kulutus_p95_mw": round(c95), "lampo_p10_c": round(t10, 1)},
         "jaksot": {"pisin_A": [pisin_alku, pisin_n], "paras_144h_tuonti": [k144, 144]},
         "joukot": {k: kuvaa(v) for k, v in JOUKOT.items()},
         "syote_tiiviste": rp["_content_hash"]}
json.dump(tulos, open(ULOS, "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in tulos.items() if k != "menetelma"}, ensure_ascii=False, indent=1))
