#!/usr/bin/env python3
"""Kesän vähävetisyys: ENNAKKOKIRJAUS-2026-12-21.md. Data: ../paijanne-iisvesi-saannostely/data. Vain standardikirjasto."""
import csv
import datetime as dt
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / 'paijanne-iisvesi-saannostely'))
sys.path.insert(0, str(ROOT.parent / 'iisvesi-jaasarja'))
import analyysi as pi  # noqa: E402  (series, mann_whitney, holm, median)
import iisvesi_jaatrendit as mk  # noqa: E402
from vertailu_savia import pettitt  # noqa: E402

A, BC, B, C = (1929, 1963), (1964, 2025), (1964, 2004), (2005, 2025)


def min30(daily, y):
    days = [(dt.date(y, 6, 1) + dt.timedelta(d)).isoformat() for d in range(122)]
    vals = [daily.get(d) for d in days]
    if sum(v is None for v in vals) > 12:
        return None
    best = None
    for i in range(122 - 29):
        w = [v for v in vals[i:i + 30] if v is not None]
        if len(w) >= 27:
            m = sum(w) / len(w)
            best = m if best is None or m < best else best
    return best


def main():
    s = pi.series()
    met = {}
    for lake, (w, q) in s.items():
        qa = [x for d, x in q.items() if A[0] <= int(d[:4]) <= A[1]]
        qmean = sum(qa) / len(qa)
        q30 = {y: (None if (v := min30(q, y)) is None else v / qmean) for y in range(A[0], 2027)}
        w30r = {y: min30(w, y) for y in range(A[0], 2027)}
        wa = [v for y, v in w30r.items() if A[0] <= y <= A[1] and v is not None]
        wbase = sum(wa) / len(wa)
        w30 = {y: (None if v is None else v - wbase) for y, v in w30r.items()}
        q2 = {y: (q30[y] + q30[y - 1]) / 2 for y in range(A[0] + 1, 2027) if q30[y] is not None and q30[y - 1] is not None}
        met[lake] = {'Q30min': q30, 'W30min': w30, 'Q30min_2v': q2}

    out = ROOT / 'tulokset'
    out.mkdir(exist_ok=True)
    with (out / 'mittarit.csv').open('w', newline='') as f:
        wr = csv.writer(f)
        wr.writerow(['vuosi', 'Iisvesi_Q30min', 'Iisvesi_W30min', 'Iisvesi_Q30min_2v', 'Paijanne_Q30min', 'Paijanne_W30min', 'Paijanne_Q30min_2v'])
        for y in range(A[0], 2027):
            row = [y]
            for lake in ('Iisvesi', 'Päijänne'):
                for k in ('Q30min', 'W30min', 'Q30min_2v'):
                    v = met[lake][k].get(y)
                    row.append('' if v is None else round(v, 4))
            wr.writerow(row)

    lines = []
    # 1. ilmastosignaali (päätös: Iisvesi Q30min), kuvailevat muut
    trend = []
    for lake in ('Iisvesi', 'Päijänne'):
        for k in ('Q30min', 'W30min'):
            for p in ((1929, 2025), (1964, 2025)):
                pts = [(y, v) for y, v in met[lake][k].items() if p[0] <= y <= p[1] and v is not None]
                r = mk.analyse([t for t, _ in pts], [v for _, v in pts])
                trend.append({'jarvi': lake, 'mittari': k, 'jakso': f'{p[0]}–{p[1]}', 'n': r['n'], 'sen_per_10v': r['sen_pv_per_10v'],
                              'ci95_ala': r['sen_ci95_ala'], 'ci95_yla': r['sen_ci95_yla'], 'z_hr': r['z_hr'], 'p_hr': r['p_hr'],
                              'paatos': 'kyllä' if (lake, k, p) == ('Iisvesi', 'Q30min', (1929, 2025)) else 'kuvaileva'})
    # 2. kuivat kesät
    dry = []
    for frac, label in ((0.2, 'alin viidennes'), (1 / 3, 'alin kolmannes (herkkyys)')):
        sel = {}
        for per, (a0, a1) in (('A', A), ('B+C', BC)):
            ys = [y for y in range(a0, a1 + 1) if met['Iisvesi']['Q30min'].get(y) is not None and met['Päijänne']['Q30min'].get(y) is not None]
            ys.sort(key=lambda y: met['Iisvesi']['Q30min'][y])
            sel[per] = ys[:max(1, round(len(ys) * frac))]
        xa = [met['Päijänne']['Q30min'][y] for y in sel['A']]
        xb = [met['Päijänne']['Q30min'][y] for y in sel['B+C']]
        z, p = pi.mann_whitney(xb, xa)
        dry.append({'maaritelma': label, 'vuodet_A': ' '.join(map(str, sorted(sel['A']))), 'vuodet_BC': ' '.join(map(str, sorted(sel['B+C']))),
                    'Paijanne_Q30min_med_A': round(pi.median(xa), 3), 'Paijanne_Q30min_med_BC': round(pi.median(xb), 3),
                    'Iisvesi_Q30min_med_A': round(pi.median([met['Iisvesi']['Q30min'][y] for y in sel['A']]), 3),
                    'Iisvesi_Q30min_med_BC': round(pi.median([met['Iisvesi']['Q30min'][y] for y in sel['B+C']]), 3),
                    'z': round(z, 2), 'p': round(p, 4)})
    # erotussarja
    diff = {k: {y: met['Päijänne'][k][y] - met['Iisvesi'][k][y] for y in range(A[0], 2026)
                if met['Päijänne'][k].get(y) is not None and met['Iisvesi'][k].get(y) is not None} for k in ('Q30min', 'W30min')}
    mw = []
    for comp, (p0, p1) in (('B vs A', (A, B)), ('C vs B', (B, C))):
        zs = []
        for k in ('Q30min', 'W30min'):
            x0 = [v for y, v in diff[k].items() if p0[0] <= y <= p0[1]]
            x1 = [v for y, v in diff[k].items() if p1[0] <= y <= p1[1]]
            zs.append((k, *pi.mann_whitney(x1, x0), pi.median(x0), pi.median(x1)))
        adj = pi.holm([z[2] for z in zs])
        for (k, z, p, m0, m1), pa in zip(zs, adj):
            mw.append({'mittari': k, 'vertailu': comp, 'mediaani0': round(m0, 3), 'mediaani1': round(m1, 3), 'z': round(z, 2), 'p': round(p, 4), 'p_holm': round(pa, 4)})
    pet = []
    for k in ('Q30min', 'W30min'):
        ys = sorted(diff[k])
        i, kk, p = pettitt([diff[k][y] for y in ys])
        pet.append({'mittari': k, 'n': len(ys), 'uusi_taso_alkaen': ys[i + 1], 'p': round(p, 4)})
    # 3. monivuotinen
    q2 = met['Iisvesi']['Q30min_2v']
    ys = sorted(q2, key=q2.get)[:max(1, round(len(q2) * 0.1))]
    multi = [{'vuosi': y, 'Iisvesi_Q30min_2v': round(q2[y], 3),
              'Iisvesi_Q30min': round(met['Iisvesi']['Q30min'][y], 3),
              'Paijanne_Q30min': '' if met['Päijänne']['Q30min'].get(y) is None else round(met['Päijänne']['Q30min'][y], 3),
              'Paijanne_Q30min_2v': '' if met['Päijänne']['Q30min_2v'].get(y) is None else round(met['Päijänne']['Q30min_2v'][y], 3),
              'Paijanne_W30min_cm': '' if met['Päijänne']['W30min'].get(y) is None else round(met['Päijänne']['W30min'][y], 1),
              'Iisvesi_W30min_cm': '' if met['Iisvesi']['W30min'].get(y) is None else round(met['Iisvesi']['W30min'][y], 1)}
             for y in sorted(ys)]
    for name, rows in (('trendit', trend), ('kuivat_kesat', dry), ('erotus_mann_whitney', mw), ('erotus_pettitt', pet), ('monivuotinen', multi)):
        with (out / f'{name}.csv').open('w', newline='') as f:
            wr = csv.DictWriter(f, fieldnames=list(rows[0]))
            wr.writeheader()
            wr.writerows(rows)
        for r in rows:
            print(name, r)


if __name__ == '__main__':
    main()
