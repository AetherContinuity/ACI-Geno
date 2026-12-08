"""K-PÄÄTÖS poikkeama 9: Light-mitoitus (elektrolyysi, varmuuspohja, PtX-kynnys) ja halpojen tuntien kato.

Käyttää poikkeaman 8 varastosimulointia (v08.simulate_storage) muuttamatta sitä.
Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/v09.py --out k_paatos/tulokset
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import run_k_paatos as k
import v04
import v06
import v08

LAB = v06.LAB
ELY_MW = (10, 20, 30)
FLOORS = (0.25, 0.50, 0.75)
QS = (0.25, 0.40, 0.60)
EROSION = ("ei", "P25-lattia")


def size_for(mw):
    return {"satama_electrolysis_mw": mw, "satama_methanation_kg_ch4_h": 50 * mw, "engine_count": 1, "satama_storage_mwh": 5000}


def eroded(prices, pts, mode):
    if mode == "ei":
        return prices
    vals = sorted(prices[t] for t, _, _ in pts)
    floor = vals[int(0.25 * len(vals))]
    return {t: max(p, floor) for t, p in prices.items()}


def p7_cost(reg, pts, prices, year, corner, size, cf, bio, q, floor):
    w = v06.Wrap(reg, size, cf, bio, year, None)
    u = k.units(w, "P7", v06.STATE)
    wood = v04.wood_price(w, year, "perus")
    sim = v08.simulate_storage(w, u, pts, prices, year, corner, wood, q, floor)
    capA, _, engA, _, missing = v04.fixed_costs(w, "P7", u, sim, pts, prices, year, corner, frozenset())
    return dict(A=(sim["A"] + capA + engA) / sum(h for _, h, _ in pts), sim=sim, missing=missing)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--hours", type=int, default=None, help="testiajo")
    a = ap.parse_args(argv)
    reg = k.Registry()
    cal, _ = k.read_weather(LAB.parent / "tieto/syotteet/kuopio-savilahti-fmi-2024.csv")
    base = k.peak_matched_base(reg, cal)
    pts, _ = k.demand_series(reg, cal, cal, base)
    if a.hours:
        pts = pts[: a.hours]
    demand = sum(h for _, h, _ in pts)
    rows = []
    for year in (2024, 2025):
        raw = v06.shifted_prices(pts, year)
        for ero in EROSION:
            prices = eroded(raw, pts, ero)
            for bio in (False, True):
                for corner in ("low", "high"):
                    ref = {s: v06.cost(reg, s, pts, prices, year, corner, v06.LIGHT1, 1.0, bio, None) for s in v06.REFS}
                    best = min(v06.REFS, key=lambda s: ref[s]["A"])
                    for mw in ELY_MW:
                        size = size_for(mw)
                        cm = v06.chain_meur(reg, size, corner)
                        for fl in FLOORS:
                            for q in QS:
                                p7 = p7_cost(reg, pts, prices, year, corner, size, 1.0, bio, q, fl)
                                p70 = p7_cost(reg, pts, prices, year, corner, size, 0.0, bio, q, fl)
                                slope = p7["A"] - p70["A"]
                                sim = p7["sim"]
                                rows.append(dict(
                                    year=year, erosion=ero, bio_ets=int(bio), corner=corner, ely_mw=mw, floor=fl, q=q,
                                    chain_meur=round(cm, 1), p6c_eur_mwh=round(ref["P6c"]["A"], 2),
                                    best_reference=best, best_reference_eur_mwh=round(ref[best]["A"], 2),
                                    p7_eur_mwh=round(p7["A"], 2), p7_chain0_eur_mwh=round(p70["A"], 2),
                                    s_star=round((ref[best]["A"] - p70["A"]) / slope, 3) if slope > 0 else None,
                                    option_price_vs_p6c_meur_y={f"g{int(g*100)}": round((p70["A"] + (1 - g) * slope - ref["P6c"]["A"]) * demand / 1e6, 2) for g in v06.GRANTS},
                                    ptx_hours=sim["ptx_hours"], avg_cost_eur_mwh_ch4=round(sim["avg_cost_eur_mwh_ch4"], 1),
                                    engine_fuel_mwh=round(sim["engine_fuel_mwh"]), power_only_mwh_el=round(sim["engine_power_only_mwh_el"]),
                                    end_mwh=round(sim["end_mwh"]), min_level_mwh=round(sim["min_level_mwh"]),
                                    reserve_draw_mwh=round(sim.get("reserve_draw_mwh", 0.0)), oil_heat_mwh=round(sim["oil_heat_mwh"]),
                                    deficit_mwh=round(sim["deficit_mwh"]), ptx_heat_mwh=round(sim["ptx_heat_delivered_mwh"])))
    out = dict(experiment="K-PÄÄTÖS poikkeama 9", test_run=bool(a.hours),
               preregistration=["K-PAATOS-ennakkokirjaus-v0.1.md", "K-PAATOS-poikkeama-8.md", "K-PAATOS-poikkeama-9.md"],
               state=v06.STATE, grid=dict(ely_mw=ELY_MW, floors=FLOORS, q=QS, erosion=EROSION, engines=1, storage_mwh=5000),
               demand_mwh=round(demand), method="A", unit="EUR/MWh verkkoon toimitettua lämpöä", rows=rows,
               parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    name = "k-paatos-p9-testi.json" if a.hours else "k-paatos-p9.json"
    (Path(a.out) / name).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out["parameter_snapshot"]["sha256"])


if __name__ == "__main__":
    main()
