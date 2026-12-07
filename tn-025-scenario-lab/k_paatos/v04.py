"""K-PÄÄTÖS v0.4 (poikkeama 3): laajennettu strategiajoukko, mittarit 1–4.

Mittari 1 kuten v0.3 (poikkeama 2), lisäksi:
  - P0, P1a/b/c, P6o, P6c, P7, P7s sekä SMR-variantit 150 (take-or-pay) ja 50 (joustava)
  - PtX-lämpö pakkotuotantona elektrolyysin ajotunteina (ketjuhyötysuhteesta johdettu)
  - moottorien sähköajo: jäljelle jäävä teho ajaa, kun tuntihinta ylittää sähkön rajakustannuksen;
    lämpö hukataan, jos verkossa ei ole tilaa
  - käyttämätön lämpö lähteittäin ja kuukausittain, hukkajäähdyttimen huipputeho
  - päästöoikeus kaikelle fossiiliselle polttoaineelle, öljyn vero pois sähköajosta
  - hakkeen hinta kolmella tasolla puuta käyttäville strategioille
  - moottorit omana pääomana ja kolmannen osapuolen rahoittamina

Rajaukset: lämpöjohtoinen ajo muuten kuin moottoreiden sähköajossa; VolagHy- ja
Mustakorpi-lämpö ensin hinnatta (?); olemassa olevan CHP:n, varakattiloiden ja
sähkökattilan kiinteät kulut puuttuvat kaikista samalla tavalla; kysyntä 2024-säällä;
PtX:n ajotunnit valitaan ensimmäisen ajon polttoaineesta, eikä toisen ajon muutos
palaa valintaan; P6o:n öljyvaraston koko oletetaan satama_storage_mwh:ksi mittarissa 2.

Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/v04.py --out k_paatos/tulokset
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import m1 as m13
import run_k_paatos as k

LAB = Path(__file__).resolve().parents[1]
WOOD_LEVELS = ("perus", "2021", "stressi")
WOOD_SENSITIVE = ("P0", "P1a", "P1b", "P1c", "P6c", "P7", "P7s-150", "P7s-50")
SUMMER_TEMPS = (5, 6, 7, 8, 9)


def wood_price(reg, year, level):
    return {"perus": reg.get(f"woodchip_eur_mwh_{year}"), "2021": reg.get("woodchip_eur_mwh_2021"),
            "stressi": reg.get("woodchip_stress_eur_mwh")}[level]


def lowgrade_fraction(reg, month):
    key = "dh_supply_return_summer_c" if month in SUMMER_TEMPS else "dh_supply_return_winter_c"
    sup, ret = (float(x) for x in str(reg.get(key)).split(","))
    src, app = reg.get("ptx_low_grade_source_c"), reg.get("heat_exchanger_approach_c")
    return max(0.0, min(1.0, (src - app - ret) / (sup - ret)))


def smr_capex(reg, strategy, v):
    """Poikkeama 3 § 9b.3."""
    if strategy.endswith("-50"):
        return reg.get("smr_series_capex_eur", "low") if v == "low" else reg.get("smr_foak_capex_eur", "high") / 2
    if v == "low":
        return 3 * reg.get("smr_series_capex_eur", "low")
    return reg.get("smr_foak_capex_eur", "high") + reg.get("smr_series_capex_eur", "high")


def simulate(reg, strategy, u, pts, prices, year, v, wood, ptx_hours=frozenset()):
    """Yksi vuosi tunneittain. Palauttaa kustannukset (EUR) ja lämpövirrat."""
    season = {int(m) for m in reg.get("mustakorpi_heat_months").split(",")}
    eua = reg.get(f"eua_eur_t_{year}")
    lfo = reg.get(f"lfo_eur_mwh_{year}")
    oil_full = lfo + eua * reg.get("lfo_co2_t_per_mwh")
    oil_power = oil_full - reg.get("lfo_heat_tax_eur_mwh")
    gas_power = reg.get(f"natural_gas_eur_mwh_{year}") + reg.get("lng_delivery_premium_eur_mwh", v) + eua * reg.get("natural_gas_co2_t_per_mwh")
    gas_heat = gas_power + reg.get("gas_chp_tax_eur_mwh")
    tax2 = reg.get("electricity_tax_class2_eur_mwh")
    heat_eff = reg.get("engine_heat_eff")
    vom = reg.get("engine_vom_eur_per_mwh_el")
    hob_eff = reg.get("biomass_hob_eff") if v == "low" else reg.get("biomass_hob_eff", "low")
    hob_vom = reg.get("biomass_hob_vom_eur_mwh", v)
    fuel_of = {"HP2": reg.get("hp2_rated_fuel_mw"), "HP3": reg.get("hp3_rated_fuel_mw")}
    ptx_el = -u["PtX"]["el"] if "PtX" in u else 0.0
    meth_heat = ptx_el * reg.get("methanation_heat_per_el")
    low_heat = ptx_el * reg.get("ely_low_grade_heat_per_el", "base" if v == "low" else "low")
    A = B = 0.0
    r = dict(heat_by_kind={}, engine_fuel_mwh=0.0, engine_power_only_mwh_el=0.0, dumped_engine_heat_mwh=0.0, dump_peak_mw=0.0,
             smr_absorbed_mwh=0.0, ext_absorbed_by_month={}, oil_heat_mwh=0.0, ptx_heat_delivered_mwh=0.0,
             unabsorbed_by_source={}, unabsorbed_by_month={}, deficit_mwh=0.0)
    ub, um = r["unabsorbed_by_source"], r["unabsorbed_by_month"]

    hour_dump = [0.0]

    def reject(src, q, month):
        if q > 1e-9:
            if src in ("PtX", "moottorit"):
                hour_dump[0] += q
            ub[src] = ub.get(src, 0.0) + q
            um.setdefault(src, {})
            um[src][month] = um[src].get(month, 0.0) + q

    for t, h, _ in pts:
        p = prices[t]
        rest = h
        dump = 0.0
        hour_dump[0] = 0.0
        must = []
        for name, x in u.items():
            if x["kind"] in ("smr", "ext") or (x["kind"] == "ext_season" and t.month in season):
                must.append((name, x["kind"], x["th"]))
        if t in ptx_hours and ptx_el:
            lim = lowgrade_fraction(reg, t.month) * h
            reject("PtX", max(0.0, low_heat - lim), t.month)
            must.append(("PtX", "ptx", meth_heat + min(low_heat, lim)))
        for name, kind, q0 in must:
            q = min(q0, rest)
            rest -= q
            src = "SMR" if kind == "smr" else name
            reject(src, q0 - q, t.month)
            if kind == "smr":
                r["smr_absorbed_mwh"] += q
            elif kind in ("ext", "ext_season"):
                r["ext_absorbed_by_month"][t.month] = r["ext_absorbed_by_month"].get(t.month, 0.0) + q
            elif kind == "ptx":
                r["ptx_heat_delivered_mwh"] += q
        offers = []
        for name, x in u.items():
            kd = x["kind"]
            if kd == "chp":
                f = fuel_of[name] / x["th"]
                offers.append((wood * f - p * x["el"] / x["th"], name, x, wood * f))
            elif kd == "hob":
                c = wood / hob_eff + hob_vom
                offers.append((c, name, x, c))
            elif kd == "engine":
                ee = x["el_eff"]
                fuel_h = {"gas": gas_heat, "oil": oil_full, "meoh": None}[x["fuel"]]
                if fuel_h is None:
                    offers.append((-p * ee / heat_eff + vom * ee / heat_eff, name, x, None))
                else:
                    gross = fuel_h / heat_eff + vom * ee / heat_eff
                    offers.append((gross - p * ee / heat_eff, name, x, gross))
            elif kd == "eboiler":
                c = (p + m13.grid_fee(reg, t) + tax2) / reg.get("eboiler_eff")
                offers.append((c, name, x, c))
            elif kd == "reserve":
                c = oil_full / reg.get("reserve_boiler_eff")
                offers.append((c, name, x, c))
        used = {}
        for c, name, x, gross in sorted(offers, key=lambda o: o[0]):
            if rest <= 0:
                break
            q = min(x["th"], rest)
            rest -= q
            used[name] = q
            r["heat_by_kind"][x["kind"]] = r["heat_by_kind"].get(x["kind"], 0.0) + q
            if x["kind"] == "chp":
                A += q * c
                B += q * gross * m13.heat_share(x["th"], x["el"], reg)
            elif x["kind"] == "engine":
                r["engine_fuel_mwh"] += q / heat_eff
                ept = x["el_eff"] / heat_eff
                if gross is None:
                    A += q * (vom * ept - p * ept)
                    B += q * vom * ept * m13.heat_share(x["th"], x["el"], reg)
                else:
                    A += q * c
                    B += q * gross * m13.heat_share(x["th"], x["el"], reg)
            else:
                A += q * c
                B += q * c
                if x["kind"] == "reserve":
                    r["oil_heat_mwh"] += q
        if rest > 1e-6:
            r["deficit_mwh"] += rest
        # moottorien sähköajo: jäljelle jäävä teho, lämpö hukataan (verkossa ei tilaa)
        for name, x in u.items():
            if x["kind"] != "engine" or x["fuel"] == "meoh":
                continue
            ee = x["el_eff"]
            fp = gas_power if x["fuel"] == "gas" else oil_power
            mc = fp / ee + vom
            spare = x["th"] - used.get(name, 0.0)
            if p >= mc and spare > 1e-9:
                el = spare * ee / heat_eff
                fuel = spare / heat_eff
                r["engine_fuel_mwh"] += fuel if x["fuel"] == "gas" else 0.0
                r["engine_power_only_mwh_el"] += el
                A += fuel * fp + el * vom - el * p  # menetelmä A: sähköajon kate lämmön hyväksi
                dump += spare
        if dump:
            r["dumped_engine_heat_mwh"] += dump
            reject("moottorit", dump, t.month)
        r["dump_peak_mw"] = max(r["dump_peak_mw"], hour_dump[0])
    r["A"], r["B"] = A, B
    return r


def fixed_costs(reg, strategy, u, sim, pts, prices, year, v, ptx_hours):
    """Pääoma ja kiinteät vuodessa (EUR). Palauttaa (A_lisä, B_lisä, moottorien osuus, puuttuvat)."""
    b = k.base_of(strategy)
    ann = lambda yrs: m13.annuity(reg, yrs)  # noqa: E731
    missing = []
    eng_kw = sum(x["el"] for x in u.values() if x["kind"] == "engine") * 1000
    eng_share = m13.heat_share(1.0, reg.get("engine_el_eff") / reg.get("engine_heat_eff"), reg) if eng_kw else 0.0
    eng_fixed = (reg.get("engine_capex_eur_per_kwe", v) * ann(reg.get("asset_lifetime_y")) + reg.get("engine_fom_eur_per_kw_y")) * eng_kw
    lng_m3 = reg.get("satama_storage_mwh") / 13.89 / 0.45 / 0.85
    tank = reg.get("lng_tank_capex_eur_per_m3", v) * lng_m3 * ann(reg.get("asset_lifetime_y"))
    capA = capB = 0.0
    if eng_kw and b in ("P4", "P6", "P6c", "P7", "P7s"):
        capA += tank
        capB += tank * eng_share
        missing.append("nesteytys / vastaanotto ja höyrystys")
    if b == "P4b" and eng_kw:
        t2 = reg.get("methanol_tank_capex_eur_per_gwh") * reg.get("satama_storage_mwh") / 1000 * ann(reg.get("asset_lifetime_y"))
        capA += t2
        capB += t2 * eng_share
        missing.append("metanolin hinta")
    if b == "P6o":
        missing.append("öljyvaraston koko (oletettu satama_storage_mwh)")
    if b in k.PTX:
        ely = reg.get("electrolysis_capex_eur_per_kw", v) * reg.get("satama_electrolysis_mw") * 1000
        meth = reg.get("methanation_capex_eur_per_kw_ch4", v) * reg.get("satama_methanation_kg_ch4_h") * 13.89
        cc = reg.get("co2_capture_capex_eur", v)
        chain = (ely + meth + cc) * ann(reg.get("asset_lifetime_y"))
        cap_el = reg.get("satama_electrolysis_mw")
        tax2 = reg.get("electricity_tax_class2_eur_mwh")
        el_cost = sum((prices[t] + m13.grid_fee(reg, t) + tax2) * cap_el for t in ptx_hours)
        own = min(sim["engine_fuel_mwh"], cap_el * len(ptx_hours) * reg.get("ptx_chain_eff_ch4_per_el"))
        gas_fossil = (reg.get(f"natural_gas_eur_mwh_{year}") + reg.get("lng_delivery_premium_eur_mwh", v)
                      + reg.get(f"eua_eur_t_{year}") * reg.get("natural_gas_co2_t_per_mwh"))
        net = chain + el_cost - own * gas_fossil
        capA += net
        capB += net * eng_share
    if b in k.WOOD_BOILER:
        mw = reg.get("p1c_hob_mwth")
        hob = reg.get("biomass_hob_capex_eur_per_mwth", v) * mw * ann(reg.get("chp_lifetime_y")) + reg.get("biomass_hob_fom_eur_per_mwth_y", v) * mw
        capA += hob
        capB += hob
    if b == "P1a":
        missing.append("HP2:n modernisointi")
    if b == "P1b":
        c = reg.get("hp2_replacement_chp_capex_eur") * ann(reg.get("chp_lifetime_y"))
        share = m13.heat_share(reg.get("hp2_rated_heat_mwth"), reg.get("hp2_rated_electric_mw"), reg)
        capA += c
        capB += c * share
        missing += ["P1b:n pääoman yläraja", "P1b:n kiinteät käyttökulut"]
    smr_mods = sum(1 for x in u.values() if x["kind"] == "smr")
    if smr_mods:
        avail = smr_mods * reg.get("ldr50_unit_mwh_per_y")
        om = reg.get("smr_om_eur_mwh", "low" if v == "low" else "high")
        capex = smr_capex(reg, strategy, v)
        cap_ann = capex * ann(reg.get("smr_lifetime_y"))
        if b == "P2":
            cost = cap_ann + om * avail
        else:
            price = cap_ann / avail + om
            take_or_pay = b in ("P3", "P5a", "P7s") and not strategy.endswith("-50")
            if b == "P5b":
                take_or_pay = False
            cost = price * (avail if take_or_pay else sim["smr_absorbed_mwh"])
        capA += cost
        capB += cost
    if any(x["kind"] in ("ext", "ext_season") for x in u.values()):
        missing.append("ostolämmön hinta (VolagHy/Mustakorpi)")
    if sim["deficit_mwh"] > 1e-6:
        missing.append("lämpövaje")
    eng_A = eng_fixed
    eng_B = eng_fixed * eng_share
    return capA, capB, eng_A, eng_B, sorted(set(missing))


def ptx_schedule(reg, prices_list, engine_fuel):
    cap = reg.get("satama_electrolysis_mw")
    need_el = engine_fuel / reg.get("ptx_chain_eff_ch4_per_el")
    n = min(len(prices_list), math.ceil(need_el / cap)) if need_el > 0 else 0
    return frozenset(t for t, _ in sorted(prices_list, key=lambda x: x[1])[:n])


def pricelist_cost(reg, ext_by_month):
    w, s, su = (reg.get(f"ke_heat_purchase_{x}_eur_mwh") for x in ("winter", "shoulder", "summer"))
    price = {12: w, 1: w, 2: w, 6: su, 7: su, 8: su}
    return sum(q * price.get(m, s) for m, q in ext_by_month.items())


def evaluate(reg, strategy, state, pts, prices, year, v, wood_level, cache):
    if k.base_of(strategy) == "P4b" and not state["volaghy"]:
        return None
    u = k.units(reg, strategy, state)
    key = (strategy, json.dumps({n: (x["kind"], round(x["th"], 6)) for n, x in u.items()}, sort_keys=True), year, v, wood_level)
    if key in cache:
        return cache[key]
    wood = wood_price(reg, year, wood_level)
    sim = simulate(reg, strategy, u, pts, prices, year, v, wood)
    hours = frozenset()
    if "PtX" in u:
        hours = ptx_schedule(reg, [(t, prices[t]) for t, _, _ in pts], sim["engine_fuel_mwh"])
        sim = simulate(reg, strategy, u, pts, prices, year, v, wood, hours)
    capA, capB, engA, engB, missing = fixed_costs(reg, strategy, u, sim, pts, prices, year, v, hours)
    demand = sum(h for _, h, _ in pts)
    out = dict(
        A=(sim["A"] + capA + engA) / demand, B=(sim["B"] + capB + engB) / demand,
        A_engines_third_party=(sim["A"] + capA) / demand, B_engines_third_party=(sim["B"] + capB) / demand,
        missing=missing, sim=sim, ptx_hours=len(hours),
        ext_cost_at_pricelist_eur_mwh=pricelist_cost(reg, sim["ext_absorbed_by_month"]) / demand)
    cache[key] = out
    return out


def states():
    out = []
    for m in (True, False):
        for vv in (True, False):
            for s in k.SMR_STATES:
                for rec in k.HEAT_RECOVERY:
                    if not m and rec != 0.0:
                        continue
                    out.append(dict(mustakorpi=m, volaghy=vv, smr=s, recovery=rec))
    return out


def run_m1(reg, pts, price_files, strategies=k.STRATEGIES_V04):
    out = {}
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
        for st in states():
            sk = f"M{int(st['mustakorpi'])}-V{int(st['volaghy'])}-R{st['smr']}-h{st['recovery']}"
            for p in strategies:
                for wl in WOOD_LEVELS:
                    if wl != "perus" and p not in WOOD_SENSITIVE:
                        continue
                    res = {c: evaluate(reg, p, st, pts, shifted, year, c, wl, cache) for c in ("low", "high")}
                    if res["low"] is None:
                        continue
                    lo, hi = res["low"], res["high"]
                    sim = lo["sim"]
                    rnd = lambda a, b: [round(a, 2), round(b, 2)]  # noqa: E731
                    entry = dict(
                        A_eur_mwh=rnd(lo["A"], hi["A"]), B_eur_mwh=rnd(lo["B"], hi["B"]),
                        A_engines_third_party=rnd(lo["A_engines_third_party"], hi["A_engines_third_party"]),
                        B_engines_third_party=rnd(lo["B_engines_third_party"], hi["B_engines_third_party"]),
                        missing=lo["missing"], ext_cost_at_pricelist_eur_mwh=round(lo["ext_cost_at_pricelist_eur_mwh"], 2))
                    if wl == "perus":
                        entry.update(
                            engine_fuel_mwh=round(sim["engine_fuel_mwh"]), engine_power_only_mwh_el=round(sim["engine_power_only_mwh_el"]),
                            dump_peak_mw=round(sim["dump_peak_mw"], 1), oil_heat_mwh=round(sim["oil_heat_mwh"]),
                            ptx_hours=lo["ptx_hours"], ptx_heat_delivered_mwh=round(sim["ptx_heat_delivered_mwh"]),
                            smr_absorbed_mwh=round(sim["smr_absorbed_mwh"]),
                            unabsorbed_by_source_mwh={s: round(q) for s, q in sim["unabsorbed_by_source"].items()},
                            unabsorbed_by_month_mwh={s: {m: round(q) for m, q in sorted(d.items())} for s, d in sim["unabsorbed_by_month"].items()})
                    out.setdefault(wl, {}).setdefault(str(year), {}).setdefault(sk, {})[p] = entry
    return out


def verdict_sets(m1_base):
    """H2 ja H4 kahdella joukolla (poikkeama 3 § 7)."""
    ext = m13.verdicts(m1_base)
    inv = {v: k_ for k_, v in k.ORIGINAL_V04.items()}
    orig = {y: {sk: {inv[p]: r for p, r in st.items() if p in inv} for sk, st in states_.items()} for y, states_ in m1_base.items()}
    return dict(laajennettu=ext, v03_joukko=m13.verdicts(orig))


def smr_value(m1):
    """P7s − P7 jokaisella hakkeen hinnalla, kulmat [low, high], menetelmät A ja B."""
    out = {}
    for wl, years in m1.items():
        for y, sts in years.items():
            for sk, strat in sts.items():
                if "P7" not in strat:
                    continue
                for var in ("P7s-150", "P7s-50"):
                    if var in strat:
                        d = {m: [round(strat[var][f"{m}_eur_mwh"][i] - strat["P7"][f"{m}_eur_mwh"][i], 2) for i in (0, 1)] for m in ("A", "B")}
                        out.setdefault(wl, {}).setdefault(y, {}).setdefault(sk, {})[var] = d
    return out


def capital_v04(reg):
    ann = lambda yrs: m13.annuity(reg, yrs)  # noqa: E731
    rng = lambda lo, hi: [round(lo / 1e6, 1), round(hi / 1e6, 1)]  # noqa: E731
    eng_kw = reg.get("engine_unit_mwe") * reg.get("engine_count") * 1000
    mw = reg.get("p1c_hob_mwth")
    hob = [reg.get("biomass_hob_capex_eur_per_mwth", v) * mw for v in ("low", "high")]
    be = [reg.get("engine_capex_eur_per_kwe", v) * ann(reg.get("asset_lifetime_y")) + reg.get("engine_fom_eur_per_kw_y") for v in ("low", "high")]
    smr = {s: rng(smr_capex(reg, s, "low"), smr_capex(reg, s, "high")) for s in ("P2-150", "P2-50")}
    return dict(
        P0=dict(capital_meur=0.0),
        P1a=dict(capital_meur=None, note="hp2_modernisation_capex_eur ? — tasapainopiste"),
        P1b=dict(capital_meur_lower_bound=round(reg.get("hp2_replacement_chp_capex_eur") / 1e6, 1)),
        P1c=dict(capital_meur=rng(*hob), price_year=2020),
        **{s: dict(capital_meur=smr[s]) for s in smr},
        engines=dict(capital_meur=rng(reg.get("engine_capex_eur_per_kwe", "low") * eng_kw, reg.get("engine_capex_eur_per_kwe", "high") * eng_kw),
                     third_party_breakeven_eur_per_kw_y=[round(x, 1) for x in be],
                     note="vuosimaksu, jolla moottorit ovat omistajalle kustannusneutraalit (annuiteetti + kiinteä käyttö)"),
        co2_limit_check=dict(limit_g_kwh=reg.get("capacity_mechanism_co2_limit_g_kwh"),
                             gas_g_kwh=round(reg.get("natural_gas_co2_t_per_mwh") / reg.get("engine_el_eff") * 1000),
                             oil_g_kwh=round(reg.get("lfo_co2_t_per_mwh") / reg.get("df_oil_el_eff") * 1000)),
    )


def wood_autonomy(reg):
    """Runkopuuvaraston riittävyys tunteina puuta polttavilla yksiköillä täydellä teholla."""
    lo, hi = reg.get("haapaniemi_log_yard_mwh", "low"), reg.get("haapaniemi_log_yard_mwh", "high")
    burn = {"P0": reg.get("hp3_rated_fuel_mw"),
            "P1a/P1b": reg.get("hp3_rated_fuel_mw") + reg.get("hp2_rated_fuel_mw"),
            "P1c/P6c/P7": reg.get("hp3_rated_fuel_mw") + reg.get("p1c_hob_mwth") / reg.get("biomass_hob_eff")}
    return {s: dict(fuel_mw=round(f, 1), hours=[round(lo / f), round(hi / f)]) for s, f in burn.items()} | dict(
        chipping_limit="haapaniemi_chipping_mw ? — käyttönopeus rajattu")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--hours", type=int, default=None, help="testiajo: vain n ensimmäistä tuntia")
    a = ap.parse_args(argv)
    reg = k.Registry()
    cal, _ = k.read_weather(LAB.parent / "tieto/syotteet/kuopio-savilahti-fmi-2024.csv")
    win, filled = k.read_weather(LAB / "tieto/syotteet/kuopio-savilahti-fmi-talvi-2025-26.csv")
    base = k.peak_matched_base(reg, cal)
    pts, _ = k.demand_series(reg, cal, cal, base)
    p25, _ = k.demand_series(reg, cal, win, base)
    if a.hours:
        pts = pts[: a.hours]
    files = {y: LAB / f"tieto/syotteet/spot-fi-{y}.csv" for y in (2024, 2025)}
    m1 = run_m1(reg, pts, files)
    out = dict(
        experiment="K-PÄÄTÖS v0.4", test_run=bool(a.hours),
        preregistration=["K-PAATOS-ennakkokirjaus-v0.1.md", "K-PAATOS-poikkeama-1.md", "K-PAATOS-poikkeama-2.md", "K-PAATOS-poikkeama-3.md"],
        unit="EUR/MWh verkkoon toimitettua lämpöä, [kulma low, kulma high]",
        m1=m1, verdicts=verdict_sets(m1["perus"]), smr_value_p7s_minus_p7=smr_value(m1),
        m2_m3=k.run(reg, {"2024": pts, "talvi-2025-26": p25} if not a.hours else {"2024": pts}, k.STRATEGIES_V04),
        m4=capital_v04(reg), wood_autonomy=wood_autonomy(reg), h1=k.h1(reg),
        limitations=[x.strip() for x in __doc__.split("Rajaukset:")[1].split("Käyttö")[0].split("\n") if x.strip()],
        parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    name = "k-paatos-v0.4-testi.json" if a.hours else "k-paatos-v0.4.json"
    (Path(a.out) / name).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out["parameter_snapshot"]["sha256"])


if __name__ == "__main__":
    main()
