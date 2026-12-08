"""K-PÄÄTÖS poikkeama 11: ekosysteemin pudotustesti ja VolagHy-kilpailu.

Kuopion Energian (KE) kokoonpano: HP3, hakekattila, moottorit ja varasto (P6c:n pääoma).
Solmut: hankeyhtiö (SPV; lämpö ja kaasu, poikkeama 10) ja VolagHy (lämpö, poikkeama 5).
Neljä tilaa: täysi / SPV pois / VolagHy pois / molemmat pois. KE:n pääoma on sama kaikissa.

Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/v11.py --out k_paatos/tulokset
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import run_k_paatos as k
import v04
import v06
import v10

LAB = v06.LAB
SPV_MW = (20, 50)
SPV_Q = 0.6
HEAT_PRICE = (5.0, 15.0, 25.0)      # SPV:n lämpö
VOLAGHY_PRICE = (5.0, 15.0, 25.0)   # poikkeama 5
ENGINES = (1, 3)
NODES = {"taysi": (True, True), "spv_pois": (False, True), "volaghy_pois": (True, False), "molemmat_pois": (False, False)}


def ke_cost(reg, pts, prices, year, corner, size, bio, spv, volaghy, g, hours, h, vh):
    """KE:n vuosikustannus EUR/MWh. spv=False: ei PtX-yksikköä, moottorit LNG:llä (P6c)."""
    state = dict(v06.STATE, volaghy=volaghy)
    if spv:
        w = v10.SpvGas(reg, size, 1.0, bio, year, None, g=g)
        u = k.units(w, "P7", state)
        hrs = hours
    else:
        w = v06.Wrap(reg, size, 1.0, bio, year, None)
        u = k.units(w, "P6c", state)
        hrs = frozenset()
    wood = v04.wood_price(w, year, "perus")
    sim = v04.simulate(w, "P7" if spv else "P6c", u, pts, prices, year, corner, wood, hrs)
    capA, _, engA, _, _ = v04.fixed_costs(w, "P6c", u, sim, pts, prices, year, corner, frozenset())
    ext = sum(sim["ext_absorbed_by_month"].values())
    total = sim["A"] + capA + engA + h * sim["ptx_heat_delivered_mwh"] + vh * ext
    demand = sum(x for _, x, _ in pts)
    return dict(A=total / demand, spv_heat=sim["ptx_heat_delivered_mwh"],
                spv_rejected=sim["unabsorbed_by_source"].get("PtX", 0.0),
                volaghy_heat=ext, volaghy_rejected=sim["unabsorbed_by_source"].get("VolagHy", 0.0),
                oil=sim["oil_heat_mwh"], deficit=sim["deficit_mwh"], engine_fuel=sim["engine_fuel_mwh"])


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
        hours = v10.spv_hours(pts, prices, SPV_Q)
        for ne in ENGINES:
            for bio in (False, True):
                for corner in ("low", "high"):
                    g = v10.fossil_gas(reg, year, corner)
                    for mw in SPV_MW:
                        size = {"engine_count": ne, "satama_storage_mwh": 5000 if ne == 1 else 15000,
                                "satama_electrolysis_mw": mw, "satama_methanation_kg_ch4_h": 50 * mw}
                        for h in HEAT_PRICE:
                            for vh in VOLAGHY_PRICE:
                                res = {n: ke_cost(reg, pts, prices, year, corner, size, bio, s, v, g, hours, h, vh)
                                       for n, (s, v) in NODES.items()}
                                full = res["taysi"]["A"]
                                rows.append(dict(
                                    year=year, engines=ne, bio_ets=int(bio), corner=corner, spv_mw=mw, spv_heat_price=h,
                                    volaghy_heat_price=vh,
                                    ke_eur_mwh={n: round(r["A"], 2) for n, r in res.items()},
                                    dropout_regret_meur_y={n: round((r["A"] - full) * demand / 1e6, 2) for n, r in res.items() if n != "taysi"},
                                    spv_heat_mwh={n: round(r["spv_heat"]) for n, r in res.items()},
                                    spv_rejected_mwh={n: round(r["spv_rejected"]) for n, r in res.items()},
                                    spv_heat_revenue_meur_y={n: round(h * r["spv_heat"] / 1e6, 2) for n, r in res.items()},
                                    volaghy_heat_mwh={n: round(r["volaghy_heat"]) for n, r in res.items()},
                                    volaghy_rejected_mwh={n: round(r["volaghy_rejected"]) for n, r in res.items()},
                                    oil_heat_mwh={n: round(r["oil"]) for n, r in res.items()},
                                    deficit_mwh={n: round(r["deficit"]) for n, r in res.items()}))
    out = dict(experiment="K-PÄÄTÖS poikkeama 11", test_run=bool(a.hours),
               preregistration=["K-PAATOS-ennakkokirjaus-v0.1.md", "K-PAATOS-poikkeama-5.md", "K-PAATOS-poikkeama-10.md", "K-PAATOS-poikkeama-11.md"],
               nodes=NODES, grid=dict(spv_mw=SPV_MW, spv_q=SPV_Q, spv_heat_price=HEAT_PRICE, volaghy_heat_price=VOLAGHY_PRICE, engines=ENGINES),
               demand_mwh=round(demand), method="A", unit="EUR/MWh verkkoon toimitettua lämpöä", rows=rows,
               parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    name = "k-paatos-p11-testi.json" if a.hours else "k-paatos-p11.json"
    (Path(a.out) / name).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out["parameter_snapshot"]["sha256"])


if __name__ == "__main__":
    main()
