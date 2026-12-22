"""Lämpövaraston kokosarja, Kuopio 2024 (s1_annual_buffer + hintaohjaus).

Käyttö: python3 run_buffer_2024.py <tulos.json> [--smr MW] [--sizes GWh ...]
Syötteet repossa: tieto/syotteet/kuopio-savilahti-fmi-2024.csv ja tn-025-scenario-lab/tieto/syotteet/spot-fi-2024.csv.
Alkutila = tasapainotila: vuosi ajetaan uudelleen edellisen ajon lopputilasta, kunnes alku- ja lopputila
eroavat alle 0,5 % kapasiteetista (enintään 8 kierrosta). Vuodenvaihteen täyttöaste raportoidaan erikseen.

--saantely lisää sähkökattilan sähköön veron ja jakeluverkon energiamaksun (parametrit/saantely.py) ja kirjaa
säädöstilan tulokseen. --luokka-i ja --nollaluokitus-pois ovat herkkyyskytkimiä. Ilman --saantely ajo on sama
kuin kokosarjassa 51022859045.
"""
from __future__ import annotations
import argparse, csv, json, sys
from datetime import date, datetime
from pathlib import Path
from demand.temperature_demand import calibrate_demand, calculate_demand
from s1_annual_buffer import WOODCHIP_EUR_MWH_2024, run_annual_s1_buffer
from test_s1_annual_integration import read_fmi_inputs

HERE = Path(__file__).resolve().parent
FMI = HERE / "../../tieto/syotteet/kuopio-savilahti-fmi-2024.csv"
SPOT = HERE / "../tieto/syotteet/spot-fi-2024.csv"
sys.path.insert(0, str(HERE / "../parametrit"))


def read_spot(path: Path, steps) -> list[float]:
    with path.open(encoding="utf-8") as h:
        rows = {datetime.fromisoformat(r["timestamp_utc"].replace("Z", "+00:00")): float(r["price_eur_mwh"])
                for r in csv.DictReader(h)}
    missing = [p.step.start_utc for p in steps if p.step.start_utc not in rows]
    if missing:
        raise ValueError(f"spot price missing for {len(missing)} intervals, first {missing[0]}")
    return [rows[p.step.start_utc] for p in steps]


def main() -> None:
    a = argparse.ArgumentParser()
    a.add_argument("output")
    a.add_argument("--smr", type=float, default=0.0)
    a.add_argument("--sizes", type=float, nargs="+", default=[0.8, 15.0, 30.0, 90.0])
    a.add_argument("--discharge-mw", type=float, default=200.0)
    a.add_argument("--charge-mw", type=float, default=120.0)
    a.add_argument("--boiler-mw", type=float, default=60.0)
    a.add_argument("--loss-per-h", type=float, default=0.0)
    a.add_argument("--reserve-fraction", type=float, default=0.25)
    a.add_argument("--no-seasonal-target", action="store_true")
    a.add_argument("--chp-fuel", type=float, default=WOODCHIP_EUR_MWH_2024)
    a.add_argument("--spring-drain-month", type=int, default=None,
                   help="oletus: 5 (toukokuu), kun --smr > 0; muuten ei kattoa")
    a.add_argument("--saantely", action="store_true", help="vero + verkkomaksu sähkökattilalle, säädöstila tulokseen")
    a.add_argument("--luokka-i", action="store_true", help="herkkyys: sähkökattila veroluokassa I")
    a.add_argument("--nollaluokitus-pois", action="store_true", help="herkkyys: puun päästöt päästökaupassa")
    args = a.parse_args()
    if (args.luokka_i or args.nollaluokitus_pois) and not args.saantely:
        a.error("--luokka-i ja --nollaluokitus-pois vaativat --saantely")
    inputs = read_fmi_inputs(FMI)
    year = calculate_demand(inputs, calibrate_demand(inputs))
    prices = read_spot(SPOT, year)
    adder, saantely_tila, chp_fuel = None, None, args.chp_fuel
    if args.saantely:
        from resolveri import Registry
        from saantely import Saantely
        reg, sa = Registry(), Saantely()
        # Savon Voima 110 kV: low = muu aika, high = talviarkipäivä 7–21.
        grid = dict(low=reg.get("grid_energy_fee_eur_mwh", "low"), high=reg.get("grid_energy_fee_eur_mwh", "high"))
        adder = sa.sahkokattila_lisa([p.step.start_utc for p in year], verkko_talviarkipaiva_eur_mwh=grid["high"],
                                     verkko_muu_eur_mwh=grid["low"], luokka_i=args.luokka_i)
        chp_fuel = sa.chp_polttoaine(args.chp_fuel, nollaluokitus_pois=args.nollaluokitus_pois,
                                     eua_eur_t=reg.get("eua_eur_t_2024"), puu_co2_t_per_mwh=reg.get("wood_co2_t_per_mwh_fuel"))
        saantely_tila = sa.tila(date(2024, 12, 31), sahkokattila_luokka_i=args.luokka_i,
                                nollaluokitus_pois=args.nollaluokitus_pois)
        saantely_tila["verkkomaksu"] = dict(lahde="rekisteri-v0.1 grid_energy_fee_eur_mwh (hinnasto 1.6.2026)",
                                            talviarkipaiva=grid["high"], muu=grid["low"])
        saantely_tila["chp_polttoaine_eur_mwh"] = chp_fuel
    cases = {}
    for gwh in args.sizes:
        cap = gwh * 1000.0
        opening, rounds = cap / 2, []
        for _ in range(8):
            s = run_annual_s1_buffer(
                year, storage_energy_capacity_mwhth=cap, opening_storage_mwhth=opening,
                storage_charge_power_mwth=args.charge_mw, storage_discharge_power_mwth=args.discharge_mw,
                storage_standing_loss_per_h=args.loss_per_h, storage_reserve_mwhth=cap * args.reserve_fraction,
                smr_offer_mwth=args.smr, displace_heat_centres_from_storage=True,
                electricity_price_eur_mwh=prices, electric_boiler_mwth=args.boiler_mw,
                seasonal_target=not args.no_seasonal_target, chp_fuel_eur_mwh=chp_fuel,
                electric_boiler_adder_eur_mwh=adder,
                spring_drain_month=args.spring_drain_month if args.spring_drain_month is not None
                else (5 if args.smr > 0 else None))
            rounds.append((opening, s.storage_final_soc_mwhth))
            if abs(s.storage_final_soc_mwhth - opening) <= 0.005 * cap:
                break
            opening = s.storage_final_soc_mwhth
        case = s.to_dict()
        case["steady_state"] = dict(converged=abs(s.storage_final_soc_mwhth - opening) <= 0.005 * cap,
                                    rounds=[dict(opening_mwhth=o, closing_mwhth=c) for o, c in rounds],
                                    new_year_fill_fraction=opening / cap if cap else 0.0)
        cases[f"{gwh:g}"] = case
    params = vars(args).copy()
    if not args.saantely:  # sama tulos ja SHA256 kuin kokosarjassa 51022859045
        for k in ("saantely", "luokka_i", "nollaluokitus_pois"):
            params.pop(k)
    report = dict(inputs=dict(fmi=str(FMI.name), spot=str(SPOT.name)), parameters=params, cases=cases)
    if saantely_tila is not None:
        report["saantely"] = saantely_tila
    Path(args.output).write_text(json.dumps(report, indent=2, ensure_ascii=False))
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
