#!/usr/bin/env python3
"""Säviän vertailukoe (ENNAKKOKIRJAUS-SAVIA-2026-12-17.md).

Iisvesi (Paikka 277) vs Pielavesi Säviä (Paikka 275): samat trenditestit Säviälle, Pettittin muutoskohtatesti
kummallekin järvelle yhteisillä talvilla ja erotussarjalle Iisvesi − Säviä. Vain standardikirjasto.

  python3 vertailu_savia.py --fetch   # hae Säviän raakadata
  python3 vertailu_savia.py
"""
import argparse
import csv
import json
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import iisvesi_jaatrendit as m

RAW_S = m.ROOT / 'data' / 'syke_jaatjaanlahto_275.json'
SERIES_S = m.ROOT / 'data' / 'savia_jaasarja.csv'
OUT_TREND = m.ROOT / 'tulokset' / 'savia_jaatrendit.csv'
OUT_PETTITT = m.ROOT / 'tulokset' / 'savia_vertailu_pettitt.csv'

SUUREET = [('jäätyminen (x7)', 'jaatyminen_pv_1_9'), ('jäänlähtö (b4)', 'jaanlahto_doy'),
           ('jääkauden pituus', 'jaakausi_pv')]


def pettitt(x):
    """Pettitt (1979). Palauttaa (indeksi, K, p): muutos indeksin jälkeen, eli uusi taso alkaa x[idx+1]:stä."""
    n = len(x)
    # U_t = sum_{i<=t} sum_{j>t} sgn(x_i - x_j) = sum_{i<=t} V_i, V_i = sum_{kaikki j} sgn(x_i - x_j)
    v = [sum((xi > xj) - (xi < xj) for xj in x) for xi in x]
    u, best_u, best_k = 0, 0, 0
    for t in range(n - 1):
        u += v[t]
        if abs(u) > abs(best_u):
            best_u, best_k = u, t
    k = abs(best_u)
    p = min(1.0, 2 * math.exp(-6 * k * k / (n ** 3 + n ** 2)))
    return best_k, k, p


def median(v):
    s = sorted(v)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fetch', action='store_true')
    if ap.parse_args().fetch:
        m.fetch(275, RAW_S)
    iis = {s['talvi']: s for s in m.build_series(json.loads(m.RAW.read_text())['value'])}
    sav_list = m.build_series(json.loads(RAW_S.read_text())['value'])
    sav = {s['talvi']: s for s in sav_list}
    with SERIES_S.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(sav_list[0]))
        w.writeheader()
        w.writerows(sav_list)

    # 1. Säviän trendit samalla menetelmällä
    trend = []
    for nimi, key in SUUREET:
        off = 1 if key == 'jaatyminen_pv_1_9' else 0
        pts = [(s['talvi'] - off, s[key]) for s in sav_list if s[key] != '']
        for jakso, (a0, a1) in [('koko jakso', (0, 9999)), ('1995–2025', (1995, 2025))]:
            sel = [(t, v) for t, v in pts if a0 <= t <= a1]
            r = m.analyse([t for t, _ in sel], [v for _, v in sel])
            trend.append({'suure': nimi, 'jakso': jakso, 'vuodet': f'{sel[0][0]}–{sel[-1][0]}', **r})
    with OUT_TREND.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(trend[0]))
        w.writeheader()
        w.writerows(trend)

    # 2–3. Pettitt yhteisillä talvilla + erotussarja
    rows = []
    for nimi, key in SUUREET:
        yrs = sorted(y for y in iis if y in sav and iis[y][key] != '' and sav[y][key] != '')
        a = [iis[y][key] for y in yrs]
        b = [sav[y][key] for y in yrs]
        d = [x - y for x, y in zip(a, b)]
        for sarja, x in [('Iisvesi', a), ('Säviä', b), ('erotus Iisvesi − Säviä', d)]:
            i, k, p = pettitt(x)
            rows.append({'suure': nimi, 'sarja': sarja, 'talvet': f'{yrs[0]}–{yrs[-1]}', 'n': len(yrs),
                         'muutos_ensimmainen_uusi_talvi': yrs[i + 1], 'K': k, 'p': round(p, 4),
                         'mediaani_ennen': median(x[:i + 1]), 'mediaani_jalkeen': median(x[i + 1:])})
    with OUT_PETTITT.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    for r in trend:
        print(f"Säviä {r['suure']:18} {r['jakso']:10} {r['vuodet']:9} n={r['n']:3} Sen {r['sen_pv_per_10v']:+6.2f} "
              f"[{r['sen_ci95_ala']:+.2f}, {r['sen_ci95_yla']:+.2f}] z_HR {r['z_hr']:+5.2f} p_HR {r['p_hr']:.4f}")
    for r in rows:
        print(f"Pettitt {r['suure']:18} {r['sarja']:24} {r['talvet']} n={r['n']} uusi taso {r['muutos_ensimmainen_uusi_talvi']} "
              f"K={r['K']} p={r['p']} med {r['mediaani_ennen']} → {r['mediaani_jalkeen']}")


if __name__ == '__main__':
    main()
