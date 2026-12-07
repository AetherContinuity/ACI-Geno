"""K-PÄÄTÖS arvausskenaario (poikkeama 5). Ei korvaa lukittuja tuloksia (v0.4 mittari 1, v0.5 mittari 2).

Arvaukset (rekisteri, luokka H):
  volaghy_heat_price_guess_eur_mwh     VolagHystä verkkoon menevä lämpö, kulmat low/high, perusarvo erikseen
  hp2_life_extension_capex_eur / _years P1a:n pääoma 10 v annuiteetilla, kulmat low/high
  smr_om_two_supplier_high_eur_mwh      SMR:n käyttökulun yläraja kahden toimittajan kilpailussa (herkkyys)
  heat_demand_erosion_share             maalämpö: energia ja huippu laskevat samassa suhteessa (0 / 10 / 20 %)
  heat_demand_climate_energy_share      ilmasto: energia laskee, huippu säilyy (10 %)
Mustakorven lämmön hinta ja HP2:n kiinteät käyttökulut pysyvät avoimina.

Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/arvaus.py --out k_paatos/tulokset
"""
import argparse
import json
from pathlib import Path

import m1 as m13
import run_k_paatos as k
import v04

LAB = Path(__file__).resolve().parents[1]
COMBUSTION = ("chp", "hob", "reserve", "engine")
NON_COMBUSTION = ("P2-150", "P3-150")
COMBUSTION_BASELINE = ("P0", "P1a", "P1c")


def demand_variants(reg, pts):
    """Kysyntävariantit: (nimi, pisteet). Ilmasto: h' = h − k(H − h), huippu H säilyy."""
    out = [("perus", pts)]
    for lvl in ("base", "high"):
        sh = reg.get("heat_demand_erosion_share", lvl)
        out.append(("maalampo_%d" % round(sh * 100), [(t, h * (1 - sh), e) for t, h, e in pts]))
    share = reg.get("heat_demand_climate_energy_share")
    H = max(h for _, h, _ in pts)
    kk = share * sum(h for _, h, _ in pts) / sum(H - h for _, h, _ in pts)
    climate = [(t, max(0.0, h - kk * (H - h)), e) for t, h, e in pts]
    out.append(("ilmasto_%d" % round(share * 100), climate))
    return out


def guess_extras(reg, strategy, state, sim, v, demand):
    """Arvausskenaarion lisäerät EUR/MWh ja niiden poistamat puutteet."""
    extra, cleared = 0.0, []
    b = k.base_of(strategy)
    if state["volaghy"]:
        absorbed = sum(sim["ext_absorbed_by_month"].values())
        if state["mustakorpi"] and state["recovery"] != 0.0:
            absorbed = None  # VolagHyn ja Mustakorven osuutta ei eroteta; Mustakorpi on avoin
        if absorbed is not None:
            extra += absorbed * reg.get("volaghy_heat_price_guess_eur_mwh", v) / demand
            cleared.append("ostolämmön hinta (VolagHy/Mustakorpi)")
    elif not (state["mustakorpi"] and state["recovery"] != 0.0):
        cleared.append("ostolämmön hinta (VolagHy/Mustakorpi)")
    if b == "P1a":
        ann = m13.annuity(reg, reg.get("hp2_life_extension_years"))
        extra += reg.get("hp2_life_extension_capex_eur", v) * ann / demand
        cleared.append("HP2:n modernisointi")
    return extra, cleared


def smr_om_delta(reg, strategy, u, sim, demand):
    """Kalliin kulman SMR-kustannuksen muutos, kun käyttökulun yläraja on 35 eikä 50 €/MWh."""
    mods = sum(1 for x in u.values() if x["kind"] == "smr")
    if not mods:
        return 0.0
    b = k.base_of(strategy)
    avail = mods * reg.get("ldr50_unit_mwh_per_y")
    take_or_pay = b == "P2" or (b in ("P3", "P5a", "P7s") and not strategy.endswith("-50"))
    basis = avail if take_or_pay else sim["smr_absorbed_mwh"]
    return (reg.get("smr_om_two_supplier_high_eur_mwh") - reg.get("smr_om_eur_mwh", "high")) * basis / demand


def run(reg, pts_base, price_files):
    out = {}
    for vname, pts in demand_variants(reg, pts_base):
        cache = {}
        demand = sum(h for _, h, _ in pts)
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
                sk = f"M{int(st['mustakorpi'])}-V{int(st['volaghy'])}-R{st['smr']}-h{st['recovery']}"
                for p in k.STRATEGIES_V04:
                    res = {c: v04.evaluate(reg, p, st, pts, shifted, year, c, "perus", cache) for c in ("low", "high")}
                    if res["low"] is None:
                        continue
                    u = k.units(reg, p, st)
                    entry = {}
                    for meth in ("A", "B"):
                        lo, hi = res["low"][meth], res["high"][meth]
                        ex_lo, cleared = guess_extras(reg, p, st, res["low"]["sim"], "low", demand)
                        ex_hi, _ = guess_extras(reg, p, st, res["high"]["sim"], "high", demand)
                        entry[meth + "_eur_mwh"] = [round(lo + ex_lo, 2), round(hi + ex_hi, 2)]
                        entry[meth + "_smr_om35_high"] = round(hi + ex_hi + smr_om_delta(reg, p, u, res["high"]["sim"], demand), 2)
                    entry["missing"] = [m for m in res["low"]["missing"] if m not in cleared]
                    sim = res["low"]["sim"]
                    entry["combustion_share"] = round(sum(sim["heat_by_kind"].get(kd, 0.0) for kd in COMBUSTION) / demand, 3)
                    if st["volaghy"]:
                        absorbed = sum(sim["ext_absorbed_by_month"].values())
                        entry["volaghy_base_price_add_eur_mwh"] = round(absorbed * reg.get("volaghy_heat_price_guess_eur_mwh") / demand, 2)
                    out.setdefault(vname, {}).setdefault(str(year), {}).setdefault(sk, {})[p] = entry
    return out


def exit_price(states):
    """Polttamisesta luopumisen hinta: min(P2-150, P3-150) − min(P0, P1a, P1c), kulmittain ja menetelmittäin."""
    out = {}
    for sk, strat in states.items():
        if not all(p in strat for p in NON_COMBUSTION + COMBUSTION_BASELINE):
            continue
        row = {}
        for meth in ("A", "B"):
            row[meth] = [round(min(strat[p][meth + "_eur_mwh"][i] for p in NON_COMBUSTION) -
                               min(strat[p][meth + "_eur_mwh"][i] for p in COMBUSTION_BASELINE), 2) for i in (0, 1)]
        row["complete"] = not any(strat[p]["missing"] for p in NON_COMBUSTION + COMBUSTION_BASELINE)
        row["combustion_share"] = {p: strat[p]["combustion_share"] for p in NON_COMBUSTION + COMBUSTION_BASELINE}
        out[sk] = row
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
    verdicts = {v: v04.verdict_sets(years) for v, years in res.items()}
    exits = {v: {y: exit_price(sts) for y, sts in years.items()} for v, years in res.items()}
    out = dict(experiment="K-PÄÄTÖS arvausskenaario", classification="arvaus, ei lukittu tulos",
               preregistration=["K-PAATOS-poikkeama-5.md"], unit="EUR/MWh verkkoon toimitettua lämpöä, [low, high]",
               m1=res, verdicts=verdicts, exit_price=exits, parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / "k-paatos-arvaus.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({v: {s: x["A"]["h2_verdict"] for s, x in vv.items()} for v, vv in verdicts.items()}, ensure_ascii=False))
    print(out["parameter_snapshot"]["sha256"])


if __name__ == "__main__":
    main()
