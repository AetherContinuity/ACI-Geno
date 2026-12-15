"""Tuontivarmuus, vaihe 1 (kuvaileva, ei lukittu Q-mittaus). Talvi 2025-2026, MARIa edeltävä vertailutaso.

Kysymys: paljonko tuontia Suomeen todella tuli tiukkoina tunteina, miltä rajoilta, ja missä tilassa
naapurit olivat samaan aikaan?

Tiukat tunnit (UTC-tunti, 1.12.2025-1.3.2026):
  A = FI day-ahead >= 150 EUR/MWh (sama raja kuin dsr-2026)
  B = FI-kulutuksen ylin 5 % (DS 124)
  C = kylmin 10 % (FMI Helsinki, Jyväskylä, Kuopio, Oulu ka.)
Nettotuonti rajalta X = virta X->FI - virta FI->X (ENTSO-E A11, tunnin ka.). Positiivinen = tuontia Suomeen.
Naapurin samanaikaisuus = naapurin kulutus omassa talven ylimmässä 10 %:ssa samalla tunnilla.
Hintakytkentä = |FI - naapuri| < 0,5 EUR/MWh. Flow-based-kytkennässä hintaero EI yksin osoita, että juuri tämä
raja oli täynnä (sitova rajoite voi olla muualla); siksi rajan käyttöaste raportoidaan erikseen (virta / talven max).
Kestotuonti = suurin liukuva 24/72/144/168 h keskiarvo nettotuonnista. Se on toteutunut markkinatulos, ei kapasiteetti.
Korjaus 15.12.2026 ChatGPT:n tarkastuksen jälkeen: puuttuva virtatunti hylätään (ei nollaa), tuntien peräkkäisyys
tarkistetaan. Kumpikaan ei muuttanut tuloksia (0 puuttuvaa, 0 aukkoa).
Vain vakiokirjasto."""
import json, sys
from collections import defaultdict

SYOTE, DSR, LAMPO, ULOS = sys.argv[1:5]
d, s, L = json.load(open(SYOTE)), json.load(open(DSR)), json.load(open(LAMPO))

def tunneittain(m):
    h = defaultdict(list)
    for k, v in m.items():
        if v is not None:
            h[k[:13]].append(float(v))
    return {k: sum(v) / len(v) for k, v in h.items() if "2025-12-01" <= k < "2026-03-01"}

C = tunneittain(s["kulutus_mw_15min"])
P = {"FI": tunneittain(s["hinta_eur_mwh"])} | {z: tunneittain(v) for z, v in d["hinta_eur_mwh"].items()}
K = {z: tunneittain(v) for z, v in d["kulutus_mw"].items()}
V = {k: tunneittain(v) for k, v in d["virrat_mw"].items()}
RAJAT = ["SE1", "SE3", "EE", "NO4"]
NET = {}
for n in RAJAT:
    i, o = V.get(f"{n}_to_FI", {}), V.get(f"FI_to_{n}", {})
    NET[n] = {h: i[h] - o[h] for h in set(i) & set(o)}  # molemmat suunnat oltava
AS = ["Helsinki", "Jyvaskyla", "Kuopio", "Oulu"]
T = {}
for i, h in enumerate(L["tunnit"]):
    v = [L["lampotila_c"][a][i] for a in AS if L["lampotila_c"][a][i] is not None]
    if len(v) == len(AS):
        T[h] = sum(v) / len(v)

tunnit = sorted(h for h in C if h in P["FI"] and all(h in NET[n] for n in RAJAT))
import datetime as _dt
_ts = [_dt.datetime.strptime(h, "%Y-%m-%dT%H") for h in tunnit]
AUKOT = sum(1 for a, b in zip(_ts, _ts[1:]) if b - a != _dt.timedelta(hours=1))

def kvantiili(xs, q):
    xs = sorted(xs); return xs[min(len(xs) - 1, int(q * len(xs)))]

MAXNET = {n: max(NET[n][h] for h in tunnit) for n in RAJAT}
c95 = kvantiili([C[h] for h in tunnit], 0.95)
t10 = kvantiili([T[h] for h in tunnit if h in T], 0.10)
k90 = {z: kvantiili(list(v.values()), 0.90) for z, v in K.items() if v}
JOUKOT = {
    "kaikki": tunnit,
    "A_hinta_ge150": [h for h in tunnit if P["FI"][h] >= 150],
    "B_kulutus_ylin5pct": [h for h in tunnit if C[h] >= c95],
    "C_kylmin10pct": [h for h in tunnit if T.get(h, 99) <= t10],
}

def ka(xs):
    xs = [x for x in xs if x is not None]; return round(sum(xs) / len(xs), 1) if xs else None

def kuvaa(hs):
    r = {"tunteja": len(hs), "fi_kulutus_mw": ka([C[h] for h in hs]), "fi_hinta": ka([P["FI"][h] for h in hs])}
    yht = [sum(NET[n].get(h, 0.0) for n in RAJAT) for h in hs]
    r["nettotuonti_yht_mw"] = {"ka": ka(yht), "min": round(min(yht)), "max": round(max(yht)),
                               "p90": round(kvantiili(yht, 0.9)) if yht else None}
    r["nettotuonti_rajoittain_mw"] = {n: ka([NET[n].get(h) for h in hs]) for n in RAJAT}
    r["rajan_kayttoaste_ge90pct_osuus"] = {n: round(sum(1 for h in hs if NET[n][h] >= 0.9 * MAXNET[n]) / len(hs), 3)
                                           for n in ("SE1", "SE3") if hs}
    r["ee_tuontitunteja"] = sum(1 for h in hs if NET["EE"][h] > 0)
    r["vienti_viroon_osuus_tunneista"] = round(sum(1 for h in hs if NET["EE"].get(h, 0) < 0) / len(hs), 3) if hs else None
    r["naapurin_hinta"] = {z: ka([P[z].get(h) for h in hs]) for z in P if z != "FI"}
    r["hintakytkenta_osuus"] = {z: round(sum(1 for h in hs if h in P[z] and abs(P[z][h] - P["FI"][h]) < 0.5) / len(hs), 3)
                                for z in ("SE1", "SE3", "EE") if hs}
    r["naapuri_omassa_huipussa_osuus"] = {z: round(sum(1 for h in hs if K[z].get(h, -1) >= k90[z]) / len(hs), 3)
                                          for z in k90 if hs}
    return r

YHT = [sum(NET[n][h] for n in RAJAT) for h in tunnit]
SE = [NET["SE1"][h] + NET["SE3"][h] for h in tunnit]
def liukuva(xs, w):
    m = [sum(xs[i:i + w]) / w for i in range(len(xs) - w + 1)]
    i = max(range(len(m)), key=m.__getitem__)
    return {"ka_mw": round(m[i]), "alku": tunnit[i]}
KESTO = {f"{w}h": {"nettotuonti": liukuva(YHT, w), "SE1_SE3": liukuva(SE, w)} for w in (24, 72, 144, 168)}

# Pisin yhtenäinen A-jakso ja tuonti sen aikana
A = set(JOUKOT["A_hinta_ge150"]); jaksot, cur = [], []
for h in tunnit:
    if h in A: cur.append(h)
    elif cur: jaksot.append(cur); cur = []
if cur: jaksot.append(cur)
pisin = max(jaksot, key=len) if jaksot else []

tulos = {"menetelma": __doc__, "rajat": {"kulutus_p95_mw": round(c95), "lampo_p10_c": round(t10, 1),
                                          "naapurin_kulutus_p90_mw": {z: round(v) for z, v in k90.items()}},
         "joukot": {k: kuvaa(v) for k, v in JOUKOT.items()},
         "pisin_A_jakso": {"alku": pisin[0] if pisin else None, "tunteja": len(pisin), **(kuvaa(pisin) if pisin else {})},
         "suurin_havaittu_nettotuonti_mw": round(max(YHT)),
         "kestotuonti_suurin_liukuva": KESTO,
         "rajan_talven_max_nettotuonti_mw": {n: round(v) for n, v in MAXNET.items()},
         "aikaleima_aukkoja": AUKOT,
         "kattavuus": {"tunteja": len(tunnit), "virrat": {k: len(v) for k, v in V.items()},
                       "hinnat": {k: len(v) for k, v in P.items()}, "kulutus": {k: len(v) for k, v in K.items()}}}
json.dump(tulos, open(ULOS, "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in tulos.items() if k != "menetelma"}, ensure_ascii=False, indent=1))
