"""Lämpövaraston kokoiterointi, Kuopio 2024: käyttökulun säästö vs. annuiteetti.

Käyttö: python3 run_buffer_size_2024.py <tulos.json> [--sizes GWh ...] [--smr MW ...] [--loss-per-h ...]

Jokainen koko ajetaan kuten run_buffer_2024.py (hintaohjaus, kausitavoite, tasapainotila) säädöstermien kanssa.
Vuosikäyttökulu = CHP-polttoaine + lämpökeskusten öljy (polttoaine / hyötysuhde × (öljyn hinta + EUA × päästökerroin))
+ sähkökattilan sähkö (spot + vero + verkkomaksu) − CHP-sähkön arvo spot-hinnalla.
Säästö lasketaan nykyisestä 0,8 GWh:n akusta, jolle ei lasketa investointia. Lisäkapasiteetin investointi on
(koko − 0,8 GWh) × cavern_tes_capex_eur_per_gwh (low = vanha luola, high = uusi louhinta), annuiteetti
discount_rate (low/base/high) ja cavern_tes_lifetime_y. Varaston käyttö- ja kunnossapitokulu puuttuu.
Kaikki luvut parametrirekisteristä; tulokseen tallennetaan rekisterien snapshot.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

from demand.temperature_demand import calibrate_demand, calculate_demand
from run_buffer_2024 import FMI, SPOT, read_spot
from s1_annual_buffer import run_annual_s1_buffer
from test_s1_annual_integration import read_fmi_inputs

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "../parametrit"))
from resolveri import Registry  # noqa: E402
from saantely import Saantely  # noqa: E402

BASE_GWH = 0.8  # Haapaniemen nykyinen akku 800 MWh


def annuity(rate: float, years: float) -> float:
    return rate / (1 - (1 + rate) ** -years)


def steady_run(year, prices, cap, smr, loss, adder, chp_fuel, charge_mw, discharge_mw, boiler_mw, reserve,
               eb_rule="percentile"):
    opening = cap / 2
    for rounds in range(1, 9):
        s = run_annual_s1_buffer(
            year, storage_energy_capacity_mwhth=cap, opening_storage_mwhth=opening,
            storage_charge_power_mwth=charge_mw, storage_discharge_power_mwth=discharge_mw,
            storage_standing_loss_per_h=loss, storage_reserve_mwhth=cap * reserve,
            smr_offer_mwth=smr, displace_heat_centres_from_storage=True,
            electricity_price_eur_mwh=prices, electric_boiler_mwth=boiler_mw, seasonal_target=True,
            chp_fuel_eur_mwh=chp_fuel, spring_drain_month=5 if smr > 0 else None,
            electric_boiler_adder_eur_mwh=adder, electric_boiler_rule=eb_rule)
        if abs(s.storage_final_soc_mwhth - opening) <= 0.005 * cap:
            return s, rounds, True
        opening = s.storage_final_soc_mwhth
    return s, rounds, False


def main() -> None:
    a = argparse.ArgumentParser()
    a.add_argument("output")
    a.add_argument("--sizes", type=float, nargs="+",
                   default=[0.8, 1.5, 2.5, 4, 6, 8, 10, 12.5, 15, 20, 25, 30])
    a.add_argument("--smr", type=float, nargs="+", default=[0.0, 95.0])
    a.add_argument("--loss-per-h", type=float, nargs="+", default=[1e-5, 5e-5])
    a.add_argument("--charge-mw", type=float, default=120.0)
    a.add_argument("--discharge-mw", type=float, default=200.0)
    a.add_argument("--boiler-mw", type=float, default=60.0)
    a.add_argument("--reserve-fraction", type=float, default=0.25)
    a.add_argument("--eb-rule", choices=("percentile", "cost"), default="percentile",
                   help="sähkökattilan ohjaus (cost = spot + vero/verkko vs CHP-lämmön rajakustannus)")
    args = a.parse_args()

    reg, sa = Registry(), Saantely()
    inputs = read_fmi_inputs(FMI)
    year = calculate_demand(inputs, calibrate_demand(inputs))
    prices = read_spot(SPOT, year)
    adder = sa.sahkokattila_lisa([p.step.start_utc for p in year],
                                 verkko_talviarkipaiva_eur_mwh=reg.get("grid_energy_fee_eur_mwh", "high"),
                                 verkko_muu_eur_mwh=reg.get("grid_energy_fee_eur_mwh", "low"))
    chp_fuel = sa.chp_polttoaine(reg.get("woodchip_eur_mwh_2024"))
    eua = reg.get("eua_eur_t_2024")
    oil_per_heat = (reg.get("lfo_eur_mwh_2024") + eua * reg.get("lfo_co2_t_per_mwh")) / reg.get("reserve_boiler_eff")
    capex = {v: reg.get("cavern_tes_capex_eur_per_gwh", v) for v in ("low", "high")}
    life = reg.get("cavern_tes_lifetime_y")
    rates = {v: reg.get("discount_rate", v) for v in ("low", "base", "high")}

    def opex(s) -> float:
        return (s.chp_fuel_cost_eur + s.heat_centres_heat_mwhth * oil_per_heat + s.electric_boiler_cost_eur
                + s.electric_boiler_adder_cost_eur - s.chp_electricity_value_eur)

    series = {}
    for smr in args.smr:
        for loss in args.loss_per_h:
            rows = []
            for gwh in sorted(set(args.sizes) | {BASE_GWH}):
                s, rounds, ok = steady_run(year, prices, gwh * 1000, smr, loss, adder, chp_fuel,
                                           args.charge_mw, args.discharge_mw, args.boiler_mw, args.reserve_fraction,
                                           args.eb_rule)
                rows.append(dict(gwh=gwh, opex_eur=opex(s), rounds=rounds, converged=ok,
                                 unmet_mwhth=s.unmet_heat_mwhth, heat_centres_mwhth=s.heat_centres_heat_mwhth,
                                 storage_loss_mwhth=s.storage_loss_mwhth, smr_rejected_mwhth=s.smr_rejected_mwhth,
                                 chp_fuel_cost_eur=s.chp_fuel_cost_eur, chp_electricity_value_eur=s.chp_electricity_value_eur,
                                 electric_boiler_cost_eur=s.electric_boiler_cost_eur + s.electric_boiler_adder_cost_eur,
                                 electric_boiler_heat_mwhth=s.electric_boiler_heat_mwhth))
            base = next(r for r in rows if r["gwh"] == BASE_GWH)["opex_eur"]
            for r in rows:
                r["saving_eur"] = base - r["opex_eur"]
                extra = max(0.0, r["gwh"] - BASE_GWH)
                r["net_eur"] = {f"{c}_{q}": r["saving_eur"] - extra * capex[c] * annuity(rates[q], life)
                                for c in capex for q in rates}
            best = {k: max(rows, key=lambda r: r["net_eur"][k])["gwh"] for k in rows[0]["net_eur"]}
            series[f"smr{smr:g}_loss{loss:g}"] = dict(smr_mw=smr, loss_per_h=loss, rows=rows, best_gwh=best)

    used = reg.snapshot()
    report = dict(inputs=dict(fmi=FMI.name, spot=SPOT.name), parameters=vars(args),
                  oil_eur_per_mwh_heat=oil_per_heat, chp_fuel_eur_mwh=chp_fuel,
                  annuity=dict(life_y=life, rates=rates, capex_eur_per_gwh=capex),
                  rekisteri=used, saantely=sa.tila(date(2024, 12, 31)), series=series)
    Path(args.output).write_text(json.dumps(report, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
