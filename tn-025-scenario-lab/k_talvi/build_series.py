"""K-TALVI: S2-baseline (D0_B_exit) 2025-04-30..2026-05-01 UTC, 8784 h.

Sama logiikka kuin s2/run_annual_baseline.py (D0, B_exit, 2024-kalibrointi,
kesän CHP-katko), mutta ikkuna on havaittu talvi 2025–26:
- sää: S2:n 2025-syöte (Actions-artefakti tn025-inputs-2025, aukot täytetty
  samalla menetelmällä) 30.4.–30.9.2025 + repo FMI Savilahti 1.10.2025–30.4.2026
  (aukot ≤ 2 h lineaarisesti)
- hinta: S2:n spot-fi-2025.csv 30.4.–30.9.2025 + repo spot-fi-talvi-2025-26.csv

Käyttö: python build_series.py WEATHER2025_COMPLETED SPOT2025 OUT_BASELINE OUT_META
"""
import csv, hashlib, json, sys
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(LAB / "malli"), str(LAB / "s2")]
from core.types import HourlyInput, TimeStep  # noqa: E402
from weather_inputs import _read_hourly_inputs  # noqa: E402
from demand.temperature_demand import calibrate_demand, calculate_demand  # noqa: E402
from s1_hourly import kuopio_upper_bound_offers, kuopio_storage_config, HAAPANIEMI_SOURCE, ELECTRIC_BOILER_SOURCE  # noqa: E402
from s1_chp_units import unit_offers, unit_heat_cost  # noqa: E402
from s1_market import MarketHour  # noqa: E402
from s1_control import control_hour  # noqa: E402

START = datetime(2025, 4, 30, tzinfo=timezone.utc)
CUT = datetime(2025, 10, 1, tzinfo=timezone.utc)
N = 8784
WINTER_W = LAB / "tieto/syotteet/kuopio-savilahti-fmi-talvi-2025-26.csv"
WINTER_P = LAB / "tieto/syotteet/spot-fi-talvi-2025-26.csv"


def _read(path, tcol, vcol):
    with open(path) as f:
        return {datetime.fromisoformat(r[tcol].replace("Z", "+00:00")): float(r[vcol]) for r in csv.DictReader(f)}


def main():
    w25, p25, out, meta_out = map(Path, sys.argv[1:5])
    times = [START + timedelta(hours=i) for i in range(N)]
    wa, wb = _read(w25, "aika_utc", "lampotila_c"), _read(WINTER_W, "aika_utc", "lampotila_c")
    pa, pb = _read(p25, "timestamp_utc", "price_eur_mwh"), _read(WINTER_P, "timestamp_utc", "price_eur_mwh")
    weather, filled = {}, []
    for t in times:
        src = wa if t < CUT else wb
        if t in src:
            weather[t] = src[t]
            continue
        a = max(k for k in src if k < t); b = min(k for k in src if k > t)
        if b - a > timedelta(hours=3):
            raise ValueError(f"aukko {a}..{b}")
        weather[t] = src[a] + (src[b] - src[a]) * ((t - a) / (b - a)); filled.append(t.isoformat())
    prices = [(t, (pa if t < CUT else pb)[t]) for t in times]
    inputs = [HourlyInput(step=TimeStep(start_utc=t, duration_h=1.0), temperature_c=weather[t], electricity_price_eur_mwh=None) for t in times]
    cal_inputs = _read_hourly_inputs(LAB.parent / "tieto/syotteet/kuopio-savilahti-fmi-2024.csv")
    calibration = calibrate_demand(cal_inputs, heat_annual_mwh=1015600, heat_base_mw=35, electricity_annual_mwh=606700,
                                   electricity_temperature_share=.3, balance_temperature_c=17)
    points = calculate_demand(inputs, calibration)
    units = tuple(unit_offers())
    base = units + tuple(o for o in kuopio_upper_bound_offers() if o.source not in (HAAPANIEMI_SOURCE, ELECTRIC_BOILER_SOURCE))
    rows = []
    mode = "B_exit"
    soc = 0.
    for i, point in enumerate(points):
        p = prices[i][1]
        offers = tuple(o for o in base if not (o.source == "haapaniemi_2" or (prices[i][0].month in (6, 7, 8) and o in units))) + (MarketHour(p, 5, 1e9, 60, 60).boiler_offer(),)
        costs = {o.source: unit_heat_cost(o, fuel_eur_mwh=30, taxable_co2_t_per_mwh_fuel=.2, ets_eur_t=80, other_eur_mwhth=5, electricity_revenue_eur_mwh=p) if o in units else (p + 5 if o.source == ELECTRIC_BOILER_SOURCE else 100.) for o in offers}
        past = prices[max(0, i - 24):i]
        forecast = sum(v + 5 for _, v in past) / len(past) if past else p + 5
        r = control_hour(point, offers, costs, storage=kuopio_storage_config(), opening_mwh=soc, future_cost=forecast, mode="B")
        b = r["balance"]; soc = r["closing_mwh"]
        q = {o.source: b.base.delivered_by_source_mwth[o.source] + b.charge_by_source_mwth[o.source] for o in offers}
        generation = sum(q[o.source] / o.available_mwth * o.coupled_electricity_mw for o in offers if o.available_mwth)
        load = point.electricity_demand_mw + sum(q[o.source] * o.electricity_mw_per_mwth for o in offers)
        rows.append(dict(mode="D0_" + mode, timestamp=prices[i][0].isoformat(), spot=p, heat_demand=point.heat_demand_mwth, heat=q,
                         storage=soc, unmet_heat=r["unmet_heat_mw"], net_import_requirement=load - generation,
                         net_heat_cost=sum(q[k] * costs[k] for k in q)))
    out.write_text(json.dumps(dict(notes="K-TALVI baseline 2025-04-30..2026-05-01; S2 D0_B_exit logic", rows=rows)))
    meta_out.write_text(json.dumps(dict(start=START.isoformat(), hours=N, weather_filled=filled,
        sha256={str(p.name): hashlib.sha256(p.read_bytes()).hexdigest() for p in (w25, p25, WINTER_W, WINTER_P)}), indent=1))
    print("rows", len(rows), "filled", len(filled))


if __name__ == "__main__":
    main()
