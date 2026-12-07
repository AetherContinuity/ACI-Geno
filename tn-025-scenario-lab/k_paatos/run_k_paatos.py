"""K-PÄÄTÖS v0.2 -ajo (ennakkokirjaus #50, poikkeama 1 #53).

Seulontamalli rakennevuodelle (rekisteri: structural_year). Kaikki luvut
resolverista; puuttuva arvo on None ja tulos raportoidaan osasummana.

Rajaukset (myös tulostiedostossa): ei sähkön hintaa eikä muuttuvia kuluja
(mittari 1 vain pääomaosa); kysyntä mallinnettu 2024-kalibroinnista; lämmön
ajojärjestys kiinteä ansiojärjestys, ei markkinaohjaus; VolagHyn lämpö tasainen
profiili; hanketilojen kuormat nimellisinä.

Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/run_k_paatos.py --out k_paatos/tulokset
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB / "parametrit"))
sys.path.insert(0, str(LAB / "malli"))
from resolveri import Registry  # noqa: E402
from core.types import HourlyInput, TimeStep  # noqa: E402
from demand.temperature_demand import calibrate_demand, calculate_demand  # noqa: E402

STRATEGIES = ("P1", "P2", "P3", "P4", "P4b", "P5a", "P5b", "P6")
ORIGINAL = ("P1", "P2", "P3", "P4", "P5a", "P5b", "P6")
SMR_STATES = ("ajallaan", "myohassa", "ei")
HEAT_RECOVERY = (0.0, "low", "high")  # Mustakorven hukkalämpöosuus


def read_weather(path: Path) -> tuple[list[HourlyInput], int]:
    rows = list(csv.DictReader(path.open(encoding="utf-8-sig")))
    data = {datetime.fromisoformat(r["aika_utc"].replace("Z", "+00:00")): float(r["lampotila_c"]) for r in rows}
    t0, t1 = min(data), max(data)
    out, filled, t = [], 0, t0
    while t <= t1:
        if t not in data:  # lineaarinen täyttö lyhyisiin aukkoihin
            a = max(k for k in data if k < t)
            b = min(k for k in data if k > t)
            if (b - a) > timedelta(hours=7):
                raise ValueError(f"aukko liian pitkä {a}..{b}")
            data[t] = data[a] + (data[b] - data[a]) * ((t - a) / (b - a))
            filled += 1
        out.append(HourlyInput(step=TimeStep(start_utc=t, duration_h=1.0), temperature_c=data[t], electricity_price_eur_mwh=None))
        t += timedelta(hours=1)
    return out, filled


def peak_matched_base(reg: Registry, cal_inputs, balance=17.0) -> float:
    """Perusteho, jolla vuosienergia ja ilmoitettu huipputeho täsmäävät (v0.2)."""
    dd = [max(0.0, balance - x.temperature_c) for x in cal_inputs]
    s, n, m = sum(dd), len(dd), max(dd)
    e, peak = reg.get("heat_demand_2024_mwh"), reg.get("haapaniemi_peak_heat_mw")
    c = (e - peak * n) / (s - m * n)
    return peak - c * m


def demand_series(reg: Registry, cal_inputs, inputs, heat_base_mw: float):
    cal = calibrate_demand(cal_inputs, heat_annual_mwh=reg.get("heat_demand_2024_mwh"), heat_base_mw=heat_base_mw,
                           electricity_annual_mwh=reg.get("electricity_demand_2024_mwh"),
                           electricity_temperature_share=0.30, balance_temperature_c=17.0)
    pts = []
    for x in inputs:
        dd = max(0.0, cal.balance_temperature_c - x.temperature_c)
        pts.append((x.step.start_utc, cal.heat_base_mwth + cal.heat_coefficient_mwth_per_c * dd,
                    cal.electricity_base_mw + cal.electricity_coefficient_mw_per_c * dd))
    return pts, cal


STRATEGIES_V04 = ("P0", "P1a", "P1b", "P1c", "P2-150", "P2-50", "P3-150", "P3-50", "P4", "P4b", "P5a", "P5b",
                  "P6", "P6o", "P6c", "P7", "P7s-150", "P7s-50")
# v0.3-joukko laajennetun joukon tunnuksin (poikkeama 3 § 7)
ORIGINAL_V04 = {"P1": "P1a", "P2": "P2-150", "P3": "P3-150", "P4": "P4", "P4b": "P4b", "P5a": "P5a", "P5b": "P5b", "P6": "P6"}
WOOD_BOILER = ("P1c", "P6c", "P7", "P7s")
ENGINES = ("P4", "P6", "P6o", "P6c", "P7", "P7s")
PTX = ("P4", "P7", "P7s")
SMR_BASES = ("P2", "P3", "P5a", "P5b", "P7s")


def base_of(strategy: str) -> str:
    return strategy.split("-")[0]


def smr_modules(reg: Registry, strategy: str) -> int:
    size = strategy.split("-")[1] if "-" in strategy else None
    if size == "50":
        return 1
    return int(reg.get("smr_max_mwth") // reg.get("ldr50_unit_mwth"))


def units(reg: Registry, strategy: str, state: dict) -> dict:
    """Lämpöyksiköt rakennevuonna (MWth, MWe, tyyppi). Hyväksyy v0.3- ja v0.4-tunnukset."""
    yr = reg.get("structural_year")
    b = base_of(strategy)
    u = {}
    if reg.get("hp3_continues"):
        u["HP3"] = dict(th=reg.get("hp3_rated_heat_mwth"), el=reg.get("hp3_rated_electric_mw"), kind="chp")
    if b in ("P1", "P1a", "P1b"):
        u["HP2"] = dict(th=reg.get("hp2_rated_heat_mwth"), el=reg.get("hp2_rated_electric_mw"), kind="chp")
    if b in WOOD_BOILER:
        u["Hakekattila"] = dict(th=reg.get("p1c_hob_mwth"), el=0.0, kind="hob", fuel_per_th=1.0 / reg.get("biomass_hob_eff"))
    smr_year = {"ajallaan": reg.get("smr_target_year"), "myohassa": reg.get("smr_late_year"), "ei": None}[state["smr"]]
    if b in SMR_BASES and smr_year is not None and smr_year <= yr:
        for i in range(smr_modules(reg, strategy)):
            u[f"SMR{i+1}"] = dict(th=reg.get("ldr50_unit_mwth"), el=0.0, kind="smr")
    if state["volaghy"]:
        u["VolagHy"] = dict(th=reg.get("volaghy_heat_mwh") / 8760.0, el=0.0, kind="ext")
    if state["mustakorpi"] and state["recovery"] != 0.0:
        u["Mustakorpi"] = dict(th=reg.get("mustakorpi_load_mw") * reg.get("mustakorpi_heat_recovery_share", state["recovery"]),
                               el=0.0, kind="ext_season")
    if b in ENGINES or (b == "P4b" and state["volaghy"]):
        ue = reg.get("engine_unit_mwe")
        oil = b == "P6o"
        el_eff = reg.get("df_oil_el_eff") if oil else reg.get("engine_el_eff")
        for i in range(int(reg.get("engine_count"))):
            u[f"M{i+1}"] = dict(th=ue / el_eff * reg.get("engine_heat_eff"), el=ue, kind="engine",
                                fuel_per_th=1.0 / reg.get("engine_heat_eff"), fuel="oil" if oil else "meoh" if b == "P4b" else "gas",
                                el_eff=el_eff)
    if b in PTX:
        u["PtX"] = dict(th=0.0, el=-reg.get("satama_electrolysis_mw"), kind="ptx")
    u["Sähkökattila"] = dict(th=reg.get("electric_boiler_mw"), el=-reg.get("electric_boiler_mw"), kind="eboiler")
    u["Varakattilat"] = dict(th=reg.get("reserve_boilers_mwth"), el=0.0, kind="reserve")
    return u


ORDER = ("smr", "ext", "ext_season", "chp", "hob", "engine", "eboiler", "reserve")


def dispatch(u: dict, demand: float, month: int, season: set, engine_fuel: float, exclude: set = frozenset(),
             engines_first: bool = False):
    """Ansiojärjestys; palauttaa (toimitettu lämpö yksiköittäin, vaje, käytetty polttoaine MWh)."""
    rest, out, fuel = demand, {}, 0.0
    order = ORDER if not engines_first else ("smr", "ext", "ext_season", "engine", "chp", "hob", "eboiler", "reserve")
    for kind in order:
        for name, x in u.items():
            if x["kind"] != kind or name in exclude:
                continue
            if kind == "ext_season" and month not in season:
                continue
            cap = x["th"]
            if kind == "engine":
                cap = min(cap, engine_fuel / x["fuel_per_th"])
            q = max(0.0, min(cap, rest))
            out[name] = q
            rest -= q
            if kind == "engine" and q > 0:
                f = q * x["fuel_per_th"]
                engine_fuel -= f
                fuel += f
    return out, max(0.0, rest), fuel


ORDER_M2_V05_TAIL = ("hob", "reserve", "eboiler")


def dispatch_m2_v05(u: dict, demand: float, month: int, season: set, run: bool):
    """Poikkeama 4: mittarin 2 ikkuna. Moottorit ajavat polttoainetunneilla täydellä teholla sähkön takia;
    niiden lämpö syrjäyttää vain ei-CHP-yksiköitä, ylijäämä hukataan. Sähkökattila viimeisenä.
    Palauttaa (toimitettu lämpö yksiköittäin, vaje, hukattu lämpö, polttoaine)."""
    rest, out = demand, {}
    for kind in ("smr", "ext", "ext_season", "chp"):
        for name, x in u.items():
            if x["kind"] != kind or (kind == "ext_season" and month not in season):
                continue
            q = max(0.0, min(x["th"], rest))
            out[name] = q
            rest -= q
    dumped = fuel = 0.0
    if run:
        for name, x in u.items():
            if x["kind"] == "engine":
                out[name] = x["th"]  # täysi sähköteho; lämpö kirjataan tuotetuksi
                fuel += x["th"] * x["fuel_per_th"]
                take = min(x["th"], max(0.0, rest))
                dumped += x["th"] - take
                rest -= take
    for kind in ORDER_M2_V05_TAIL:
        for name, x in u.items():
            if x["kind"] != kind:
                continue
            q = max(0.0, min(x["th"], rest))
            out[name] = q
            rest -= q
    return out, max(0.0, rest), dumped, fuel


def run(reg: Registry, weather: dict, strategies=STRATEGIES) -> dict:
    season = {int(m) for m in reg.get("mustakorpi_heat_months").split(",")}
    states = []
    for m, v, s, rec in itertools.product((True, False), (True, False), SMR_STATES, HEAT_RECOVERY):
        if not m and rec != 0.0:
            continue
        states.append(dict(mustakorpi=m, volaghy=v, smr=s, recovery=rec))
    res = {}
    for wname, pts in weather.items():
        heat = [h for _, h, _ in pts]
        order = sorted(range(len(pts)), key=lambda i: -heat[i])
        W = int(reg.get("stress_window_h"))
        # kylmin yhtenäinen ikkuna lämmön kysynnän mukaan
        best, start = -1, 0
        acc = sum(heat[:W])
        for i in range(len(pts) - W + 1):
            if i:
                acc += heat[i + W - 1] - heat[i - 1]
            if acc > best:
                best, start = acc, i
        win = range(start, start + W)
        for st in states:
            sk = f"M{int(st['mustakorpi'])}-V{int(st['volaghy'])}-R{st['smr']}-h{st['recovery']}"
            for p in strategies:
                u = units(reg, p, st)
                fuel = reg.get("satama_storage_mwh") if any(x["kind"] == "engine" for x in u.values()) else 0.0
                # M2: kylmin ikkuna; moottorit CHP:n jälkeen (eivät syrjäytä CHP-sähköä), ennen sähkökattilaa; polttoaine ei täydenny
                imp_peak, imp_sum, chp_el_min = 0.0, 0.0, 1e9
                deficit_win = 0.0
                # v0.2: polttoaine kohdistetaan tunneille, joilla tuonti ilman moottoreita on suurin
                eng = [n for n in u if u[n]["kind"] == "engine"]
                base_imp = {}
                for i in win:
                    t, h, e = pts[i]
                    d0, _, _ = dispatch(u, h, t.month, season, 0.0)
                    g0 = sum(u[n]["el"] * (q / u[n]["th"]) for n, q in d0.items() if u[n]["kind"] == "chp" and u[n]["th"])
                    base_imp[i] = e - g0 + d0.get("Sähkökattila", 0.0)
                run_hours, left = set(), fuel
                full_fuel = sum(u[n]["th"] * u[n]["fuel_per_th"] for n in eng)
                for i in sorted(win, key=lambda j: -base_imp[j]):
                    if not eng or left < full_fuel:
                        break
                    run_hours.add(i)
                    left -= full_fuel
                for i in win:
                    t, h, e = pts[i]
                    d, gap, used = dispatch(u, h, t.month, season, full_fuel if i in run_hours else 0.0)
                    gen = sum(u[n]["el"] * (q / u[n]["th"]) for n, q in d.items()
                              if u[n]["kind"] in ("chp", "engine") and u[n]["th"])
                    boiler = d.get("Sähkökattila", 0.0)
                    load = e + (reg.get("mustakorpi_load_mw") if st["mustakorpi"] else 0) + \
                        (reg.get("volaghy_load_mw") if st["volaghy"] else 0) + boiler
                    imp = load - gen
                    imp_peak = max(imp_peak, imp)
                    imp_sum += imp
                    chp_el_min = min(chp_el_min, gen)
                    deficit_win += gap
                # Poikkeama 4 (v0.5): sama ikkuna, sama polttoaine, moottorit sähkön takia, sähkökattila viimeisenä.
                def m2_import(d, st_=st, e_=None):
                    g = sum(u[n]["el"] * (q / u[n]["th"]) for n, q in d.items()
                            if u[n]["kind"] in ("chp", "engine") and u[n]["th"])
                    load = e_ + (reg.get("mustakorpi_load_mw") if st_["mustakorpi"] else 0) + \
                        (reg.get("volaghy_load_mw") if st_["volaghy"] else 0) + d.get("Sähkökattila", 0.0)
                    return load - g
                base5 = {}
                for i in win:
                    t, h, e = pts[i]
                    d0, _, _, _ = dispatch_m2_v05(u, h, t.month, season, False)
                    base5[i] = m2_import(d0, e_=e)
                run5, left5 = set(), fuel
                for i in sorted(win, key=lambda j: -base5[j]):
                    if not eng or left5 < full_fuel:
                        break
                    run5.add(i)
                    left5 -= full_fuel
                v05 = dict(import_peak=0.0, import_sum=0.0, deficit=0.0, dumped=0.0, dump_peak=0.0, engine_hours=len(run5))
                for i in win:
                    t, h, e = pts[i]
                    d, gap, dumped, _ = dispatch_m2_v05(u, h, t.month, season, i in run5)
                    imp5 = m2_import(d, e_=e)
                    v05["import_peak"] = max(v05["import_peak"], imp5)
                    v05["import_sum"] += imp5
                    v05["deficit"] += gap
                    v05["dumped"] += dumped
                    v05["dump_peak"] = max(v05["dump_peak"], dumped)
                # M3: N-1 koko vuosi; suurin yksikkö pois (SMR-paikka yhtenä yksikkönä erikseen)
                big = max((n for n in u if u[n]["kind"] in ("chp", "hob", "smr", "ext", "engine")), key=lambda n: u[n]["th"], default=None)
                smr_site = {n for n in u if u[n]["kind"] == "smr"}
                n1 = n1_site = n1_nores = base_nores = 0.0
                for t, h, _ in pts:
                    n1 += dispatch(u, h, t.month, season, 1e12, exclude={big} if big else set())[1]
                    if smr_site:
                        n1_site += dispatch(u, h, t.month, season, 1e12, exclude=smr_site)[1]
                    n1_nores += dispatch(u, h, t.month, season, 1e12, exclude=({big} if big else set()) | {"Varakattilat"})[1]
                    base_nores += dispatch(u, h, t.month, season, 1e12, exclude={"Varakattilat"})[1]
                # H3 ja keskittymä: koko vuosi, kaksi etusijajärjestystä kesällä
                summer = [(t, h) for t, h, _ in pts if t.month in (6, 7, 8)]
                smr_th = sum(x["th"] for x in u.values() if x["kind"] == "smr")
                ext_th = u["VolagHy"]["th"] if "VolagHy" in u else 0.0
                smr_avail = smr_th * len(summer)
                unabs_smr_first = sum(max(0.0, smr_th - h) for _, h in summer)
                unabs_ext_first = sum(min(smr_th, max(0.0, smr_th + ext_th - h)) for _, h in summer)
                annual = [dispatch(u, h, t.month, season, 1e12) for t, h, _ in pts]
                tot = sum(h for _, h, _ in pts)
                sors = sum(sum(q for n, q in d.items() if u[n]["kind"] == "smr" or n == "VolagHy") for d, _, _ in annual)
                smr_abs = sum(sum(q for n, q in d.items() if u[n]["kind"] == "smr") for d, _, _ in annual)
                volaghy_abs = sum(d.get("VolagHy", 0.0) for d, _, _ in annual)
                # SMR toisena (VolagHy etusijalla): SMR saa vain VolagHyn jälkeen jäävän kysynnän
                smr_abs_v_first = sum(min(smr_th, max(0.0, h - ext_th)) for _, h, _ in pts)
                hp3_hours = sum(1 for d, _, _ in annual if d.get("HP3", 0) > 0)
                summer_hp3 = sum(1 for (d, _, _), (t, _, _) in zip(annual, pts) if t.month in (6, 7, 8) and d.get("HP3", 0) > 0)
                res.setdefault(wname, {}).setdefault(sk, {})[p] = dict(
                    available=not (p == "P4b" and not st["volaghy"]),
                    units={n: round(x["th"], 2) for n, x in u.items()},
                    m2_dispatchable_el_mw=round(sum(x["el"] for x in u.values() if x["kind"] in ("chp", "engine")), 2),
                    m2_import_peak_mw=round(imp_peak, 1), m2_import_mean_mw=round(imp_sum / W, 1),
                    m2_heat_deficit_window_mwh=round(deficit_win, 1),
                    m2_v05=dict(import_peak_mw=round(v05["import_peak"], 1), import_mean_mw=round(v05["import_sum"] / W, 1),
                                heat_deficit_window_mwh=round(v05["deficit"], 1), dumped_heat_window_mwh=round(v05["dumped"], 1),
                                dump_peak_mw=round(v05["dump_peak"], 1), engine_run_hours=v05["engine_hours"]),
                    m3_n1_deficit_mwh=round(n1, 1), m3_n1_largest_unit=big,
                    m3_smr_site_loss_deficit_mwh=round(n1_site, 1) if smr_site else None,
                    m3_n1_without_reserve_boilers_mwh=round(n1_nores, 1),
                    heat_from_reserve_boilers_without_n1_mwh=round(base_nores, 1),
                    smr_annual_available_mwh=round(smr_th * len(pts), 0),
                    smr_annual_absorbed_share_smr_first=round(smr_abs / (smr_th * len(pts)), 3) if smr_th else None,
                    smr_annual_absorbed_share_volaghy_first=round(smr_abs_v_first / (smr_th * len(pts)), 3) if smr_th else None,
                    volaghy_heat_share_of_demand=round(volaghy_abs / tot, 3),
                    h3_smr_summer_available_mwh=round(smr_avail, 0),
                    h3_unabsorbed_share_smr_first=round(unabs_smr_first / smr_avail, 3) if smr_avail else None,
                    h3_unabsorbed_share_volaghy_first=round(unabs_ext_first / smr_avail, 3) if smr_avail else None,
                    sorsasalo_corridor_heat_share=round(sors / tot, 3),
                    hp3_operating_hours=hp3_hours, hp3_summer_operating_hours=summer_hp3,
                )
        res[wname]["_window"] = dict(start=pts[start][0].isoformat(), hours=W,
                                       mean_heat_mw=round(best / W, 1), peak_heat_mw=round(heat[order[0]], 1))
    return res


def capital(reg: Registry) -> dict:
    """Mittari 4: omistajan pääoma ja ostovelvoite, M€; None = puuttuu."""
    r, n = reg.get("discount_rate"), reg.get("smr_lifetime_y")
    ann = r / (1 - (1 + r) ** -n)
    mod_mwh = reg.get("ldr50_unit_mwh_per_y")
    n_mod = int(reg.get("smr_max_mwth") // reg.get("ldr50_unit_mwth"))
    smr_mwh = mod_mwh * n_mod  # take-or-pay koko tuotannolle
    lcoh = {v: reg.get("smr_foak_capex_eur", v) * ann / mod_mwh for v in ("low", "high")}  # FOAK yhden moduulin tuotannolle
    lcoh_series = {v: reg.get("smr_series_capex_eur", v) * ann / mod_mwh for v in ("low", "high")}
    pv = lambda price: price * smr_mwh / ann / 1e6  # noqa: E731  ostovelvoitteen nykyarvo, M€
    eng_kw = reg.get("engine_unit_mwe") * reg.get("engine_count") * 1000
    eng = {v: reg.get("engine_capex_eur_per_kwe", v) * eng_kw / 1e6 for v in ("low", "high")}
    ely = {v: reg.get("electrolysis_capex_eur_per_kw", v) * reg.get("satama_electrolysis_mw") * 1000 / 1e6 for v in ("low", "high")}
    ch4_kw = reg.get("satama_methanation_kg_ch4_h") * 13.89  # kW CH4 (LHV 13,89 kWh/kg)
    meth = {v: reg.get("methanation_capex_eur_per_kw_ch4", v) * ch4_kw / 1e6 for v in ("low", "high")}
    cc = {v: reg.get("co2_capture_capex_eur", v) / 1e6 for v in ("low", "high")}
    tank_m3 = reg.get("satama_storage_mwh") / 13.89 / 0.45 / 0.85  # LNG 0,45 t/m3, 85 % käyttöosuus
    lng = {v: reg.get("lng_tank_capex_eur_per_m3", v) * tank_m3 / 1e6 for v in ("low", "high")}
    meoh = reg.get("methanol_tank_capex_eur_per_gwh") * reg.get("satama_storage_mwh") / 1000 / 1e6
    rng = lambda *parts: [round(sum(p["low"] for p in parts), 1), round(sum(p["high"] for p in parts), 1)]  # noqa: E731
    hp2 = reg.optional("hp2_modernisation_capex_eur")
    return {
        "annuity_factor": round(ann, 5), "smr_mwh_per_y": round(smr_mwh),
        "haas_price_floor_eur_mwh": {"foak": {k: round(v, 1) for k, v in lcoh.items()},
                                      "series_3x": {k: round(v, 1) for k, v in lcoh_series.items()}},
        "P1": {"capital_meur": hp2, "breakeven_vs_P2_meur": [reg.get("smr_foak_capex_eur", "low") / 1e6, reg.get("smr_foak_capex_eur", "high") / 1e6],
               "note": "P1 on M4:llä P2:ta parempi, jos modernisointi alittaa P2:n pääoman"},
        "P2": {"capital_meur": [reg.get("smr_foak_capex_eur", "low") / 1e6, reg.get("smr_foak_capex_eur", "high") / 1e6],
               "note": "FOAK ensimmäinen laitos; laajuus (reaktoreita) varmentamatta; tilassa 'ei' kehityskulut ?"},
        "P3": {"capital_meur": 0.0, "obligation_pv_meur_floor": [round(pv(lcoh_series["low"])), round(pv(lcoh["high"]))],
               "note": "alaraja = myyjän pääomakustannus; käyttö, polttoaine ja kate päälle"},
        "P4": {"capital_meur_partial": rng(eng, ely, meth, cc, lng),
               "parts_meur": {"moottorit": rng(eng), "elektrolyysi": rng(ely), "metanointi": rng(meth),
                              "co2_talteenotto": rng(cc), "lng_sailio": rng(lng)},
               "missing": ["nesteytyslaitos (lng_liquefaction_capex_eur ?)", "H2-puskuri", "pinon vaihto", "liitynnät"]},
        "P4b": {"capital_meur_partial": [round(eng["low"] + meoh, 1), round(eng["high"] + meoh, 1)],
                "parts_meur": {"moottorit": rng(eng), "metanolisailio": round(meoh, 2)},
                "missing": ["metanolin hinta ?", "moottoreiden metanolikelpoisuus"]},
        "P5a": {"capital_meur": 0.0, "obligation_pv_meur_floor": [round(pv(lcoh_series["low"])), round(pv(lcoh["high"]))],
                "note": "take-or-pay kuten P3"},
        "P5b": {"capital_meur": 0.0, "obligation_pv_meur_floor": [0, 0],
                "note": "joustava osto; varakapasiteetti = olemassa olevat kattilat (oletus, ei lisäpääomaa)"},
        "P6": {"capital_meur_partial": rng(eng, lng), "parts_meur": {"moottorit": rng(eng), "lng_sailio": rng(lng)},
               "missing": ["vastaanotto ja höyrystys", "polttoaineen ensitäyttö"]},
    }


def h1(reg: Registry) -> dict:
    eol = reg.get("hp2_end_of_life_year")
    combos = []
    for lead in range(int(reg.get("hp2_modernisation_lead_time_sweep_y", "low")), int(reg.get("hp2_modernisation_lead_time_sweep_y", "high")) + 1):
        for lic in range(int(reg.get("smr_construction_licence_year_sweep", "low")), int(reg.get("smr_construction_licence_year_sweep", "high")) + 1):
            lock = eol - lead
            combos.append(dict(lead_y=lead, licence_year=lic, p1_lock_year=lock, conflict=lock < lic))
    share = sum(c["conflict"] for c in combos) / len(combos)
    thr = {lic: min((c["lead_y"] for c in combos if c["licence_year"] == lic and c["conflict"]), default=None)
           for lic in sorted({c["licence_year"] for c in combos})}
    return dict(combos=combos, conflict_share=round(share, 3), verdict="vahvistuu" if share > 0.5 else "kumoutuu",
                threshold_lead_by_licence_year=thr,
                rule="konflikti, jos HP2:n poistumisvuosi − läpimenoaika < lupavuosi")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    reg = Registry()
    root = LAB.parent
    cal_inputs, _ = read_weather(root / "tieto/syotteet/kuopio-savilahti-fmi-2024.csv")
    win_inputs, filled = read_weather(LAB / "tieto/syotteet/kuopio-savilahti-fmi-talvi-2025-26.csv")
    base = peak_matched_base(reg, cal_inputs)
    p24, cal = demand_series(reg, cal_inputs, cal_inputs, base)
    p25, _ = demand_series(reg, cal_inputs, win_inputs, base)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    result = dict(
        experiment="K-PÄÄTÖS v0.2",
        changes_from_v01=["kysynnän perusteho sovitettu ilmoitettuun 300 MW huippuun (v0.1: kiinteä 35 MW, huippu 375 MW)",
                          "moottoreiden polttoaine kohdistetaan suurimman tuonnin tunneille (v0.1: ikkunan alusta)",
                          "moottorit ajojärjestyksessä CHP:n jälkeen ja ennen sähkökattilaa (v0.1: ennen CHP:tä, jolloin ne syrjäyttivät HP3:n sähköä)",
                          "P4/P4b/P6 pääomat Mission 010 -lähteistä"], preregistration=["K-PAATOS-ennakkokirjaus-v0.1.md", "K-PAATOS-poikkeama-1.md"],
        weather={"2024": "FMI Savilahti 2024 (8784 h)", "talvi-2025-26": f"FMI Savilahti 1.10.2025–30.4.2026, {filled} h interpoloitu"},
        demand_calibration=dict(heat_coef_mwth_per_c=round(cal.heat_coefficient_mwth_per_c, 3), heat_base_mw=round(cal.heat_base_mwth, 2)),
        limitations=["ei sähkön hintaa eikä muuttuvia kuluja: mittari 1 vain pääomaosa (M4:n kautta)",
                     "kysyntä mallinnettu 2024-kalibroinnista ja 300 MW huipusta, ei mitattu tuntisarja", "lämmön ajojärjestys kiinteä ansiojärjestys",
                     "VolagHyn lämpö tasainen 73 MW; hankkeiden sähkökuormat nimellisinä", "lämpövarasto ja verkostopuskuri pois",
                     "talvi 2025–26 kattaa vain loka–huhtikuun: H3 ja vuositason luvut vain 2024-säällä"],
        h1=h1(reg), physics=run(reg, {"2024": p24, "talvi-2025-26": p25}), capital=capital(reg),
    )
    result["parameter_snapshot"] = reg.snapshot()
    (out / "k-paatos-v0.2.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"h1": {k: result["h1"][k] for k in ("conflict_share", "verdict")},
                      "snapshot": result["parameter_snapshot"]["sha256"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
