"""K-PÄÄTÖS poikkeama 7: P7:n moottorit oman e-metaanin rajakustannuksella.

Muuten kuten v06.py (poikkeama 6). Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/v07.py --out k_paatos/tulokset
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import m1 as m13
import run_k_paatos as k
import v04
import v06

LAB = v06.LAB


class OwnFuel(v06.Wrap):
    """P7: moottorien kaasu = oma e-metaani hinnalla mc, ei toimituslisää eikä päästöoikeutta."""

    def __init__(self, *a, mc: float, **kw):
        super().__init__(*a, **kw)
        self.mc = mc

    def get(self, pid, variant="base"):
        if pid.startswith("natural_gas_eur_mwh_"):
            return self.mc
        if pid == "lng_delivery_premium_eur_mwh":
            return 0.0
        if pid == "natural_gas_co2_t_per_mwh":
            return 0.0
        return super().get(pid, variant)


def mc_of(reg, hours, prices):
    if not hours:
        return None
    tax2 = reg.get("electricity_tax_class2_eur_mwh")
    return sum(prices[t] + m13.grid_fee(reg, t) + tax2 for t in hours) / len(hours) / reg.get("ptx_chain_eff_ch4_per_el")


def p7_own(reg, pts, prices, year, corner, size, cf, bio, gas):
    """Iteroitu P7. Palauttaa (tulos, mc, kierrokset, viimeinen muutos, konvergoi)."""
    w0 = v06.Wrap(reg, size, cf, bio, year, gas)
    r = v04.evaluate(w0, "P7", v06.STATE, pts, prices, year, corner, "perus", {})
    hours = v04.ptx_schedule(w0, [(t, prices[t]) for t, _, _ in pts], r["sim"]["engine_fuel_mwh"])
    mc = mc_of(reg, hours, prices) or 0.0
    delta, it = None, 0
    for it in range(1, 21):
        w = OwnFuel(reg, size, cf, bio, year, gas, mc=mc)
        r = v04.evaluate(w, "P7", v06.STATE, pts, prices, year, corner, "perus", {})
        hours = v04.ptx_schedule(w, [(t, prices[t]) for t, _, _ in pts], r["sim"]["engine_fuel_mwh"])
        target = mc_of(reg, hours, prices)
        if target is None:
            return r, mc, it, 0.0, True
        new = (mc + target) / 2
        delta = abs(new - mc)
        mc = new
        if delta < 0.1:
            w = OwnFuel(reg, size, cf, bio, year, gas, mc=mc)
            r = v04.evaluate(w, "P7", v06.STATE, pts, prices, year, corner, "perus", {})
            return r, mc, it, delta, True
    return r, mc, it, delta, False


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
    sizes = {"satama": {}, "light1": v06.LIGHT1}
    rows, out_be = [], []
    for year in (2024, 2025):
        prices = v06.shifted_prices(pts, year)
        for sname, size in sizes.items():
            storage = size.get("satama_storage_mwh", reg.get("satama_storage_mwh"))
            for bio in (False, True):
                for gname, gas in v06.GAS_STRESS.items():
                    for corner in ("low", "high"):
                        res = {s: v06.cost(reg, s, pts, prices, year, corner, size, 1.0, bio, gas) for s in v06.REFS}
                        p7, mc, it, dlt, conv = p7_own(reg, pts, prices, year, corner, size, 1.0, bio, gas)
                        p7_0, *_ = p7_own(reg, pts, prices, year, corner, size, 0.0, bio, gas)
                        slope = p7["A"] - p7_0["A"]
                        for s in v06.REFS:
                            rows.append(dict(size=sname, year=year, bio_ets=int(bio), gas=gname, corner=corner, strategy=s,
                                             grant=0.0, A_eur_mwh=round(res[s]["A"], 2)))
                        for g in v06.GRANTS:
                            rows.append(dict(size=sname, year=year, bio_ets=int(bio), gas=gname, corner=corner, strategy="P7",
                                             grant=g, A_eur_mwh=round(p7_0["A"] + (1 - g) * slope, 2)))
                        best = min(v06.REFS, key=lambda s: res[s]["A"])
                        s_star = (res[best]["A"] - p7_0["A"]) / slope if slope > 0 else None
                        cm = v06.chain_meur(reg, size, corner)
                        out_be.append(dict(
                            size=sname, year=year, bio_ets=int(bio), gas=gname, corner=corner, best_reference=best,
                            best_reference_eur_mwh=round(res[best]["A"], 2), p6c_eur_mwh=round(res["P6c"]["A"], 2),
                            p7_eur_mwh=round(p7["A"], 2), p7_chain0_eur_mwh=round(p7_0["A"], 2), chain_meur=round(cm, 1),
                            s_star=None if s_star is None else round(s_star, 3),
                            grant_needed=None if s_star is None else round(1 - s_star, 3),
                            option_price_vs_p6c_meur_y={f"g{int(g*100)}": round((p7_0["A"] + (1 - g) * slope - res["P6c"]["A"]) * demand / 1e6, 2) for g in v06.GRANTS},
                            mc_own_eur_mwh_ch4=round(mc, 2), iterations=it, last_delta=None if dlt is None else round(dlt, 3), converged=conv,
                            ptx_hours=p7["ptx_hours"], engine_fuel_mwh=round(p7["sim"]["engine_fuel_mwh"]),
                            engine_fuel_per_storage=round(p7["sim"]["engine_fuel_mwh"] / storage, 2),
                            p6c_engine_fuel_mwh=round(res["P6c"]["sim"]["engine_fuel_mwh"])))
    out = dict(experiment="K-PÄÄTÖS poikkeama 7", test_run=bool(a.hours),
               preregistration=["K-PAATOS-ennakkokirjaus-v0.1.md", "K-PAATOS-poikkeama-6.md", "K-PAATOS-poikkeama-7.md"],
               state=v06.STATE, sizes=sizes, gas_stress_eur_mwh=v06.GAS_STRESS, demand_mwh=round(demand),
               method="A", unit="EUR/MWh verkkoon toimitettua lämpöä", rows=rows, breakeven=out_be,
               parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    name = "k-paatos-p7-testi.json" if a.hours else "k-paatos-p7.json"
    (Path(a.out) / name).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out["parameter_snapshot"]["sha256"])


if __name__ == "__main__":
    main()
