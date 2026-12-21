#!/usr/bin/env python3
"""Iisveden jääsarjan trendianalyysi: jäätyminen, jäänlähtö, jääkauden pituus.

Aineisto: SYKE Hydrologiarajapinta, entiteetti JaatJaanlahto, Paikka_Id 277
(Iisvesi, Suonenjoki, havaintopaikka 1403300), haettu aci-nve-proxyn /syke-reitin kautta.

Menetelmä: Senin kulmakerroin (95 %:n luottamusväli) ja Mann–Kendall-testi
Hamed & Rao (1998) -autokorrelaatiokorjauksella. Vertailuksi korjaamaton MK.
Vain Pythonin standardikirjasto.

Käyttö:
  python3 iisvesi_jaatrendit.py --fetch      # hae raakadata data/-kansioon
  python3 iisvesi_jaatrendit.py              # laske tulokset raakadatasta
"""
import argparse
import csv
import datetime as dt
import json
import math
import pathlib
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
RAW = ROOT / 'data' / 'syke_jaatjaanlahto_277.json'
SERIES_CSV = ROOT / 'data' / 'iisvesi_jaasarja.csv'
RESULT_CSV = ROOT / 'tulokset' / 'iisvesi_jaatrendit.csv'
SENS_CSV = ROOT / 'tulokset' / 'alkuvuosiherkkyys.csv'
PROXY = 'https://aci-nve-proxy.ruotsalainen-marko.workers.dev/syke'

# SYKE Lippu-koodit (entiteetti Lippu)
X7_PYSYVASTI_JAASSA = 30   # "Koko näköpiiri pysyvästi jäässä"
X5_JAASSA = 29             # "Koko näköpiiri jäässä" (ensijäätyminen), käytössä 1939->
B4_JAA_KADONNUT = 28       # "Jään katoaminen koko näköpiiristä"
B5_SELKAVESI = 27          # "Jään katoaminen ulkopuolisilta selkävesiltä", vain 1991-1999


def fetch(paikka=277, path=None):
    path = path or RAW
    q = urllib.parse.urlencode({'entity': 'JaatJaanlahto', '$filter': f'Paikka_Id eq {paikka}',
                                '$orderby': 'Arvo asc', '$top': '1000'})
    req = urllib.request.Request(f'{PROXY}?{q}', headers={'User-Agent': 'ACI-research/1.0 (aethercontinuity.org)'})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.load(r)
    data['_haettu'] = dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
    data['_lahde'] = f'{PROXY}?{q}'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print('tallennettu', path, len(data['value']), 'riviä')


# ── sarjan rakentaminen ──
def season_day(d):
    """Päiviä 1.9. alusta (jäätymisen vertailukelpoisuus vuodenvaihteen yli)."""
    start = dt.date(d.year if d.month >= 9 else d.year - 1, 9, 1)
    return (d - start).days


def spring_doy(d):
    """Jäänlähdön päivä vuoden alusta (1.1. = 1), karkauspäivä huomioimatta: 1.3. jälkeen -1."""
    doy = d.timetuple().tm_yday
    if (d.year % 4 == 0 and (d.year % 100 != 0 or d.year % 400 == 0)) and d.month > 2:
        doy -= 1
    return doy


def build_series(rows):
    by = {}
    for r in rows:
        d = dt.date.fromisoformat(r['Arvo'][:10])
        by.setdefault(r['Lippu_id'], []).append(d)
    # Talvi nimetään jäänlähtövuoden mukaan: talvi Y = jäätyminen syksyllä Y-1, lähtö keväällä Y.
    x7 = {(d.year + 1 if d.month >= 9 else d.year): d for d in by.get(X7_PYSYVASTI_JAASSA, [])}
    x5 = {}
    for d in by.get(X5_JAASSA, []):
        w = d.year + 1 if d.month >= 9 else d.year
        x5[w] = min(x5.get(w, d), d)  # ensimmäinen x5-havainto (2019: kolme x5-riviä)
    b4 = {d.year: d for d in by.get(B4_JAA_KADONNUT, [])}
    winters = sorted(set(x7) | set(b4))
    out = []
    for w in winters:
        f, b = x7.get(w), b4.get(w)
        out.append({
            'talvi': w,
            'jaatyminen_x7': f.isoformat() if f else '',
            'jaatyminen_x5': x5[w].isoformat() if w in x5 else '',
            'jaanlahto_b4': b.isoformat() if b else '',
            'jaatyminen_pv_1_9': season_day(f) if f else '',
            'jaatyminen_x5_pv_1_9': season_day(x5[w]) if w in x5 else '',
            'jaanlahto_doy': spring_doy(b) if b else '',
            'jaakausi_pv': (b - f).days if (f and b) else '',
        })
    return out


# ── tilastot ──
def norm_cdf(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def norm_ppf(p):
    lo, hi = -10.0, 10.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if norm_cdf(mid) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def mk_s(x):
    n = len(x)
    return sum((x[j] > x[i]) - (x[j] < x[i]) for i in range(n - 1) for j in range(i + 1, n))


def var_s(x):
    n = len(x)
    ties = {}
    for v in x:
        ties[v] = ties.get(v, 0) + 1
    t = sum(c * (c - 1) * (2 * c + 5) for c in ties.values() if c > 1)
    return (n * (n - 1) * (2 * n + 5) - t) / 18


def ranks(x):
    order = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and x[order[j + 1]] == x[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def acf(x, k):
    n = len(x)
    m = sum(x) / n
    den = sum((v - m) ** 2 for v in x)
    return sum((x[i] - m) * (x[i + k] - m) for i in range(n - k)) / den if den else 0.0


def sen(t, x):
    slopes = sorted((x[j] - x[i]) / (t[j] - t[i])
                    for i in range(len(x) - 1) for j in range(i + 1, len(x)) if t[j] != t[i])
    m = len(slopes)
    med = slopes[m // 2] if m % 2 else (slopes[m // 2 - 1] + slopes[m // 2]) / 2
    return med, slopes


def analyse(t, x):
    n = len(x)
    s = mk_s(x)
    v0 = var_s(x)
    slope, slopes = sen(t, x)
    intercept = sorted(xi - slope * ti for ti, xi in zip(t, x))[n // 2]
    resid = [xi - (slope * ti + intercept) for ti, xi in zip(t, x)]
    r = ranks(resid)
    bound = norm_ppf(0.975) / math.sqrt(n)
    corr = 0.0
    sig_lags = []
    for k in range(1, n - 2):
        rk = acf(r, k)
        if abs(rk) > bound:
            sig_lags.append(k)
            corr += (n - k) * (n - k - 1) * (n - k - 2) * rk
    factor = max(1 + 2 / (n * (n - 1) * (n - 2)) * corr, 1e-9)
    v1 = v0 * factor

    def z_of(v):
        return 0.0 if s == 0 else (s - (1 if s > 0 else -1)) / math.sqrt(v)
    z0, z1 = z_of(v0), z_of(v1)
    # Senin 95 %:n luottamusväli (Gilbert 1987) korjatulla varianssilla
    c = norm_ppf(0.975) * math.sqrt(v1)
    m = len(slopes)
    lo_i, hi_i = int(round((m - c) / 2)) - 1, int(round((m + c) / 2))
    lo = slopes[max(lo_i, 0)]
    hi = slopes[min(hi_i, m - 1)]
    return {
        'n': n, 'S': s,
        'sen_pv_per_10v': round(slope * 10, 2),
        'sen_ci95_ala': round(lo * 10, 2), 'sen_ci95_yla': round(hi * 10, 2),
        'z_mk': round(z0, 2), 'p_mk': round(2 * (1 - norm_cdf(abs(z0))), 4),
        'hr_korjauskerroin': round(factor, 3),
        'hr_merkitsevat_viiveet': ' '.join(map(str, sig_lags)) or '-',
        'z_hr': round(z1, 2), 'p_hr': round(2 * (1 - norm_cdf(abs(z1))), 4),
        'muutos_koko_jaksolla_pv': round(slope * (t[-1] - t[0]), 1),
    }


SUUREET = [
    ('jäätyminen (x7, pysyvä jääpeite)', 'jaatyminen_pv_1_9', 'jäätymisvuosi'),
    ('jäätyminen (x5, ensijäätyminen) – herkkyys', 'jaatyminen_x5_pv_1_9', 'jäätymisvuosi'),
    ('jäänlähtö (b4)', 'jaanlahto_doy', 'lähtövuosi'),
    ('jääkauden pituus (x7 → b4)', 'jaakausi_pv', 'lähtövuosi'),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fetch', action='store_true')
    a = ap.parse_args()
    if a.fetch:
        fetch()
    rows = json.loads(RAW.read_text())['value']
    series = build_series(rows)
    SERIES_CSV.parent.mkdir(parents=True, exist_ok=True)
    with SERIES_CSV.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(series[0]))
        w.writeheader()
        w.writerows(series)

    results = []
    for nimi, key, aikaperuste in SUUREET:
        # Aika-akseli: jäätymiselle syksyn vuosi, lähdölle ja kaudelle lähtövuosi.
        pts = [((s['talvi'] - 1) if aikaperuste == 'jäätymisvuosi' else s['talvi'], s[key])
               for s in series if s[key] != '']
        for jakso, (a0, a1) in [('koko jakso', (0, 9999)), ('1995–2025', (1995, 2025))]:
            sel = [(t, v) for t, v in pts if a0 <= t <= a1]
            if len(sel) < 10:
                continue
            res = analyse([t for t, _ in sel], [v for _, v in sel])
            results.append({'suure': nimi, 'jakso': jakso,
                            'vuodet': f'{sel[0][0]}–{sel[-1][0]}', 'aika-akseli': aikaperuste, **res})
    # Herkkyys: lyhyen jakson alkuvuosi 1985..2000, loppu 2025.
    sens = []
    for nimi, key, aikaperuste in SUUREET:
        pts = [((s['talvi'] - 1) if aikaperuste == 'jäätymisvuosi' else s['talvi'], s[key])
               for s in series if s[key] != '']
        for a0 in range(1985, 2001):
            sel = [(t, v) for t, v in pts if a0 <= t <= 2025]
            res = analyse([t for t, _ in sel], [v for _, v in sel])
            sens.append({'suure': nimi, 'alkuvuosi': a0, 'n': res['n'],
                         'sen_pv_per_10v': res['sen_pv_per_10v'], 'z_hr': res['z_hr'], 'p_hr': res['p_hr']})
    RESULT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with SENS_CSV.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(sens[0]))
        w.writeheader()
        w.writerows(sens)
    with RESULT_CSV.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(results[0]))
        w.writeheader()
        w.writerows(results)
    for r in results:
        print(f"{r['suure'][:34]:34} {r['jakso']:10} {r['vuodet']:9} n={r['n']:3} "
              f"Sen {r['sen_pv_per_10v']:+6.2f} pv/10v [{r['sen_ci95_ala']:+.2f}, {r['sen_ci95_yla']:+.2f}] "
              f"z_MK {r['z_mk']:+5.2f} z_HR {r['z_hr']:+5.2f} p_HR {r['p_hr']:.4f} k={r['hr_korjauskerroin']} "
              f"viiveet {r['hr_merkitsevat_viiveet']}")


if __name__ == '__main__':
    main()
