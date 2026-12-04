"""Integration check using the actual 2024 Kuopio-Savilahti FMI temperature series."""
from __future__ import annotations

import csv
import json
import unittest
from datetime import datetime
from pathlib import Path

from core.types import HourlyInput, TimeStep
from demand.temperature_demand import calibrate_demand, calculate_demand
from s1_hourly import (
    HAAPANIEMI_SOURCE,
    HEAT_CENTRES_SOURCE,
    balance_s1_hour,
    kuopio_storage_config,
)


DATA = Path("../../tieto/syotteet/kuopio-savilahti-fmi-2024.csv")


def read_fmi_inputs(path: Path) -> list[HourlyInput]:
    rows: list[HourlyInput] = []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != ["aika_utc", "lampotila_c"]:
            raise ValueError(f"Unexpected FMI CSV columns: {reader.fieldnames!r}")
        for row in reader:
            timestamp = datetime.fromisoformat(row["aika_utc"].replace("Z", "+00:00"))
            rows.append(HourlyInput(
                step=TimeStep(start_utc=timestamp, duration_h=1.0),
                temperature_c=float(row["lampotila_c"]),
                electricity_price_eur_mwh=None,
            ))
    return rows


class S1HourlyIntegrationTests(unittest.TestCase):
    def test_kuopio_2024_coldest_modelled_hour_balances_against_register(self):
        inputs = read_fmi_inputs(DATA)
        self.assertEqual(len(inputs), 8784, "2024 is a leap year: expect 8,784 hourly records")

        calibration = calibrate_demand(inputs)
        points = calculate_demand(inputs, calibration)
        annual_heat_mwh = sum(p.heat_demand_mwth * p.step.duration_h for p in points)
        self.assertAlmostEqual(annual_heat_mwh, 1_015_600.0, places=6)

        peak_index = max(range(len(points)), key=lambda i: points[i].heat_demand_mwth)
        peak = points[peak_index]
        result = balance_s1_hour(
            peak,
            opening_storage_mwhth=0.0,
            storage=kuopio_storage_config(),
        )

        delivered = (
            sum(result.base.delivered_by_source_mwth.values())
            + result.storage_discharge_mwth
        )
        self.assertAlmostEqual(
            peak.heat_demand_mwth, delivered + result.unmet_heat_mwth, places=9
        )
        self.assertLessEqual(result.base.delivered_by_source_mwth[HAAPANIEMI_SOURCE], 300.0)
        self.assertLessEqual(result.base.delivered_by_source_mwth[HEAT_CENTRES_SOURCE], 362.1)
        self.assertAlmostEqual(result.storage_discharge_mwth, 0.0, places=9)
        self.assertAlmostEqual(result.storage.closing_mwhth, 0.0, places=9)

        # Emit a compact, reproducible result into the GitHub Actions test log.
        print("S1_2024_PEAK_HOUR=" + json.dumps({
            "timestamp_utc": peak.step.start_utc.isoformat(),
            "temperature_c": inputs[peak_index].temperature_c,
            "modelled_heat_demand_mwth": peak.heat_demand_mwth,
            "haapaniemi_delivered_mwth": result.base.delivered_by_source_mwth[HAAPANIEMI_SOURCE],
            "heat_centres_delivered_mwth": result.base.delivered_by_source_mwth[HEAT_CENTRES_SOURCE],
            "unmet_heat_mwth": result.unmet_heat_mwth,
            "storage_opening_mwhth": result.storage.opening_mwhth,
            "storage_discharge_mwth": result.storage_discharge_mwth,
            "storage_closing_mwhth": result.storage.closing_mwhth,
            "scenario": "nominal upper-bound offers; not observed hourly availability",
        }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    unittest.main()
