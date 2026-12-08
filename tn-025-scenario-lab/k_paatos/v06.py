"""K-PÄÄTÖS poikkeama 6: PtX-ketjun kääntöpiste, EU-avustus ja biogeenisen CO2:n päästöoikeus.

Herkkyysajo v0.4:n laskennan päälle (v04.evaluate). Rekisteriä ei muuteta: koot, avustus ja
biogeeninen päästöoikeus syötetään kääreen kautta, ja kääre kirjataan tulokseen.

Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/v06.py --out k_paatos/tulokset
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import m1 as m13
import run_k_paatos as k
import v04

LAB = Path(__file__).resolve().parents[1]
STRATS = ("P0", "P1c", "P6c", "P7")
REFS = ("P0", "P1c", "P6c")
GRANTS = (0.0, 0.2, 0.4, 0.6)
GAS_STRESS = {"vuosi": None, "2022": 96.78, "2022-huippukk": 153.23}  # StatFin ehi/12gw E, ks. poikkeama 6 § 3.4
STATE = dict(mustakorpi=False, volaghy=False, smr="ei", recovery=0.0)
LIGHT1 = {"satama_electrolysis_mw": 10, "satama_methanation_kg_ch4_h": 500, "engine_count": 1, "satama_storage_mwh": 5000}
CHAIN = ("electrolysis_capex_eur_per_kw", "methanation_capex_eur_per_kw_ch4", "co2_capture_capex_eur")


class Wrap:
    """Rekisterin kääre: korvatut perusarvot, ketjun kerroin ja hakkeen päästöoikeuslisä."""

    def __init__(self, reg, size: dict, chain_factor: float, bio_ets: bool, year: int = 2025, gas: float | None = None):
        self.reg, self.size, self.cf, self.bio, self.year, self.gas = reg, size, chain_factor, bio_ets, year, gas
        self.cc_scale = size.get("satama_methanation_kg_ch4_h", reg.get("satama_methanation_kg_ch4_h")) / reg.get("satama_methanation_kg_ch4_h")

    def get(self, pid, variant="base"):
        if pid in self.size and variant == "base":
            return self.size[pid]
        if self.gas is not None and pid.startswith("natural_gas_eur_mwh_"):
            return self.gas
        v = self.reg.get(pid, variant)
        if pid in CHAIN:
            v *= self.cf
            if pid == "co2_capture_capex_eur":
                v *= self.cc_scale
        if self.bio and pid.startswith("woodchip_"):  # ajovuoden EUA kaikille hakkeen tasoille
            v += self.reg.get(f"eua_eur_t_{self.year}") * self.reg.get("wood_co2_t_per_mwh_fuel")
        return v

    def __getattr__(self, name):
        return getattr(self.reg, name)


def shifted_prices(pts, year):
    prices = m13.read_prices(LAB / f"tieto/syotteet/spot-fi-{year}.csv")
    out = {}
    for t, _, _ in pts:
        try:
            tt = t.replace(year=year)
        except ValueError:
            tt = t.replace(year=year, day=28)
        out[t] = prices.get(tt, prices.get(tt.replace(hour=0)))
    return out


def cost(reg, strat, pts, prices, year, corner, size, cf, bio, gas=None):
    w = Wrap(reg, size, cf, bio, year, gas)
    r = v04.evaluate(w, strat, STATE, pts, prices, year, corner, "perus", {})
    assert not r["missing"] or set(r["missing"]) <= {"nesteytys / vastaanotto ja höyrystys"}, r["missing"]
    return r


def chain_meur(reg, size, corner):
    w = Wrap(reg, size, 1.0, False)
    ely = w.get("electrolysis_capex_eur_per_kw", corner) * w.get("satama_electrolysis_mw") * 1000
    meth = w.get("methanation_capex_eur_per_kw_ch4", corner) * w.get("satama_methanation_kg_ch4_h") * 13.89
    return (ely + meth + w.get("co2_capture_capex_eur", corner)) / 1e6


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
    sizes = {"satama": {}, "light1": LIGHT1}
    demand = sum(h for _, h, _ in pts)
    rows, breakeven = [], []
    for year in (2024, 2025):
        prices = shifted_prices(pts, year)
        for sname, size in sizes.items():
            for bio in (False, True):
              for gname, gas in GAS_STRESS.items():
                for corner in ("low", "high"):
                    res = {s: cost(reg, s, pts, prices, year, corner, size, 1.0, bio, gas) for s in STRATS}
                    p7_0 = cost(reg, "P7", pts, prices, year, corner, size, 0.0, bio, gas)
                    for s in STRATS:
                        rows.append(dict(size=sname, year=year, bio_ets=int(bio), gas=gname, corner=corner, strategy=s, grant=0.0,
                                         A_eur_mwh=round(res[s]["A"], 2)))
                    slope = res["P7"]["A"] - p7_0["A"]  # EUR/MWh koko ketjua kohden
                    for g in GRANTS[1:]:
                        rows.append(dict(size=sname, year=year, bio_ets=int(bio), gas=gname, corner=corner, strategy="P7", grant=g,
                                         A_eur_mwh=round(p7_0["A"] + (1 - g) * slope, 2)))
                    best = min(REFS, key=lambda s: res[s]["A"])
                    s_star = (res[best]["A"] - p7_0["A"]) / slope if slope > 0 else None
                    cm = chain_meur(reg, size, corner)
                    sim = res["P7"]["sim"]
                    co2 = min(sim["engine_fuel_mwh"], w_el(reg, size) * res["P7"]["ptx_hours"] * reg.get("ptx_chain_eff_ch4_per_el")) * reg.get("natural_gas_co2_t_per_mwh")
                    opt = {f"g{int(g*100)}": round((p7_0["A"] + (1 - g) * slope - res["P6c"]["A"]) * demand / 1e6, 2) for g in GRANTS}
                    breakeven.append(dict(
                        size=sname, year=year, bio_ets=int(bio), gas=gname, corner=corner, best_reference=best,
                        option_price_vs_p6c_meur_y=opt,
                        best_reference_eur_mwh=round(res[best]["A"], 2), p7_eur_mwh=round(res["P7"]["A"], 2),
                        p7_chain0_eur_mwh=round(p7_0["A"], 2), chain_eur_mwh=round(slope, 2), chain_meur=round(cm, 1),
                        s_star=None if s_star is None else round(s_star, 3),
                        chain_meur_at_breakeven=None if s_star is None else round(s_star * cm, 1),
                        grant_needed=None if s_star is None else round(1 - s_star, 3),
                        ptx_hours=res["P7"]["ptx_hours"], captured_co2_t=round(co2)))
    out = dict(experiment="K-PÄÄTÖS poikkeama 6", test_run=bool(a.hours),
               preregistration=["K-PAATOS-ennakkokirjaus-v0.1.md", "K-PAATOS-poikkeama-3.md", "K-PAATOS-poikkeama-6.md"],
               state=STATE, sizes=sizes, gas_stress_eur_mwh=GAS_STRESS, demand_mwh=round(demand), method="A", wood_level="perus",
               unit="EUR/MWh verkkoon toimitettua lämpöä", rows=rows, breakeven=breakeven,
               parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    name = "k-paatos-p6-testi.json" if a.hours else "k-paatos-p6.json"
    (Path(a.out) / name).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out["parameter_snapshot"]["sha256"])


def w_el(reg, size):
    return size.get("satama_electrolysis_mw", reg.get("satama_electrolysis_mw"))


if __name__ == "__main__":
    main()
