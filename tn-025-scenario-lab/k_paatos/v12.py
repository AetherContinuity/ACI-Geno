"""K-TALVI v0.4: pitkä LNG-katko. Varaston täydennys tapahtumien välillä.

Vuosi tunneittain (sää 2024, hinta 2024/2025), varastotase kuten poikkeama 8 (v08.simulate_storage),
mutta täydennyslähteet erikseen:
  - LNG: jos saatavilla, varasto täydennetään täyteen joka tunti ostohinnalla (kuten P6c v0.4:ssä)
  - PtX (oma tai hankeyhtiö): tuotanto halvimpina q % tunneista, kun varastossa on tilaa
Kaksi tilaa: LNG saatavilla / LNG poikki koko vuoden. Mittarit ovat varmuusmittareita.

Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/v12.py --out k_paatos/tulokset
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import m1 as m13
import run_k_paatos as k
import v04
import v06
import v10

LAB = v06.LAB
HIGH = 200.0     # K-TALVI v0.3:n L1-laukaisija
FLOOR = 0.5
Q = 0.6
CASES = {  # nimi: (yksiköt, PtX-tuotanto MW CH4 [elektrolyysi MW], LNG-täydennys sallittu normaalitilassa)
    "P6c": ("P6c", 0, True),
    "oma-10MW": ("P7", 10, False),
    "hankeyhtio-20MW": ("P7", 20, True),
    "hankeyhtio-50MW": ("P7", 50, True),
}


def simulate(reg, u, pts, prices, year, v, wood, ely_mw, lng_ok, lng_price, q=Q, floor=FLOOR):
    season = {int(m) for m in reg.get("mustakorpi_heat_months").split(",")}
    eua = reg.get(f"eua_eur_t_{year}")
    oil_full = reg.get(f"lfo_eur_mwh_{year}") + eua * reg.get("lfo_co2_t_per_mwh")
    tax2 = reg.get("electricity_tax_class2_eur_mwh")
    gas_tax = reg.get("gas_chp_tax_eur_mwh")
    heat_eff = reg.get("engine_heat_eff")
    vom = reg.get("engine_vom_eur_per_mwh_el")
    hob_eff = reg.get("biomass_hob_eff") if v == "low" else reg.get("biomass_hob_eff", "low")
    hob_vom = reg.get("biomass_hob_vom_eur_mwh", v)
    fuel_of = {"HP2": reg.get("hp2_rated_fuel_mw"), "HP3": reg.get("hp3_rated_fuel_mw")}
    eff = reg.get("ptx_chain_eff_ch4_per_el")
    prod = ely_mw * eff
    cap = reg.get("satama_storage_mwh")
    meth_heat = ely_mw * reg.get("methanation_heat_per_el")
    low_heat = ely_mw * reg.get("ely_low_grade_heat_per_el", "base" if v == "low" else "low")
    plist = sorted(prices[t] for t, _, _ in pts)
    thr = plist[min(len(plist) - 1, int(q * len(plist)))]
    level = cap
    avg = lng_price
    r = dict(el_total=0.0, el_high=0.0, high_hours=0, high_hours_served=0, hours_above_floor=0, hours_empty=0,
             min_level=cap, deficit=0.0, oil=0.0, lng_bought=0.0, ptx_mwh=0.0, engine_fuel=0.0)
    for t, h, _ in pts:
        p = prices[t]
        rest = h
        if lng_ok and level < cap:
            add = cap - level
            avg = (avg * level + lng_price * add) / cap
            level = cap
            r["lng_bought"] += add
        if prod > 0 and p <= thr and level + prod <= cap + 1e-9:
            c = (p + m13.grid_fee(reg, t) + tax2) * ely_mw
            avg = (avg * level + c) / (level + prod) if level > 0 else c / prod
            level += prod
            r["ptx_mwh"] += prod
            lim = v04.lowgrade_fraction(reg, t.month) * h
            rest -= min(meth_heat + min(low_heat, lim), rest)
        for name, x in u.items():
            if x["kind"] in ("smr", "ext") or (x["kind"] == "ext_season" and t.month in season):
                rest -= min(x["th"], rest)
        offers = []
        for name, x in u.items():
            kd = x["kind"]
            if kd == "chp":
                f = fuel_of[name] / x["th"]
                offers.append((wood * f - p * x["el"] / x["th"], name, x))
            elif kd == "hob":
                offers.append((wood / hob_eff + hob_vom, name, x))
            elif kd == "engine":
                ee = x["el_eff"]
                offers.append(((avg + gas_tax) / heat_eff + vom * ee / heat_eff - p * ee / heat_eff, name, x))
            elif kd == "eboiler":
                offers.append(((p + m13.grid_fee(reg, t) + tax2) / reg.get("eboiler_eff"), name, x))
            elif kd == "reserve":
                offers.append((oil_full / reg.get("reserve_boiler_eff"), name, x))
        used, el_h = {}, 0.0
        for c, name, x in sorted(offers, key=lambda o: o[0]):
            if rest <= 0:
                break
            qq = min(x["th"], rest)
            if x["kind"] == "engine":
                qq = min(qq, max(0.0, level - floor * cap) * heat_eff)
                if qq <= 1e-9:
                    continue
                level -= qq / heat_eff
                r["engine_fuel"] += qq / heat_eff
                el_h += qq * x["el_eff"] / heat_eff
            elif x["kind"] == "reserve":
                r["oil"] += qq
            rest -= qq
            used[name] = qq
        if rest > 1e-6:
            for name, x in u.items():
                if x["kind"] != "engine" or rest <= 1e-9:
                    continue
                qq = min(x["th"] - used.get(name, 0.0), rest, level * heat_eff)
                if qq <= 1e-9:
                    continue
                level -= qq / heat_eff
                r["engine_fuel"] += qq / heat_eff
                el_h += qq * x["el_eff"] / heat_eff
                rest -= qq
                used[name] = used.get(name, 0.0) + qq
        if rest > 1e-6:
            r["deficit"] += rest
        # sähköajo: hintaohjattu pohjan yläpuolelta; yli HIGH-tunteina myös pohjasta (K-TALVI v0.3 L1)
        for name, x in u.items():
            if x["kind"] != "engine":
                continue
            ee = x["el_eff"]
            spare = x["th"] - used.get(name, 0.0)
            reserve_ok = p >= HIGH
            avail = level if reserve_ok else max(0.0, level - floor * cap)
            if spare <= 1e-9 or avail <= 1e-9 or p < avg / ee + vom:
                continue
            fuel = min(spare / heat_eff, avail)
            level -= fuel
            r["engine_fuel"] += fuel
            el_h += fuel * ee
        r["el_total"] += el_h
        if p >= HIGH:
            r["high_hours"] += 1
            r["el_high"] += el_h
            if el_h > 1e-6:
                r["high_hours_served"] += 1
        if level > floor * cap + 1e-6:
            r["hours_above_floor"] += 1
        if level < 1.0:
            r["hours_empty"] += 1
        r["min_level"] = min(r["min_level"], level)
    r["end_level"] = level
    return r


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
    rows = []
    size_base = {"engine_count": 1, "satama_storage_mwh": 5000}
    for year in (2024, 2025):
        prices = v06.shifted_prices(pts, year)
        for corner in ("low", "high"):
            lng = v10.fossil_gas(reg, year, corner)
            for name, (strat, mw, lng_normal) in CASES.items():
                for state in ("lng_saatavilla", "lng_poikki"):
                    lng_ok = lng_normal and state == "lng_saatavilla"
                    size = dict(size_base, satama_electrolysis_mw=max(mw, 1), satama_methanation_kg_ch4_h=50 * max(mw, 1))
                    w = v06.Wrap(reg, size, 1.0, False, year, None)
                    u = k.units(w, strat, v06.STATE)
                    wood = v04.wood_price(w, year, "perus")
                    s = simulate(w, u, pts, prices, year, corner, wood, mw, lng_ok, lng)
                    rows.append(dict(year=year, corner=corner, case=name, state=state, lng_refill=lng_ok,
                                     **{k_: (round(v_, 1) if isinstance(v_, float) else v_) for k_, v_ in s.items()}))
    out = dict(experiment="K-TALVI v0.4", test_run=bool(a.hours),
               preregistration=["K-TALVI-ennakkokirjaus-v0.4.md"], high_price=HIGH, floor=FLOOR, q=Q,
               storage_mwh=5000, engines=1, rows=rows, parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    name = "k-talvi-v0.4-testi.json" if a.hours else "k-talvi-v0.4.json"
    (Path(a.out) / name).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out["parameter_snapshot"]["sha256"])


if __name__ == "__main__":
    main()
