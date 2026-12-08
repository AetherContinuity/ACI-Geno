"""K-PÄÄTÖS poikkeama 8: P7 varaston tunnittaisella taseella.

P7:n ajo uudella simuloinnilla (simulate_storage), joka on v04.simulate täydennettynä:
  - varasto alkaa täytenä, arvona vuoden PtX-tuntien jälleenhankintahinta; PtX ajaa, kun spot <= vuoden hintakvantiili q ja varastossa on tilaa
  - moottorit polttavat vain varastossa olevaa kaasua; ansiojärjestyksessä hinta = varaston
    keskihinta (painotettu, kausaalinen) + lämmöntuotannon kaasuvero
  - taloudellinen ajo (lämpö ja pelkkä sähkö) vain varaston pohjan (floor × kapasiteetti) yläpuolelta;
    pohjan alapuolinen osa käytetään vain, jos lämpöä ei muuten saada (varakattiloidenkin jälkeen)
  - kassavirta: PtX-sähkö ostohetkellä; loppuvaraston muutos arvostetaan keskihintaan
P0, P1c ja P6c kuten poikkeamassa 6 (v06.cost). Vain menetelmä A.

Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/v08.py --out k_paatos/tulokset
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
QUANTILES = (0.10, 0.25, 0.40)
FLOOR = 0.5


def simulate_storage(reg, u, pts, prices, year, v, wood, q, floor=FLOOR):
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
    cap_el = reg.get("satama_electrolysis_mw")
    eff = reg.get("ptx_chain_eff_ch4_per_el")
    prod = min(cap_el * eff, reg.get("satama_methanation_kg_ch4_h") * 13.89 / 1000)
    cap = reg.get("satama_storage_mwh")
    meth_heat = cap_el * reg.get("methanation_heat_per_el")
    low_heat = cap_el * reg.get("ely_low_grade_heat_per_el", "base" if v == "low" else "low")
    plist = sorted(prices[t] for t, _, _ in pts)
    thr = plist[min(len(plist) - 1, int(q * len(plist)))]
    level = start = cap
    cheap = [(prices[t] + m13.grid_fee(reg, t) + tax2) for t, _, _ in pts if prices[t] <= thr]
    avg = sum(cheap) / len(cheap) / eff  # alkuvaraston arvo: vuoden PtX-tuntien jälleenhankintahinta
    first_unit_cost = avg
    A = 0.0
    r = dict(engine_fuel_mwh=0.0, engine_power_only_mwh_el=0.0, ptx_hours=0, ptx_el_cost_eur=0.0, ptx_heat_delivered_mwh=0.0,
             deficit_mwh=0.0, smr_absorbed_mwh=0.0, min_level_mwh=cap, oil_heat_mwh=0.0, dumped_heat_mwh=0.0,
             ext_absorbed_by_month={}, heat_by_kind={})
    for t, h, _ in pts:
        p = prices[t]
        rest = h
        if p <= thr and level + prod <= cap + 1e-9:
            c = (p + m13.grid_fee(reg, t) + tax2) * cap_el
            unit = c / prod
            avg = (avg * level + c) / (level + prod) if level > 0 else unit
            level += prod
            r["ptx_hours"] += 1
            r["ptx_el_cost_eur"] += c
            lim = v04.lowgrade_fraction(reg, t.month) * h
            q_ptx = min(meth_heat + min(low_heat, lim), rest)
            rest -= q_ptx
            r["ptx_heat_delivered_mwh"] += q_ptx
        for name, x in u.items():
            if x["kind"] in ("smr", "ext") or (x["kind"] == "ext_season" and t.month in season):
                qq = min(x["th"], rest)
                rest -= qq
                if x["kind"] == "smr":
                    r["smr_absorbed_mwh"] += qq
                elif x["kind"] in ("ext", "ext_season"):
                    r["ext_absorbed_by_month"][t.month] = r["ext_absorbed_by_month"].get(t.month, 0.0) + qq
        fuel_price = avg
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
                offers.append(((fuel_price + gas_tax) / heat_eff + vom * ee / heat_eff - p * ee / heat_eff, name, x))
            elif kd == "eboiler":
                offers.append(((p + m13.grid_fee(reg, t) + tax2) / reg.get("eboiler_eff"), name, x))
            elif kd == "reserve":
                offers.append((oil_full / reg.get("reserve_boiler_eff"), name, x))
        used = {}
        for c, name, x in sorted(offers, key=lambda o: o[0]):
            if rest <= 0:
                break
            qq = min(x["th"], rest)
            if x["kind"] == "engine":
                qq = min(qq, max(0.0, level - floor * cap) * heat_eff)  # taloudellinen ajo vain pohjan yläpuolelta
                if qq <= 1e-9:
                    continue
                fuel = qq / heat_eff
                level -= fuel
                r["engine_fuel_mwh"] += fuel
                ept = x["el_eff"] / heat_eff
                A += qq * (gas_tax / heat_eff + vom * ept - p * ept)  # polttoaine maksettu PtX-sähkönä
            else:
                A += qq * c
                if x["kind"] == "reserve":
                    r["oil_heat_mwh"] += qq
            rest -= qq
            used[name] = qq
            r["heat_by_kind"][x["kind"]] = r["heat_by_kind"].get(x["kind"], 0.0) + qq
        if rest > 1e-6:  # pohjan alapuolinen varasto vain vajeen estämiseen
            for name, x in u.items():
                if x["kind"] != "engine" or rest <= 1e-9:
                    continue
                qq = min(x["th"] - used.get(name, 0.0), rest, level * heat_eff)
                if qq <= 1e-9:
                    continue
                fuel = qq / heat_eff
                level -= fuel
                r["engine_fuel_mwh"] += fuel
                r["reserve_draw_mwh"] = r.get("reserve_draw_mwh", 0.0) + fuel
                ept = x["el_eff"] / heat_eff
                A += qq * (gas_tax / heat_eff + vom * ept - p * ept)
                rest -= qq
                used[name] = used.get(name, 0.0) + qq
        if rest > 1e-6:
            r["deficit_mwh"] += rest
        for name, x in u.items():
            if x["kind"] != "engine":
                continue
            ee = x["el_eff"]
            spare = x["th"] - used.get(name, 0.0)
            avail = max(0.0, level - floor * cap)
            if spare <= 1e-9 or avail <= 1e-9 or p < avg / ee + vom:
                continue
            fuel = min(spare / heat_eff, avail)
            el = fuel * ee
            level -= fuel
            r["engine_fuel_mwh"] += fuel
            r["engine_power_only_mwh_el"] += el
            r["dumped_heat_mwh"] += fuel * heat_eff
            A += el * vom - el * p
        r["min_level_mwh"] = min(r["min_level_mwh"], level)
    end_avg = avg
    r["start_mwh"], r["end_mwh"], r["avg_cost_eur_mwh_ch4"] = start, level, end_avg
    r["first_unit_cost"] = first_unit_cost
    # kassavirta: PtX-sähkö + varaston muutos keskihintaan (loppu > alku hyvitetään, alle veloitetaan)
    A += r["ptx_el_cost_eur"] - (level - start) * end_avg
    r["A"] = A
    return r


def p7_cost(reg, pts, prices, year, corner, size, cf, bio, q):
    w = v06.Wrap(reg, size, cf, bio, year, None)
    u = k.units(w, "P7", v06.STATE)
    wood = v04.wood_price(w, year, "perus")
    sim = simulate_storage(w, u, pts, prices, year, corner, wood, q)
    capA, _, engA, _, missing = v04.fixed_costs(w, "P7", u, sim, pts, prices, year, corner, frozenset())
    demand = sum(h for _, h, _ in pts)
    return dict(A=(sim["A"] + capA + engA) / demand, sim=sim, missing=missing)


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
    out_be = []
    for year in (2024, 2025):
        prices = v06.shifted_prices(pts, year)
        for sname, size in sizes.items():
            for bio in (False, True):
                for gname, gas in v06.GAS_STRESS.items():
                    for corner in ("low", "high"):
                        res = {s: v06.cost(reg, s, pts, prices, year, corner, size, 1.0, bio, gas) for s in v06.REFS}
                        best = min(v06.REFS, key=lambda s: res[s]["A"])
                        cm = v06.chain_meur(reg, size, corner)
                        for q in QUANTILES:
                            p7 = p7_cost(reg, pts, prices, year, corner, size, 1.0, bio, q)
                            p70 = p7_cost(reg, pts, prices, year, corner, size, 0.0, bio, q)
                            slope = p7["A"] - p70["A"]
                            s_star = (res[best]["A"] - p70["A"]) / slope if slope > 0 else None
                            sim = p7["sim"]
                            out_be.append(dict(
                                size=sname, year=year, bio_ets=int(bio), gas=gname, corner=corner, ptx_quantile=q,
                                best_reference=best, best_reference_eur_mwh=round(res[best]["A"], 2),
                                p6c_eur_mwh=round(res["P6c"]["A"], 2), p7_eur_mwh=round(p7["A"], 2),
                                p7_chain0_eur_mwh=round(p70["A"], 2), chain_meur=round(cm, 1),
                                s_star=None if s_star is None else round(s_star, 3),
                                grant_needed=None if s_star is None else round(1 - s_star, 3),
                                option_price_vs_p6c_meur_y={f"g{int(g*100)}": round((p70["A"] + (1 - g) * slope - res["P6c"]["A"]) * demand / 1e6, 2) for g in v06.GRANTS},
                                ptx_hours=sim["ptx_hours"], avg_cost_eur_mwh_ch4=round(sim["avg_cost_eur_mwh_ch4"], 1),
                                engine_fuel_mwh=round(sim["engine_fuel_mwh"]), power_only_mwh_el=round(sim["engine_power_only_mwh_el"]),
                                start_mwh=round(sim["start_mwh"]), end_mwh=round(sim["end_mwh"]), min_level_mwh=round(sim["min_level_mwh"]),
                                ptx_heat_mwh=round(sim["ptx_heat_delivered_mwh"]), oil_heat_mwh=round(sim["oil_heat_mwh"]),
                                deficit_mwh=round(sim["deficit_mwh"]), reserve_draw_mwh=round(sim.get("reserve_draw_mwh", 0.0)), missing=p7["missing"],
                                p6c_engine_fuel_mwh=round(res["P6c"]["sim"]["engine_fuel_mwh"])))
    out = dict(experiment="K-PÄÄTÖS poikkeama 8", test_run=bool(a.hours),
               preregistration=["K-PAATOS-ennakkokirjaus-v0.1.md", "K-PAATOS-poikkeama-6.md", "K-PAATOS-poikkeama-8.md"],
               state=v06.STATE, sizes=sizes, gas_stress_eur_mwh=v06.GAS_STRESS, quantiles=QUANTILES, floor=FLOOR,
               demand_mwh=round(demand), method="A", unit="EUR/MWh verkkoon toimitettua lämpöä", breakeven=out_be,
               parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    name = "k-paatos-p8-testi.json" if a.hours else "k-paatos-p8.json"
    (Path(a.out) / name).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out["parameter_snapshot"]["sha256"])


if __name__ == "__main__":
    main()
