"""DSR-testi talvi 2025–2026: laskeeko Suomen kulutus, kun day-ahead-hinta ylittää ERAA:n
FI-DSR-aktivointitasot (150–1 500 €/MWh)?

Menetelmä (kuvaileva, ei lukittu Q-mittaus):
1. Tuntitaso UTC. Kulutus = DS 124 tunnin keskiarvo. Hinta = FI day-ahead tunnin keskiarvo.
2. Lämpötila = FMI-asemien Helsinki, Jyväskylä, Kuopio, Oulu keskiarvo (ogas3 data/itameri/lampotila-2025-2027.json).
3. Perusmalli (OLS) sovitetaan tunneille, joilla hinta < 100 €/MWh:
   kulutus ~ T + T^2 + T24 (edellisen 24 h ka) + tunti (24) × arki/viikonloppu + pyhä.
4. Jäännös = toteutunut − malli. DSR näkyisi negatiivisena jäännöksenä korkean hinnan tunteina.
5. Harhan tarkistus: jäännös hinnan < 100 tunneilla kylmimmässä lämpötilakymmenyksessä (ei hintasignaalia).
Vain vakiokirjasto."""
import json, sys, math, datetime as dt
from collections import defaultdict

SYOTE, LAMPO, ULOS = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open(SYOTE))
L = json.load(open(LAMPO))

def tunneittain(m):
    h = defaultdict(list)
    for k, v in m.items():
        if v is not None:
            h[k[:13]].append(v)
    return {k: sum(v) / len(v) for k, v in h.items()}

C = tunneittain(d["kulutus_mw_15min"])
P = tunneittain(d["hinta_eur_mwh"])
AS = ["Helsinki", "Jyvaskyla", "Kuopio", "Oulu"]
T = {}
for i, h in enumerate(L["tunnit"]):
    v = [L["lampotila_c"][a][i] for a in AS if L["lampotila_c"][a][i] is not None]
    if len(v) == len(AS):
        T[h] = sum(v) / len(v)

PYHAT = {"2025-12-24", "2025-12-25", "2025-12-26", "2025-12-31", "2026-01-01", "2026-01-06"}

def t24(h):
    t0 = dt.datetime.strptime(h, "%Y-%m-%dT%H")
    v = [T.get((t0 - dt.timedelta(hours=i)).strftime("%Y-%m-%dT%H")) for i in range(1, 25)]
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if len(v) >= 20 else None

rivit = []
for h in sorted(C):
    if not ("2025-12-01" <= h < "2026-03-01") or h not in P or h not in T:
        continue
    a = t24(h)
    if a is None:
        continue
    t0 = dt.datetime.strptime(h, "%Y-%m-%dT%H")
    paikallinen = t0 + dt.timedelta(hours=2)  # EET talvella
    vkl = paikallinen.weekday() >= 5
    pyha = paikallinen.strftime("%Y-%m-%d") in PYHAT
    rivit.append({"h": h, "c": C[h], "p": P[h], "t": T[h], "t24": a,
                  "tunti": paikallinen.hour, "vkl": vkl, "pyha": pyha})

def x(r):
    v = [1.0, r["t"], r["t"] ** 2, r["t24"], 1.0 if r["pyha"] else 0.0]
    for k in range(1, 24):
        v.append(1.0 if (r["tunti"] == k and not r["vkl"]) else 0.0)
    for k in range(24):
        v.append(1.0 if (r["tunti"] == k and r["vkl"]) else 0.0)
    return v

def ols(X, y):
    n = len(X[0])
    A = [[0.0] * n for _ in range(n)]
    b = [0.0] * n
    for xi, yi in zip(X, y):
        for i in range(n):
            if xi[i] == 0.0:
                continue
            b[i] += xi[i] * yi
            for j in range(n):
                A[i][j] += xi[i] * xi[j]
    for i in range(n):
        A[i][i] += 1e-6
    # Gauss–Jordan
    M = [A[i] + [b[i]] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        M[c] = [v / pv for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0.0:
                f = M[r][c]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]

opetus = [r for r in rivit if r["p"] < 100]
beta = ols([x(r) for r in opetus], [r["c"] for r in opetus])
for r in rivit:
    r["malli"] = sum(a * b for a, b in zip(beta, x(r)))
    r["jaannos"] = r["c"] - r["malli"]

def tiivis(rs):
    if not rs:
        return {"n": 0}
    j = sorted(r["jaannos"] for r in rs)
    n = len(j)
    ka = sum(j) / n
    sd = math.sqrt(sum((v - ka) ** 2 for v in j) / (n - 1)) if n > 1 else None
    return {"n": n, "jaannos_ka_mw": round(ka), "jaannos_mediaani_mw": round(j[n // 2]),
            "keskivirhe_mw": round(sd / math.sqrt(n)) if sd else None,
            "lampotila_ka": round(sum(r["t"] for r in rs) / n, 1),
            "kulutus_ka_mw": round(sum(r["c"] for r in rs) / n)}

kaistat = [("<100", 0, 100), ("100–150", 100, 150), ("150–250", 150, 250), ("250–500", 250, 500), ("≥500", 500, 1e9)]
tulos = {"kaistat": {k: tiivis([r for r in rivit if lo <= r["p"] < hi]) for k, lo, hi in kaistat}}

# Opetusjoukon sovitus
res = [r["jaannos"] for r in opetus]
ka = sum(r["c"] for r in opetus) / len(opetus)
ss_tot = sum((r["c"] - ka) ** 2 for r in opetus)
tulos["opetus"] = {"n": len(opetus), "R2": round(1 - sum(v * v for v in res) / ss_tot, 3),
                   "jaannos_sd_mw": round(math.sqrt(sum(v * v for v in res) / len(res)))}

# Harhan tarkistus: kylmin kymmenys, halpa vs kallis
tt = sorted(r["t"] for r in rivit)
raja = tt[len(tt) // 10]
tulos["kylmin_kymmenys"] = {"raja_c": round(raja, 1),
                            "hinta_lt_100": tiivis([r for r in rivit if r["t"] <= raja and r["p"] < 100]),
                            "hinta_ge_150": tiivis([r for r in rivit if r["t"] <= raja and r["p"] >= 150])}

# Jaksot: peräkkäiset tunnit hinta >= 150; jäännös jakson tunnin mukaan
jaksot, nyk = [], []
for r in rivit:
    if r["p"] >= 150 and nyk and (dt.datetime.strptime(r["h"], "%Y-%m-%dT%H") - dt.datetime.strptime(nyk[-1]["h"], "%Y-%m-%dT%H")).total_seconds() == 3600:
        nyk.append(r)
    elif r["p"] >= 150:
        if nyk:
            jaksot.append(nyk)
        nyk = [r]
    else:
        if nyk:
            jaksot.append(nyk)
        nyk = []
if nyk:
    jaksot.append(nyk)
pit = sorted((len(j) for j in jaksot), reverse=True)
tulos["jaksot_ge_150"] = {"lukumaara": len(jaksot), "pisimmat_h": pit[:10],
                          "tunnit_yhteensa": sum(pit)}
asema = defaultdict(list)
for j in jaksot:
    for i, r in enumerate(j):
        asema["1–2" if i < 2 else "3–6" if i < 6 else "7–12" if i < 12 else "13+"].append(r)
tulos["jaannos_jakson_kohdan_mukaan"] = {k: tiivis(asema[k]) for k in ["1–2", "3–6", "7–12", "13+"]}
tulos["huom"] = ("Kuvaileva. Korkea hinta osuu kylmiin huipputunteihin; jos malli aliarvioi kulutusta ääripakkasella, "
                 "jäännös on harhaisesti positiivinen ja peittää joustoa. Siksi kylmimmän kymmenyksen vertailu.")
tulos["syote_sha256"] = d.get("sha256")
json.dump(tulos, open(ULOS, "w"), ensure_ascii=False, indent=1)
print(json.dumps(tulos, ensure_ascii=False, indent=1))
