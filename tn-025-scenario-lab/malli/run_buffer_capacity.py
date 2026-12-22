"""Lämpövaraston huipputehon arvo: kuinka paljon lämpökeskustehoa varasto korvaa.

Käyttö: python3 run_buffer_capacity.py <tulos.json> [--sizes GWh ...]

Jokaiselle varastokoolle haetaan pienin lämpökeskusten tarjous (MW, 1 MW:n tarkkuus), jolla lämpövajetta ei synny
neljässä tapauksessa:
  N0-2024   normaali käyttö, vuosi 2024 (alkutila täysi, kuten kokosarjan tasapainotilassa vuodenvaihteessa)
  N0-talvi  normaali käyttö, talvi 1.10.2025–30.4.2026 (alkutila = reservi 25 %, varovainen)
  N1-2024   Haapaniemen tarjous rajattu 100 MW:iin 72 tunniksi vuoden suurimman 72 h:n kysynnän ajaksi
  N1-talvi  sama talvella 2025–2026 (pakkasjakso)
N1 vastaa suurimman yksikön (HP2, 200 MWth) menetystä [H]. Sähkökattila 60 MW on käytössä kaikissa.
Talven sää: FMI Savilahti, aukot (enintään 2 h) täytetty lineaarisesti; kysyntä 2024:n kalibroinnilla.
Korvattavan tehon arvo = vältetty kiinteä käyttökulu + uusimisinvestoinnin annuiteetti (DEA:n kaukolämpökattila).
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

from core.types import TimeStep
from demand.temperature_demand import HourlyInput, calibrate_demand, calculate_demand
from run_buffer_2024 import FMI, SPOT, read_spot
from s1_annual_buffer import run_annual_s1_buffer
from test_s1_annual_integration import read_fmi_inputs

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "../parametrit"))
from resolveri import Registry  # noqa: E402
from saantely import Saantely  # noqa: E402

WINTER_FMI = HERE / "../tieto/syotteet/kuopio-savilahti-fmi-talvi-2025-26.csv"
WINTER_SPOT = HERE / "../tieto/syotteet/spot-fi-talvi-2025-26.csv"
N1_HAAPANIEMI_MW = 100.0
N1_HOURS = 72


def read_winter_inputs(path: Path) -> tuple[list[HourlyInput], list[str]]:
    with path.open(encoding="utf-8") as h:
        obs = {datetime.fromisoformat(r["aika_utc"]): float(r["lampotila_c"]) for r in csv.DictReader(h)}
    times = sorted(obs)
    t, end, out, filled = times[0], times[-1], [], []
    while t <= end:
        if t not in obs:
            prev = max(x for x in times if x < t)
            nxt = min(x for x in times if x > t)
            if (nxt - prev) > timedelta(hours=3):
                raise ValueError(f"aukko yli 2 h: {prev}..{nxt}")
            w = (t - prev) / (nxt - prev)
            obs[t] = obs[prev] + w * (obs[nxt] - obs[prev])
            filled.append(t.isoformat())
        out.append(HourlyInput(step=TimeStep(start_utc=t, duration_h=1.0), temperature_c=obs[t],
                               electricity_price_eur_mwh=None))
        t += timedelta(hours=1)
    return out, filled


def outage_series(points, hours: int, mw: float) -> tuple[list[float], str]:
    demand = [p.heat_demand_mwth for p in points]
    best = max(range(len(demand) - hours + 1), key=lambda i: sum(demand[i:i + hours]))
    series = [1e9] * len(points)
    for i in range(best, best + hours):
        series[i] = mw
    return series, points[best].step.start_utc.isoformat()


def annuity(rate: float, years: float) -> float:
    return rate / (1 - (1 + rate) ** -years)


def main() -> None:
    a = argparse.ArgumentParser()
    a.add_argument("output")
    a.add_argument("--sizes", type=float, nargs="+", default=[0.8, 2.5, 6, 12.5, 30])
    a.add_argument("--reserve-fraction", type=float, default=0.25)
    args = a.parse_args()

    reg, sa = Registry(), Saantely()
    year_in = read_fmi_inputs(FMI)
    cal = calibrate_demand(year_in)
    year = calculate_demand(year_in, cal)
    winter_in, filled = read_winter_inputs(WINTER_FMI)
    winter = calculate_demand(winter_in, cal)
    grid = (reg.get("grid_energy_fee_eur_mwh", "high"), reg.get("grid_energy_fee_eur_mwh", "low"))
    chp_fuel = sa.chp_polttoaine(reg.get("woodchip_eur_mwh_2024"))
    hc_max = reg.get("reserve_boilers_mwth")
    boiler = reg.get("electric_boiler_mw")

    periods = {}
    for name, pts, spot in (("2024", year, read_spot(SPOT, year)), ("talvi", winter, read_spot(WINTER_SPOT, winter))):
        adder = sa.sahkokattila_lisa([p.step.start_utc for p in pts],
                                     verkko_talviarkipaiva_eur_mwh=grid[0], verkko_muu_eur_mwh=grid[1])
        out, start = outage_series(pts, N1_HOURS, N1_HAAPANIEMI_MW)
        periods[name] = dict(points=pts, spot=spot, adder=adder, outage=out, outage_start=start,
                             peak_mwth=max(p.heat_demand_mwth for p in pts))

    def unmet(period, cap, hc, n1):
        p = periods[period]
        s = run_annual_s1_buffer(
            p["points"], storage_energy_capacity_mwhth=cap,
            opening_storage_mwhth=cap if period == "2024" else cap * args.reserve_fraction,
            storage_charge_power_mwth=120.0, storage_discharge_power_mwth=200.0,
            storage_standing_loss_per_h=1e-5, storage_reserve_mwhth=cap * args.reserve_fraction,
            displace_heat_centres_from_storage=True, heat_centres_offer_mwth=hc,
            electricity_price_eur_mwh=p["spot"], electric_boiler_mwth=boiler, seasonal_target=True,
            chp_fuel_eur_mwh=chp_fuel, electric_boiler_adder_eur_mwh=p["adder"],
            haapaniemi_offer_series_mwth=p["outage"] if n1 else None)
        return s.unmet_heat_mwhth

    def needed(period, cap, n1):
        if unmet(period, cap, hc_max, n1) > 1e-6:
            return None  # ei riitä edes kaikilla lämpökeskuksilla
        lo, hi = 0.0, hc_max
        if unmet(period, cap, 0.0, n1) <= 1e-6:
            return 0.0
        while hi - lo > 1.0:
            mid = (lo + hi) / 2
            if unmet(period, cap, mid, n1) <= 1e-6:
                hi = mid
            else:
                lo = mid
        return hi

    rows = []
    for gwh in args.sizes:
        cap = gwh * 1000
        r = {"gwh": gwh}
        for period in ("2024", "talvi"):
            r[f"N0-{period}"] = needed(period, cap, False)
            r[f"N1-{period}"] = needed(period, cap, True)
        rows.append(r)
        print(r, flush=True)

    capex = reg.get("dh_boiler_capex_eur_per_mwth")
    fom = reg.get("dh_boiler_fom_eur_per_mwth_y")
    life = reg.get("dh_boiler_lifetime_y")
    rate = reg.get("discount_rate")
    value = fom + capex * annuity(rate, life)
    for r in rows:
        for crit, keys in (("N0", ("N0-2024", "N0-talvi")), ("N1", ("N1-2024", "N1-talvi"))):
            need = [r[k] for k in keys]
            r[f"tarve_{crit}_mw"] = None if None in need else max(need)
            r[f"korvattava_{crit}_mw"] = None if None in need else hc_max - max(need)
            r[f"arvo_{crit}_eur_v"] = None if None in need else (hc_max - max(need)) * value
    report = dict(inputs=dict(fmi_2024=FMI.name, spot_2024=SPOT.name, fmi_talvi=WINTER_FMI.name,
                              spot_talvi=WINTER_SPOT.name, talvi_taydennetyt_tunnit=filled),
                  n1=dict(haapaniemi_mw=N1_HAAPANIEMI_MW, hours=N1_HOURS,
                          start={k: v["outage_start"] for k, v in periods.items()}),
                  peak_demand_mwth={k: v["peak_mwth"] for k, v in periods.items()},
                  heat_centres_max_mwth=hc_max, value_eur_per_mw_y=value, rows=rows,
                  rekisteri=reg.snapshot(), saantely=sa.tila(datetime(2026, 4, 30).date()))
    Path(args.output).write_text(json.dumps(report, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
