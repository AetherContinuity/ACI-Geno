#!/usr/bin/env python3
"""Päijänne vs Iisvesi: ENNAKKOKIRJAUS-2026-12-21.md + POIKKEAMAT.md. Vain standardikirjasto.
Ajo: python3 analyysi.py [--talvi-edellinen-joulukuu]
"""
import argparse
import calendar
import csv
import json
import math
import pathlib
import sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / 'iisvesi-jaasarja'))
import iisvesi_jaatrendit as mk  # noqa: E402  (Sen, MK Hamed–Rao)
from vertailu_savia import pettitt  # noqa: E402

OFFSET_2029 = 7571.1  # POIKKEAMAT 1
A, B, C = (1929, 1963), (1964, 2004), (2005, 2025)


def load(entity, paikka, start=None, end=None, add=0.0):
    rows = json.loads((ROOT / 'data' / f'syke_{entity.lower()}_{paikka}.json').read_text())['value']
    out = {}
    for r in rows:
        d = r['Aika'][:10]
        if r['Arvo'] is None or (start and d < start) or (end and d > end):
            continue
        out[d] = float(r['Arvo']) + add
    return out


def series():
    w_i = load('Vedenkorkeus', 1966)
    w_p = {**load('Vedenkorkeus', 2029, end='1940-12-31', add=OFFSET_2029), **load('Vedenkorkeus', 2030, start='1941-01-01')}
    q_i = {**load('Virtaama', 1006, end='1993-12-31'), **load('Virtaama', 1005, start='1994-01-01')}
    q_p = {**load('Virtaama', 1032), **load('Virtaama', 1034), **load('Virtaama', 1033)}
    return {'Iisvesi': (w_i, q_i), 'Päijänne': (w_p, q_p)}


def monthly(daily):
    """{(v,kk): (keskiarvo, min, kattavuus)}"""
    acc = defaultdict(list)
    for d, x in daily.items():
        acc[(int(d[:4]), int(d[5:7]))].append(x)
    return {k: (sum(v) / len(v), min(v), len(v) / calendar.monthrange(*k)[1]) for k, v in acc.items()}


def ok(m, keys):
    return all(k in m and m[k][2] >= 0.9 for k in keys)


def seasonal(m, y, months):
    keys = [(y + dy, mm) for dy, mm in months]
    if not ok(m, keys):
        return None
    tot = sum(m[k][0] * calendar.monthrange(*k)[1] for k in keys)
    return tot / sum(calendar.monthrange(*k)[1] for k in keys)


def variables(w, q, y, prev_dec):
    mw, mq = monthly(w), monthly(q)
    winter = [(-1, 12), (0, 1), (0, 2)] if prev_dec else [(0, 1), (0, 2), (0, 12)]
    out = {
        'W talvi': seasonal(mw, y, winter),
        'W kevät': seasonal(mw, y, [(0, 3), (0, 4), (0, 5)]),
        'W kesä': seasonal(mw, y, [(0, 6), (0, 7), (0, 8)]),
        'W syksy': seasonal(mw, y, [(0, 9), (0, 10), (0, 11)]),
        'W kevätminimi': min(mw[(y, 3)][1], mw[(y, 4)][1]) if ok(mw, [(y, 3), (y, 4)]) else None,
        'W vuosiamplitudi': (max(mw[(y, k)][0] for k in range(1, 13)) - min(mw[(y, k)][0] for k in range(1, 13)))
        if ok(mw, [(y, k) for k in range(1, 13)]) else None,
        'Q talvi': seasonal(mq, y, winter),
        'Q kesä': seasonal(mq, y, [(0, 6), (0, 7), (0, 8)]),
    }
    return out


def mann_whitney(x, y):
    n1, n2 = len(x), len(y)
    allv = sorted([(v, 0) for v in x] + [(v, 1) for v in y])
    ranks, i = [0.0] * len(allv), 0
    ties = 0
    while i < len(allv):
        j = i
        while j + 1 < len(allv) and allv[j + 1][0] == allv[i][0]:
            j += 1
        for k in range(i, j + 1):
            ranks[k] = (i + j) / 2 + 1
        t = j - i + 1
        ties += t ** 3 - t
        i = j + 1
    r1 = sum(r for r, (_, g) in zip(ranks, allv) if g == 0)
    u = r1 - n1 * (n1 + 1) / 2
    n = n1 + n2
    var = n1 * n2 / 12 * ((n + 1) - ties / (n * (n - 1)))
    z = (u - n1 * n2 / 2) / math.sqrt(var)
    return z, 2 * (1 - mk.norm_cdf(abs(z)))


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, run = [0.0] * len(ps), 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - r) * ps[i]))
        adj[i] = run
    return adj


def median(v):
    s = sorted(v)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--talvi-edellinen-joulukuu', action='store_true')
    prev = ap.parse_args().talvi_edellinen_joulukuu
    tag = '_herkkyys_talvi' if prev else ''
    s = series()
    raw = {lake: {y: variables(w, q, y, prev) for y in range(A[0], C[1] + 1)} for lake, (w, q) in s.items()}
    names = list(raw['Iisvesi'][A[0]])

    # anomaliat / suhteet oman jakson A tasoon
    norm = {}
    for lake in raw:
        norm[lake] = {}
        for v in names:
            base_vals = [raw[lake][y][v] for y in range(A[0], A[1] + 1) if raw[lake][y][v] is not None]
            base = sum(base_vals) / len(base_vals)
            norm[lake][v] = {y: (None if raw[lake][y][v] is None else
                                 (raw[lake][y][v] / base if v.startswith('Q') else raw[lake][y][v] - base))
                             for y in raw[lake]}

    diff = {v: {y: norm['Päijänne'][v][y] - norm['Iisvesi'][v][y] for y in raw['Iisvesi']
                if norm['Päijänne'][v][y] is not None and norm['Iisvesi'][v][y] is not None} for v in names}

    def per(v, p):
        return [x for y, x in diff[v].items() if p[0] <= y <= p[1]]

    res = []
    for comp, (p0, p1) in [('B vs A', (A, B)), ('C vs B', (B, C))]:
        zs = [mann_whitney(per(v, p1), per(v, p0)) for v in names]
        adj = holm([p for _, p in zs])
        for v, (z, p), pa in zip(names, zs, adj):
            res.append({'muuttuja': v, 'vertailu': comp, 'n0': len(per(v, p0)), 'n1': len(per(v, p1)),
                        'mediaani0': round(median(per(v, p0)), 3), 'mediaani1': round(median(per(v, p1)), 3),
                        'z': round(z, 2), 'p': round(p, 4), 'p_holm': round(pa, 4)})
    pet = []
    for v in names:
        yrs = sorted(diff[v])
        i, k, p = pettitt([diff[v][y] for y in yrs])
        pet.append({'muuttuja': v, 'n': len(yrs), 'uusi_taso_alkaen': yrs[i + 1], 'K': k, 'p': round(p, 4)})
    desc = []
    for lake in raw:
        for v in names:
            pts = [(y, raw[lake][y][v]) for y in range(B[0], C[1] + 1) if raw[lake][y][v] is not None]
            r = mk.analyse([t for t, _ in pts], [x for _, x in pts])
            desc.append({'jarvi': lake, 'muuttuja': v, 'n': r['n'], 'sen_per_10v': r['sen_pv_per_10v'],
                         'ci95': f"{r['sen_ci95_ala']} … {r['sen_ci95_yla']}", 'z_hr': r['z_hr'], 'p_hr': r['p_hr']})

    out = ROOT / 'tulokset'
    out.mkdir(exist_ok=True)
    for name, rows in [('mann_whitney', res), ('pettitt', pet), ('trendit_1964_2025', desc)]:
        with (out / f'{name}{tag}.csv').open('w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    with (out / f'erotussarja{tag}.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['vuosi'] + names)
        for y in range(A[0], C[1] + 1):
            w.writerow([y] + [('' if y not in diff[v] else round(diff[v][y], 4)) for v in names])
    for r in res:
        print(f"{r['vertailu']} {r['muuttuja']:18} n {r['n0']}/{r['n1']} med {r['mediaani0']:+.3f} → {r['mediaani1']:+.3f} "
              f"z {r['z']:+.2f} p {r['p']:.4f} holm {r['p_holm']:.4f}")
    for r in pet:
        print(f"Pettitt {r['muuttuja']:18} n {r['n']} uusi taso {r['uusi_taso_alkaen']} p {r['p']}")
    for r in desc:
        print(f"{r['jarvi']:8} {r['muuttuja']:18} Sen/10v {r['sen_per_10v']:+.3f} [{r['ci95']}] p_HR {r['p_hr']}")


if __name__ == '__main__':
    main()
