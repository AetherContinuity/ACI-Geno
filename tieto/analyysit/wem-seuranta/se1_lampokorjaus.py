"""Kulutuksen muutos 2025 -> 2026 lämpötilakorjattuna (SE1–SE4, FI) ja SE1–FI-virran katto. Kuvaileva, ei ennuste.

Malli, vuorokausikeskiarvot: kulutus = kuukausivakio + a*max(0, 12 - T) + b*viikonloppu + c*(vuosi 2026); tulos on c.
T: SE1, SE2 = 0,7 Luulaja + 0,3 Kiiruna; SE3, SE4, FI = 0,4 Helsinki + 0,25 Tampere + 0,2 Kuopio + 0,15 Oulu.
Painot ovat arvioita [A]; SE3:n ja SE4:n lämpötila on Suomesta, joten niiden korjaus on karkea.
Keskivirhe: Newey–West, 14 vrk. 28.3. on jätetty pois (SE1:n kulutussarjan poikkeama), samoin 31.12. (SE1:n sarja päättyy kesken päivän).
Käyttö: python3 -I se1_lampokorjaus.py (kansiossa) > se1-lampokorjaus.json
"""
import csv, datetime as dt, gzip, json, os, sys

H = os.path.dirname(os.path.abspath(__file__))


def lue(nimi):
    return {r["tunti_utc"]: r for r in csv.DictReader(gzip.open(os.path.join(H, nimi), "rt"))}


S, A = lue("se1-tunnit-2025-2026.csv.gz"), lue("alueet-lampotila-tunnit-2025-2026.csv.gz")
ALUE = {"SE1": lambda t: S.get(t, {}).get("kulutus_mw"), **{z: (lambda t, k=k: A[t][k]) for z, k in
        (("SE2", "se2_mw"), ("SE3", "se3_mw"), ("SE4", "se4_mw"), ("FI", "fi_mw"))}}
ka = lambda v: sum(v) / len(v)


def lampo(t, pohjoinen):
    p = {"lulea": .7, "kiruna": .3} if pohjoinen else {"helsinki": .4, "tampere": .25, "kuopio": .2, "oulu": .15}
    return sum(w * float(A[t][f"t_{k}_c"]) for k, w in p.items())


def kaanna(M):
    n = len(M)
    a = [r[:] + [float(i == j) for j in range(n)] for i, r in enumerate(M)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(a[k][i]))
        a[i], a[p] = a[p], a[i]
        a[i] = [x / a[i][i] for x in a[i]]
        for k in range(n):
            if k != i:
                a[k] = [x - a[k][i] * y for x, y in zip(a[k], a[i])]
    return [r[n:] for r in a]


def sovita(alue, tunnit=range(24), raja=12, kuukaudet=True):
    d = {}
    for t in A:
        if t[5:10] == "03-28" or t[5:10] >= "12-31" or int(t[11:13]) not in tunnit:
            continue
        v = ALUE[alue](t)
        if v and A[t]["t_lulea_c"] != "" and A[t]["t_helsinki_c"] != "":
            d.setdefault(t[:10], []).append((float(v), lampo(t, alue in ("SE1", "SE2"))))
    X, y = [], []
    pv = sorted(d)
    for k in pv:
        m = int(k[5:7])
        X.append([float(k >= "2026"), max(0, raja - ka([x[1] for x in d[k]])), float(dt.date.fromisoformat(k).weekday() > 4),
                  *([float(m == i) for i in range(1, 13)] if kuukaudet else [1.0])])
        y.append(ka([x[0] for x in d[k]]))
    n = len(X[0])
    B = kaanna([[sum(r[i] * r[j] for r in X) for j in range(n)] for i in range(n)])
    Xy = [sum(r[i] * v for r, v in zip(X, y)) for i in range(n)]
    b = [sum(p * q for p, q in zip(B[i], Xy)) for i in range(n)]
    u = [v - sum(p * q for p, q in zip(r, b)) for r, v in zip(X, y)]
    g = [e * sum(p * q for p, q in zip(B[0], r)) for r, e in zip(X, u)]   # Newey–West vuosikertoimelle
    var = sum(x * x for x in g) + 2 * sum((1 - l / 15) * sum(p * q for p, q in zip(g[l:], g)) for l in range(1, 15))
    v25 = ka([v for k, v in zip(pv, y) if k < "2026"])
    v26 = ka([v for k, v in zip(pv, y) if k >= "2026"])
    return {"keskiteho_2025_mw": round(v25), "raaka_mw": round(v26 - v25), "korjattu_mw": round(b[0]), "keskivirhe_mw": round(var ** .5),
            "raaka_pros": round(100 * (v26 / v25 - 1), 1), "korjattu_pros": round(100 * b[0] / v25, 1)}


def kvantiili(v, q):
    v = sorted(v)
    return round(v[int(q * (len(v) - 1))])


netto = {t: float(r["fi_vienti_mw"]) - float(r["fi_tuonti_mw"]) for t, r in S.items() if r["fi_vienti_mw"] and r["fi_tuonti_mw"]}
twh = lambda v, c=1e9: round(sum(min(x, c) for t, x in netto.items() if t[:4] == v) / 1e6, 2)
json.dump({
    "_schema": "aci/wem-se1-lampokorjaus/v1",
    "alueet": {z: sovita(z) for z in ALUE},
    "se1_yo_22_03_utc": sovita("SE1", (22, 23, 0, 1, 2, 3)), "se1_paiva_09_14_utc": sovita("SE1", range(9, 15)),
    "se1_herkkyys": {"raja_15": sovita("SE1", raja=15), "raja_17": sovita("SE1", raja=17), "ilman_kuukausivakioita": sovita("SE1", kuukaudet=False)},
    "se1_kulutuskvantiilit_mw": {q: {v: kvantiili([float(r["kulutus_mw"]) for t, r in S.items() if t[:4] == v and r["kulutus_mw"]], float(q))
                                     for v in ("2025", "2026")} for q in ("0.02", "0.1", "0.5")},
    "se1_fi_huippu_mw": {n: max(v for t, v in netto.items() if a <= t[:10] <= b) for n, a, b in
                         (("2025-11-01..10", "2025-11-01", "2025-11-10"), ("2025-11-15..30", "2025-11-15", "2025-11-30"))},
    "se1_fi_twh": {"2025": twh("2025"), "2026": twh("2026"), **{f"2026_katto_{c}": twh("2026", c) for c in (1200, 1300, 1500)}},
}, sys.stdout, ensure_ascii=False, indent=1)
