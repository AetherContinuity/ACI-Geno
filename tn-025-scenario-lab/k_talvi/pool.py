"""K-TALVI v0.2: yhteisvarastomalli havaitulle tuontijaksolle (ennakkokirjaus v0.2).

Lähtötiedot: S2-ajajan ikkunaledgerit ilman tuontirajaa
(tulokset/k-talvi-v0.2-s2-ikkunat.json): tunnin hinta, sähkö- ja lämpökuorma,
tuonti ilman Satamaa (kapasiteetti 0) ja oman CH4:n varasto jakson alussa.

Ikkunamalli (ei S2:n hour-funktio): moottorit 8 × 18,434 MW käyvät, kun
tuntihinta >= 100 €/MWh (S2:n aktivointihinta) ja polttoainetta on. Ilman
tuontirajaa S2:ssa ei ole hätätilaa, joten varanto-ohjaus käyttää omaa CH4:ää
vain 50 %:n varantotavoitteen yläpuolelta (S2: storage.reserve_mwh = 0,5 ×
kapasiteetti). Ostettu LNG ja olemassa oleva öljy eivät kuulu tavoitteeseen.
Oman CH4:n tuotanto ikkunan aikana otetaan S2-ledgeristä (varaston muutos +
moottoreiden polttoaine); T4-haussa 50 GWh:n tuotantoprofiili. Käyttöjärjestys: oma CH4, ostettu LNG, öljy (vain DF). Minimikuormaa ja
käynnistysrajoja ei mallinneta.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB / "parametrit"))
from resolveri import Registry  # noqa: E402

PRICE_GATE = 100.0


def simulate(reg, window, baseline_imp, *, own_cap, own_open, policy, engine, trucks_per_day, oil_mwh, lng_premium, production=None):
    units = int(reg.get("engine_fleet_units_ktalvi"))
    pmax = units * reg.get("engine_unit_mwe")
    eff_gas = reg.get("engine_el_eff") if engine == "SG" else reg.get("df_gas_el_eff")
    eff_oil = reg.get("df_oil_el_eff")
    reserve = 0.5 * own_cap if policy == "reserve" else 0.0
    delivery = trucks_per_day * reg.get("lng_truck_mwh") / 24.0
    own, lng, oil = own_open, 0.0, (oil_mwh if engine == "DF" else 0.0)
    used = dict(own=0.0, lng=0.0, oil=0.0)
    el_total = hours_run = hours_full = 0
    imp_with = []
    value = 0.0
    for i, (w, b) in enumerate(zip(window, baseline_imp)):
        lng += delivery
        if production:
            own = min(own_cap, own + production[i])
        e = 0.0
        if w["spot"] >= PRICE_GATE:
            need = pmax
            for src in ("own", "lng", "oil"):
                if need <= 1e-9:
                    break
                eff = eff_oil if src == "oil" else eff_gas
                avail = max(0.0, own - reserve) if src == "own" else lng if src == "lng" else oil
                f = min(avail, need / eff)
                if src == "own":
                    own -= f
                elif src == "lng":
                    lng -= f
                else:
                    oil -= f
                used[src] += f
                e += f * eff
                need -= f * eff
        el_total += e
        hours_run += e > 1e-6
        hours_full += e >= pmax - 1e-6
        imp_with.append(b - e)
        value += e * w["spot"]
    year = 2025
    gas = reg.get(f"natural_gas_eur_mwh_{year}") + lng_premium + reg.get("gas_chp_tax_eur_mwh")
    eua = reg.get(f"eua_eur_t_{year}") * 0.2016
    cost = used["lng"] * (gas + eua) + used["oil"] * reg.get(f"lfo_eur_mwh_{year}") + el_total * reg.get("engine_vom_eur_per_mwh_el")
    return dict(engine_mwh=round(el_total), hours_running=hours_run, hours_full=hours_full,
                import_reduction_mwh=round(sum(baseline_imp) - sum(imp_with)),
                import_peak_reduction_mw=round(max(baseline_imp) - max(imp_with), 1),
                fuel_mwh={k: round(v) for k, v in used.items()}, oil_left_for_boilers_mwh=round(oil),
                own_ch4_left_mwh=round(own),
                cost_eur=round(cost), electricity_value_eur=round(value), net_eur=round(cost - value),
                note_own_ch4_cost="oma CH4 ei hinnoiteltu (PtX-kustannus K-PÄÄTÖKSESSÄ)")


def main():
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("--ledgers", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    reg = Registry()
    led = json.load(open(a.ledgers))
    cases = {(c["policy"], int(c["capacity_mwh"])): c for c in led["cases"]}
    base = next(c for (p, cap), c in cases.items() if cap == 0 and p == "price")
    window = base["window"]
    baseline_imp = [w["imp"] for w in window]
    hours = len(window)
    gated = sum(1 for w in window if w["spot"] >= PRICE_GATE)
    sg_eff = reg.get("engine_el_eff")

    def production_of(case):
        """Oman CH4:n tuotanto ikkunassa S2-ledgeristä: varaston muutos + moottoreiden polttoaine."""
        out, prev = [], case["stress_opening_ch4"] or 0.0
        for w in case["window"]:
            out.append(max(0.0, w["ch4"] - prev + w["engine"] / sg_eff))
            prev = w["ch4"]
        return out
    rows = []
    for policy in ("price", "reserve"):
        for cap in (0, 15000, 50000):
            own_open = cases[(policy, cap)]["stress_opening_ch4"] or 0.0 if cap else 0.0
            for engine in ("SG", "DF"):
                for trucks in (0, 1, 3):
                    for oil in ((0, 5000, 10000, 20000) if engine == "DF" else (0,)):
                        for prem in (0.0, 20.0):
                            r = simulate(reg, window, baseline_imp, own_cap=cap, own_open=own_open, policy=policy, engine=engine,
                                         trucks_per_day=trucks, oil_mwh=oil, lng_premium=prem,
                                         production=production_of(cases[(policy, cap)]) if cap else None)
                            rows.append(dict(policy=policy, own_cap_mwh=cap, own_open_mwh=round(own_open), engine=engine,
                                             trucks_per_day=trucks, oil_mwh=oil, lng_premium=prem, **r))
    # T3: suoraan S2-ajajasta (SG, ei täydennystä, 50 GWh)
    s2 = {p: round(sum(w["engine"] for w in cases[(p, 50000)]["window"])) for p in ("price", "reserve", "deficit", "predictive")}
    ratio = s2["reserve"] / s2["price"] if s2["price"] else None
    t3 = dict(engine_mwh_s2=s2, ratio_reserve_to_price=None if ratio is None else round(ratio, 3),
              verdict=None if ratio is None else "vahvistuu" if ratio >= 3 else "kumoutuu" if ratio < 1.5 else "ratkaisematon")
    # T4: pienin oma CH4-kapasiteetti, jolla moottorit käyvät >= 80 % tunneista (varanto-ohjaus, ei täydennystä)
    fill = (cases[("reserve", 50000)]["stress_opening_ch4"] or 0.0) / 50000
    target_h = 0.8 * hours

    prod50 = production_of(cases[("reserve", 50000)])

    def min_cap(engine, oil):
        for cap in range(0, 1_000_001, 1000):
            r = simulate(reg, window, baseline_imp, own_cap=cap, own_open=fill * cap, policy="reserve", engine=engine,
                         trucks_per_day=0, oil_mwh=oil, lng_premium=0.0, production=prod50)
            if r["hours_running"] >= target_h:
                return cap
        return None
    sg, df = min_cap("SG", 0), min_cap("DF", 10000)
    t4 = dict(hours_required=target_h, hours_price_gate_allows=gated, fill_fraction_at_start=round(fill, 3),
              min_own_cap_mwh_SG=sg, min_own_cap_mwh_DF_10GWh_oil=df,
              verdict=("ratkaisematon (80 % ei saavutettavissa)" if sg is None or df is None
                       else "vahvistuu" if df <= sg / 2 else "kumoutuu"))
    out = dict(experiment="K-TALVI v0.2", preregistration="K-TALVI-ennakkokirjaus-v0.2.md", s2_run=led["run_id"],
               window_hours=hours, hours_spot_ge_100=gated, baseline_import_mwh=round(sum(baseline_imp)),
               t3=t3, t4=t4, rows=rows, model=__doc__.strip(), parameter_snapshot=reg.snapshot())
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(dict(t3=t3, t4=t4, gated=gated), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
