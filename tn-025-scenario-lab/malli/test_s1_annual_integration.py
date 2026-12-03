"""Full-year sequential S1 integration tests for Kuopio 2024."""
from __future__ import annotations

import csv
import json
import unittest
from datetime import datetime
from pathlib import Path

from core.types import HourlyInput, TimeStep
from demand.temperature_demand import calibrate_demand, calculate_demand
from s1_annual import run_annual_s1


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


class S1AnnualIntegrationTests(unittest.TestCase):
    def test_kuopio_2024_full_year_with_sequential_storage_state(self):
        inputs = read_fmi_inputs(DATA)
        self.assertEqual(len(inputs), 8784, "2024 is a leap year: expect 8,784 hourly records")

        calibration = calibrate_demand(inputs)
        points = calculate_demand(inputs, calibration)
        baseline = run_annual_s1(points, charge_surplus_from_haapaniemi=False)
        surplus = run_annual_s1(points, charge_surplus_from_haapaniemi=True)
        sensitivities = {
            cap: run_annual_s1(points, haapaniemi_offer_mwth=cap)
            for cap in (250.0, 200.0, 150.0)
        }
        heat_centre_sensitivities = {
            cap: run_annual_s1(
                points,
                charge_surplus_from_haapaniemi=True,
                heat_centres_offer_mwth=cap,
            )
            for cap in (100.0, 75.0, 50.0)
        }
        # Hypothetical charging constraints [A], tested at the 50 MWth
        # heat-centre availability case where storage is actually dispatched.
        charge_disabled_50mw = run_annual_s1(
            points,
            charge_surplus_from_haapaniemi=False,
            heat_centres_offer_mwth=50.0,
        )
        charge_energy_limited = run_annual_s1(
            points,
            charge_surplus_from_haapaniemi=True,
            heat_centres_offer_mwth=50.0,
            storage_charge_energy_limit_mwhth=400.0,
        )
        charge_power_limited = run_annual_s1(
            points,
            charge_surplus_from_haapaniemi=True,
            heat_centres_offer_mwth=50.0,
            storage_charge_power_mwth=42.5,
        )
        # Synthetic local-clock windows [A], not actual operator schedules.
        charge_night_window = run_annual_s1(
            points,
            charge_surplus_from_haapaniemi=True,
            heat_centres_offer_mwth=50.0,
            storage_charge_allowed_hours_local=tuple(range(0, 6)),
        )
        charge_day_window = run_annual_s1(
            points,
            charge_surplus_from_haapaniemi=True,
            heat_centres_offer_mwth=50.0,
            storage_charge_allowed_hours_local=tuple(range(10, 16)),
        )

        # Orthogonal [A] sensitivities: source-side surplus offer and
        # storage-side acceptance power are varied independently.
        source_storage_matrix = {
            (source_cap, storage_cap): run_annual_s1(
                points,
                charge_surplus_from_haapaniemi=True,
                heat_centres_offer_mwth=50.0,
                haapaniemi_surplus_available_mwth=source_cap,
                storage_charge_power_mwth=storage_cap,
            )
            for source_cap in (0.0, 25.0, 50.0, 85.0)
            for storage_cap in (25.0, 50.0, 85.0)
        }

        self.assertEqual(baseline.interval_count, 8784)
        self.assertAlmostEqual(baseline.annual_heat_demand_mwhth, 1_015_600.0, places=6)
        self.assertAlmostEqual(surplus.annual_heat_demand_mwhth, 1_015_600.0, places=6)

        # The nominal upper-bound supply stack covers all modelled 2024 hours.
        self.assertAlmostEqual(baseline.unmet_heat_mwhth, 0.0, places=8)
        self.assertEqual(baseline.unmet_heat_hours, 0)
        self.assertAlmostEqual(surplus.unmet_heat_mwhth, 0.0, places=8)
        self.assertEqual(surplus.unmet_heat_hours, 0)

        # Heat centres are required whenever modelled demand exceeds 300 MW.
        self.assertGreater(baseline.heat_centres_active_hours, 0)
        self.assertGreater(baseline.heat_centres_heat_mwhth, 0.0)
        self.assertLessEqual(baseline.heat_centres_peak_mwth, 362.1)

        # Baseline deliberately does not charge from assumed surplus.
        self.assertAlmostEqual(baseline.storage_charge_mwhth, 0.0, places=8)
        self.assertAlmostEqual(baseline.storage_discharge_mwhth, 0.0, places=8)
        self.assertAlmostEqual(baseline.storage_final_soc_mwhth, 0.0, places=8)

        # Upper-bound surplus scenario carries SOC between hours and respects limits.
        self.assertGreater(surplus.storage_charge_mwhth, 0.0)
        self.assertGreater(surplus.storage_charge_hours, 0)
        self.assertLessEqual(surplus.storage_max_soc_mwhth, 800.0 + 1e-8)
        self.assertAlmostEqual(surplus.storage_max_soc_mwhth, 800.0, places=6)
        self.assertAlmostEqual(surplus.storage_final_soc_mwhth, 800.0, places=6)
        self.assertAlmostEqual(surplus.storage_discharge_mwhth, 0.0, places=8)
        self.assertEqual(surplus.storage_discharge_hours, 0)

        print("S1_2024_ANNUAL_BASELINE=" + json.dumps(
            baseline.to_dict(), ensure_ascii=False, sort_keys=True
        ))
        print("S1_2024_ANNUAL_SURPLUS_CHARGE=" + json.dumps(
            surplus.to_dict(), ensure_ascii=False, sort_keys=True
        ))
        for cap, summary in sensitivities.items():
            self.assertEqual(summary.interval_count, 8784)
            self.assertAlmostEqual(summary.annual_heat_demand_mwhth, 1_015_600.0, places=6)
            self.assertAlmostEqual(summary.unmet_heat_mwhth, 0.0, places=8)
            self.assertEqual(summary.unmet_heat_hours, 0)
            self.assertGreater(summary.heat_centres_heat_mwhth, baseline.heat_centres_heat_mwhth)
            self.assertLessEqual(summary.heat_centres_peak_mwth, 362.1)
            self.assertAlmostEqual(summary.storage_charge_mwhth, 0.0, places=8)
            self.assertAlmostEqual(summary.storage_discharge_mwhth, 0.0, places=8)
            self.assertAlmostEqual(summary.storage_final_soc_mwhth, 0.0, places=8)
            print(f"S1_2024_HAAPANIEMI_{cap:g}MW=" + json.dumps(
                summary.to_dict(), ensure_ascii=False, sort_keys=True
            ))
        self.assertAlmostEqual(charge_disabled_50mw.storage_charge_mwhth, 0.0, places=8)
        self.assertAlmostEqual(charge_disabled_50mw.storage_discharge_mwhth, 0.0, places=8)
        self.assertGreater(charge_disabled_50mw.unmet_heat_mwhth, 0.0)
        self.assertLessEqual(charge_energy_limited.storage_charge_mwhth, 400.0 + 1e-8)
        self.assertAlmostEqual(charge_energy_limited.storage_charge_mwhth, 400.0, places=6)
        self.assertLessEqual(charge_energy_limited.storage_max_soc_mwhth, 800.0 + 1e-8)
        self.assertLessEqual(charge_power_limited.storage_charge_peak_mwth, 42.5 + 1e-8)
        self.assertLessEqual(charge_power_limited.storage_max_soc_mwhth, 800.0 + 1e-8)
        self.assertEqual(charge_energy_limited.interval_count, 8784)
        self.assertEqual(charge_power_limited.interval_count, 8784)
        print("S1_2024_CHARGE_DISABLED_HEAT_CENTRES_50MW=" + json.dumps(
            charge_disabled_50mw.to_dict(), ensure_ascii=False, sort_keys=True
        ))
        print("S1_2024_CHARGE_ENERGY_LIMIT_400MWH=" + json.dumps(
            charge_energy_limited.to_dict(), ensure_ascii=False, sort_keys=True
        ))
        print("S1_2024_CHARGE_POWER_LIMIT_42_5MW=" + json.dumps(
            charge_power_limited.to_dict(), ensure_ascii=False, sort_keys=True
        ))

        # Charging must occur only inside the requested local-time windows.
        for summary in (charge_night_window, charge_day_window):
            self.assertEqual(summary.interval_count, 8784)
            self.assertLessEqual(summary.storage_max_soc_mwhth, 800.0 + 1e-8)
            self.assertLessEqual(summary.storage_charge_peak_mwth, 85.0 + 1e-8)
            self.assertGreater(summary.storage_charge_hours, 0)
        self.assertLessEqual(
            charge_night_window.storage_charge_hours,
            8784 * 6 // 24 + 2,
        )
        self.assertLessEqual(
            charge_day_window.storage_charge_hours,
            8784 * 6 // 24 + 2,
        )
        print("S1_2024_CHARGE_WINDOW_NIGHT_00_06_LOCAL=" + json.dumps(
            charge_night_window.to_dict(), ensure_ascii=False, sort_keys=True
        ))
        print("S1_2024_CHARGE_WINDOW_DAY_10_16_LOCAL=" + json.dumps(
            charge_day_window.to_dict(), ensure_ascii=False, sort_keys=True
        ))

        for (source_cap, storage_cap), summary in source_storage_matrix.items():
            self.assertEqual(summary.interval_count, 8784)
            self.assertLessEqual(
                summary.storage_charge_peak_mwth,
                min(source_cap, storage_cap) + 1e-8,
            )
            self.assertLessEqual(summary.storage_max_soc_mwhth, 800.0 + 1e-8)
            if source_cap == 0.0:
                self.assertAlmostEqual(summary.storage_charge_mwhth, 0.0, places=8)
            if storage_cap == 25.0:
                self.assertLessEqual(summary.storage_charge_peak_mwth, 25.0 + 1e-8)
            print(
                f"S1_2024_SOURCE_SURPLUS_{source_cap:g}MW_STORAGE_ACCEPT_{storage_cap:g}MW="
                + json.dumps(summary.to_dict(), ensure_ascii=False, sort_keys=True)
            )

        for cap, summary in heat_centre_sensitivities.items():
            self.assertEqual(summary.interval_count, 8784)
            self.assertAlmostEqual(summary.annual_heat_demand_mwhth, 1_015_600.0, places=6)
            self.assertLessEqual(summary.heat_centres_peak_mwth, cap + 1e-8)
            self.assertLessEqual(summary.storage_max_soc_mwhth, 800.0 + 1e-8)
            if cap in (100.0, 75.0):
                self.assertAlmostEqual(summary.unmet_heat_mwhth, 0.0, places=8)
                self.assertEqual(summary.unmet_heat_hours, 0)
                self.assertAlmostEqual(summary.storage_discharge_mwhth, 0.0, places=8)
            if cap == 50.0:
                self.assertGreater(summary.unmet_heat_mwhth, 0.0)
                self.assertGreater(summary.unmet_heat_hours, 0)
                self.assertGreater(summary.storage_discharge_mwhth, 0.0)
                self.assertAlmostEqual(summary.storage_max_soc_mwhth, 800.0, places=6)
            print(f"S1_2024_HEAT_CENTRES_{cap:g}MW=" + json.dumps(
                summary.to_dict(), ensure_ascii=False, sort_keys=True
            ))


if __name__ == "__main__":
    unittest.main()
