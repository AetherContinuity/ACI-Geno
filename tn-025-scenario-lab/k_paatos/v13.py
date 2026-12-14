"""K-PÄÄTÖS poikkeama 12: Mustakorven hukkalämmön arvaushinta ja ajojärjestysherkkyys (SMR vs Mustakorpi).

Arvaus, ei lukittu tulos. Ajetaan vasta, kun K-PAATOS-poikkeama-12.md on yhdistetty mainiin.

Kulmat: halpa = VolagHy 5 ja Mustakorpi 15 €/MWh, kallis = 25 ja 35 €/MWh (rekisterin low/high).
P1a:n pääoma poikkeaman 5 arvauksella (kuten arvausskenaariossa).
Järjestykset: "perus" = SMR, VolagHy, Mustakorpi (v0.4); "m_ensin" = Mustakorpi ennen SMR:ää ja VolagHyta.

Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/v13.py --out k_paatos/tulokset
"""
import argparse
import json
from pathlib import Path

import m1 as m13
import run_k_paatos as k
import v04

LAB = Path(__file__).resolve().parents[1]
EXT_LABEL = "ostolämmön hinta (VolagHy/Mustakorpi)"
_units_orig = k.units


def units_m_first(reg, strategy, state, *a, **kw):
    u = _units_orig(reg, strategy, state, *a, **kw)
    if "Mustakorpi" not in u:
        return u
    out = {"Mustakorpi": u["Mustakorpi"]}
    out.update({n: x for n, x in u.items() if n != "Mustakorpi"})
    return out


def offered(reg, u, pts):
    season = {int(m) for m in reg.get("mustakorpi_heat_months").split(",")}
    o = {}
    if "VolagHy" in u:
        o["VolagHy"] = u["VolagHy"]["th"] * len(pts)
    if "Mustakorpi" in u:
        o["Mustakorpi"] = u["Mustakorpi"]["th"] * sum(1 for t, _, _ in pts if t.month in season)
    return o


def extras(reg, strategy, u, sim, pts, v, demand):
    """Ostolämmön ja P1a:n arvauserät €/MWh; absorboitu = tarjottu − hylätty lähteittäin."""
    rej = sim["unabsorbed_by_source"]
    absorbed = {n: q - rej.get(n, 0.0) for n, q in offered(reg, u, pts).items()}
    e = 0.0
    if "VolagHy" in absorbed:
        e += absorbed["VolagHy"] * reg.get("volaghy_heat_price_guess_eur_mwh", v)
    if "Mustakorpi" in absorbed:
        e += absorbed["Mustakorpi"] * reg.get("mustakorpi_heat_price_guess_eur_mwh", v)
    if k.base_of(strategy) == "P1a":
        e += reg.get("hp2_life_extension_capex_eur", v) * m13.annuity(reg, reg.get("hp2_life_extension_years"))
    return e / demand, absorbed


def run(reg, pts, price_files):
    demand = sum(h for _, h, _ in pts)
    out = {}
    for order, ufun in (("perus", _units_orig), ("m_ensin", units_m_first)):
        k.units = ufun
        try:
            cache = {}
            for year, path in price_files.items():
                prices = m13.read_prices(path)
                shifted = {}
                for t, _, _ in pts:
                    try:
                        tt = t.replace(year=year)
                    except ValueError:
                        tt = t.replace(year=year, day=28)
                    shifted[t] = prices.get(tt, prices.get(tt.replace(hour=0)))
                for st in v04.states():
                    if order == "m_ensin" and not (st["mustakorpi"] and st["recovery"] != 0.0):
                        continue
                    sk = f"M{int(st['mustakorpi'])}-V{int(st['volaghy'])}-R{st['smr']}-h{st['recovery']}"
                    for p in k.STRATEGIES_V04:
                        res = {c: v04.evaluate(reg, p, st, pts, shifted, year, c, "perus", cache) for c in ("low", "high")}
                        if res["low"] is None:
                            continue
                        u = k.units(reg, p, st)
                        e_lo, ab = extras(reg, p, u, res["low"]["sim"], pts, "low", demand)
                        e_hi, _ = extras(reg, p, u, res["high"]["sim"], pts, "high", demand)
                        rej = res["low"]["sim"]["unabsorbed_by_source"]
                        missing = [m for m in res["low"]["missing"] if m != EXT_LABEL and
                                   not (m == "HP2:n modernisointi" and k.base_of(p) == "P1a")]
                        out.setdefault(order, {}).setdefault(str(year), {}).setdefault(sk, {})[p] = dict(
                            A_eur_mwh=[round(res["low"]["A"] + e_lo, 2), round(res["high"]["A"] + e_hi, 2)],
                            missing=missing,
                            absorbed_gwh={n: round(q / 1000, 1) for n, q in ab.items()},
                            rejected_gwh={n: round(q / 1000, 1) for n, q in rej.items() if n in ("SMR", "Mustakorpi", "VolagHy")})
        finally:
            k.units = _units_orig
    return out


def cheapest(states):
    """Halvin täydellinen strategia kulmittain kussakin tilassa."""
    out = {}
    for sk, strat in states.items():
        full = {p: x for p, x in strat.items() if not x["missing"]}
        if not full:
            continue
        out[sk] = {c: min(full, key=lambda p: full[p]["A_eur_mwh"][i]) for i, c in enumerate(("low", "high"))}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    reg = k.Registry()
    cal, _ = k.read_weather(LAB.parent / "tieto/syotteet/kuopio-savilahti-fmi-2024.csv")
    pts, _ = k.demand_series(reg, cal, cal, k.peak_matched_base(reg, cal))
    files = {y: LAB / f"tieto/syotteet/spot-fi-{y}.csv" for y in (2024, 2025)}
    res = run(reg, pts, files)
    best = {o: {y: cheapest(s) for y, s in yy.items()} for o, yy in res.items()}
    out = dict(experiment="K-PÄÄTÖS poikkeama 12", classification="arvaus, ei lukittu tulos",
               preregistration=["K-PAATOS-poikkeama-12.md", "K-PAATOS-poikkeama-5.md"],
               unit="EUR/MWh verkkoon toimitettua lämpöä, mittari 1 menetelmä A, [halpa, kallis]",
               m1=res, cheapest=best, parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / "k-paatos-p12.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out["parameter_snapshot"]["sha256"])


if __name__ == "__main__":
    main()
