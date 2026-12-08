"""K-PÄÄTÖS poikkeama 10: Satama hankeyhtiönä (SPV), Kuopion Energian näkökulma.

P10 = P6c (HP3, hakekattila, moottorit, varasto, Kuopion Energian pääoma) + hankeyhtiön PtX-lämpö
pakkotuotantona SPV:n ajotunteina hinnalla h. Moottorien kaasu ostetaan SPV:ltä hinnalla g
(ei LNG-toimituslisää, ei päästöoikeutta, kaasuvero pysyy). SPV:n elektrolyysi, metanointi ja
talteenotto eivät ole Kuopion Energian pääomaa eivätkä kuluja.

Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/v10.py --out k_paatos/tulokset
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import run_k_paatos as k
import v04
import v06

LAB = v06.LAB
SPV_MW = (20, 50)
SPV_Q = (0.4, 0.6)
HEAT_PRICE = (5.0, 15.0, 25.0)
GAS_MULT = (1.0, 1.5)
ENGINES = (1, 3)


class SpvGas(v06.Wrap):
    def __init__(self, *a, g: float, **kw):
        super().__init__(*a, **kw)
        self.g = g

    def get(self, pid, variant="base"):
        if pid.startswith("natural_gas_eur_mwh_"):
            return self.g
        if pid in ("lng_delivery_premium_eur_mwh", "natural_gas_co2_t_per_mwh"):
            return 0.0
        return super().get(pid, variant)


def fossil_gas(reg, year, corner):
    return (reg.get(f"natural_gas_eur_mwh_{year}") + reg.get("lng_delivery_premium_eur_mwh", corner)
            + reg.get(f"eua_eur_t_{year}") * reg.get("natural_gas_co2_t_per_mwh"))


def spv_hours(pts, prices, q):
    vals = sorted(prices[t] for t, _, _ in pts)
    thr = vals[min(len(vals) - 1, int(q * len(vals)))]
    return frozenset(t for t, _, _ in pts if prices[t] <= thr)


def p10(reg, pts, prices, year, corner, size, bio, g, hours, h):
    w = SpvGas(reg, size, 1.0, bio, year, None, g=g)
    u = k.units(w, "P7", v06.STATE)  # P7:n yksiköt: hakekattila, moottorit, PtX (SPV:n)
    wood = v04.wood_price(w, year, "perus")
    sim = v04.simulate(w, "P7", u, pts, prices, year, corner, wood, hours)
    capA, _, engA, _, missing = v04.fixed_costs(w, "P6c", u, sim, pts, prices, year, corner, frozenset())
    demand = sum(x for _, x, _ in pts)
    total = sim["A"] + capA + engA + h * sim["ptx_heat_delivered_mwh"]
    return dict(A=total / demand, sim=sim, missing=missing)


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
    demand = sum(x for _, x, _ in pts)
    rows = []
    for year in (2024, 2025):
        prices = v06.shifted_prices(pts, year)
        for ne in ENGINES:
            ke_size = {"engine_count": ne, "satama_storage_mwh": 5000 if ne == 1 else 15000}
            for bio in (False, True):
                for corner in ("low", "high"):
                    ref = {s: v06.cost(reg, s, pts, prices, year, corner, ke_size, 1.0, bio, None) for s in v06.REFS}
                    best = min(v06.REFS, key=lambda s: ref[s]["A"])
                    fg = fossil_gas(reg, year, corner)
                    for mw in SPV_MW:
                        size = dict(ke_size, satama_electrolysis_mw=mw, satama_methanation_kg_ch4_h=50 * mw)
                        for q in SPV_Q:
                            hours = spv_hours(pts, prices, q)
                            for gm in GAS_MULT:
                                for h in HEAT_PRICE:
                                    r = p10(reg, pts, prices, year, corner, size, bio, gm * fg, hours, h)
                                    sim = r["sim"]
                                    rows.append(dict(
                                        year=year, engines=ne, bio_ets=int(bio), corner=corner, spv_mw=mw, spv_q=q,
                                        gas_mult=gm, gas_eur_mwh=round(gm * fg, 2), heat_price=h,
                                        p10_eur_mwh=round(r["A"], 2), p6c_eur_mwh=round(ref["P6c"]["A"], 2),
                                        best_reference=best, best_reference_eur_mwh=round(ref[best]["A"], 2),
                                        vs_p6c_meur_y=round((r["A"] - ref["P6c"]["A"]) * demand / 1e6, 2),
                                        vs_best_meur_y=round((r["A"] - ref[best]["A"]) * demand / 1e6, 2),
                                        spv_hours=len(hours), spv_heat_mwh=round(sim["ptx_heat_delivered_mwh"]),
                                        spv_heat_rejected_mwh=round(sim["unabsorbed_by_source"].get("PtX", 0.0)),
                                        engine_fuel_mwh=round(sim["engine_fuel_mwh"]), p6c_engine_fuel_mwh=round(ref["P6c"]["sim"]["engine_fuel_mwh"]),
                                        oil_heat_mwh=round(sim["oil_heat_mwh"]), deficit_mwh=round(sim["deficit_mwh"]), missing=r["missing"]))
    out = dict(experiment="K-PÄÄTÖS poikkeama 10", test_run=bool(a.hours),
               preregistration=["K-PAATOS-ennakkokirjaus-v0.1.md", "K-PAATOS-poikkeama-6.md", "K-PAATOS-poikkeama-10.md"],
               state=v06.STATE, grid=dict(spv_mw=SPV_MW, spv_q=SPV_Q, heat_price=HEAT_PRICE, gas_mult=GAS_MULT, engines=ENGINES),
               demand_mwh=round(demand), method="A", unit="EUR/MWh verkkoon toimitettua lämpöä", rows=rows,
               parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    name = "k-paatos-p10-testi.json" if a.hours else "k-paatos-p10.json"
    (Path(a.out) / name).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out["parameter_snapshot"]["sha256"])


if __name__ == "__main__":
    main()
