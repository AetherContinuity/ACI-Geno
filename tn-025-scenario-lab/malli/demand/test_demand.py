"""Tests D-01..D-08 for the TN-025 demand module.

All fixtures are synthetic. D-03 and D-04 use a synthetic sinusoidal
year (8 760 h); it is not real weather data and is not claimed to be.

Per PR #18 review fix:
- The default calibration rejects non-full-year periods. Short unit-test
  fixtures (D-01, D-02, D-05, D-06, D-08 and the calculate_demand
  reproducibility test) pass allow_partial_period=True explicitly.
- A new test verifies that a 48 h gap-free input is rejected by default.
"""
from __future__ import annotations

import math
import unittest
from datetime import datetime, timedelta, timezone

from core.types import HourlyInput, TimeStep
from demand.temperature_demand import (
    calibrate_and_calculate,
    calibrate_demand,
    calculate_demand,
)


def _make_inputs(temps, start_utc=None, duration=1.0):
    """Consecutive steps, same duration, given temperatures."""
    if start_utc is None:
        start_utc = datetime(2026, 1, 1, tzinfo=timezone.utc)
    inputs = []
    t = start_utc
    for temp in temps:
        step = TimeStep(start_utc=t, duration_h=duration)
        inputs.append(
            HourlyInput(
                step=step,
                temperature_c=temp,
                electricity_price_eur_mwh=None,
            )
        )
        t = t + timedelta(hours=duration)
    return inputs


def _synthetic_year_inputs(n=8760):
    """Synthetic yearly fixture, NOT real weather data.

    Temperature follows 5 + 20·sin(2π·i/n) °C, i.e. roughly −15..+25 °C.
    Used only for D-03 and D-04 to test energy conservation on a
    full-year-length input.
    """
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    inputs = []
    for i in range(n):
        temp = 5.0 + 20.0 * math.sin(2.0 * math.pi * i / n)
        step = TimeStep(start_utc=start + timedelta(hours=i), duration_h=1.0)
        inputs.append(
            HourlyInput(
                step=step,
                temperature_c=temp,
                electricity_price_eur_mwh=None,
            )
        )
    return inputs


def _energy_heat(points):
    return math.fsum(p.heat_demand_mwth * p.step.duration_h for p in points)


def _energy_elec(points):
    return math.fsum(p.electricity_demand_mw * p.step.duration_h for p in points)


class DemandModuleTests(unittest.TestCase):
    # ---- D-01 -------------------------------------------------------------
    def test_D01_hand_calculated(self):
        inputs = _make_inputs([17, 7, -3, 27])
        cal, points = calibrate_and_calculate(
            inputs,
            heat_annual_mwh=1000.0,
            heat_base_mw=35.0,
            electricity_annual_mwh=600.0,
            electricity_temperature_share=0.30,
            balance_temperature_c=17.0,
            allow_partial_period=True,
        )
        # Heat coefficient
        self.assertAlmostEqual(
            cal.heat_coefficient_mwth_per_c, 860.0 / 30.0, places=6
        )
        # Heat powers
        expected_heat = [35.0, 321.6666666667, 608.3333333333, 35.0]
        for p, e in zip(points, expected_heat):
            self.assertAlmostEqual(p.heat_demand_mwth, e, places=6)
        self.assertAlmostEqual(_energy_heat(points), 1000.0, delta=1e-6)
        # Electricity
        self.assertAlmostEqual(cal.electricity_base_mw, 105.0, places=10)
        self.assertAlmostEqual(
            cal.electricity_coefficient_mw_per_c, 6.0, places=10
        )
        expected_elec = [105.0, 165.0, 225.0, 105.0]
        for p, e in zip(points, expected_elec):
            self.assertAlmostEqual(p.electricity_demand_mw, e, places=6)
        self.assertAlmostEqual(_energy_elec(points), 600.0, delta=1e-6)

    # ---- D-02 -------------------------------------------------------------
    def test_D02_no_heating_demand(self):
        inputs = _make_inputs([17, 18, 20, 25])
        with self.assertRaises(ValueError):
            calibrate_demand(inputs, allow_partial_period=True)

    # ---- D-03 -------------------------------------------------------------
    def test_D03_energy_conservation(self):
        inputs = _synthetic_year_inputs()
        cal, points = calibrate_and_calculate(inputs)
        self.assertAlmostEqual(_energy_heat(points), 1_015_600.0, delta=1e-6)
        self.assertAlmostEqual(_energy_elec(points), 606_700.0, delta=1e-6)
        self.assertAlmostEqual(cal.calibration_hours, 8760.0, places=10)

    # ---- D-04 -------------------------------------------------------------
    def test_D04_30_percent_is_annual_share(self):
        inputs = _synthetic_year_inputs()
        cal, points = calibrate_and_calculate(inputs)
        temp_dep_energy = 0.0
        base_energy = 0.0
        for inp, p in zip(inputs, points):
            x = max(0.0, cal.balance_temperature_c - inp.temperature_c)
            temp_dep_energy += (
                cal.electricity_coefficient_mw_per_c * x * p.step.duration_h
            )
            base_energy += cal.electricity_base_mw * p.step.duration_h
        self.assertAlmostEqual(
            temp_dep_energy, 0.30 * 606_700.0, delta=1e-6
        )
        self.assertAlmostEqual(
            base_energy, 0.70 * 606_700.0, delta=1e-6
        )

    # ---- D-05 -------------------------------------------------------------
    def test_D05_base_load(self):
        # One cold hour to make degree_hours > 0; three hours ≥ 17 °C.
        inputs = _make_inputs([10, 17, 20, 25])
        _, points = calibrate_and_calculate(
            inputs,
            heat_annual_mwh=500.0,
            heat_base_mw=35.0,
            allow_partial_period=True,
        )
        for i in (1, 2, 3):
            self.assertAlmostEqual(
                points[i].heat_demand_mwth, 35.0, places=10
            )

    # ---- D-06 -------------------------------------------------------------
    def test_D06_duration_scaling(self):
        # 1 h case
        inputs_1h = _make_inputs([7.0], duration=1.0)
        _, points_1h = calibrate_and_calculate(
            inputs_1h,
            heat_annual_mwh=135.0,
            heat_base_mw=35.0,
            allow_partial_period=True,
        )
        # 0.25 h case, same power by construction
        inputs_025h = _make_inputs([7.0], duration=0.25)
        _, points_025h = calibrate_and_calculate(
            inputs_025h,
            heat_annual_mwh=33.75,
            heat_base_mw=35.0,
            allow_partial_period=True,
        )
        self.assertAlmostEqual(
            points_1h[0].heat_demand_mwth, 135.0, places=10
        )
        self.assertAlmostEqual(
            points_025h[0].heat_demand_mwth, 135.0, places=10
        )
        e1 = points_1h[0].heat_demand_mwth * points_1h[0].step.duration_h
        e025 = (
            points_025h[0].heat_demand_mwth
            * points_025h[0].step.duration_h
        )
        self.assertAlmostEqual(e1, 135.0, places=10)
        self.assertAlmostEqual(e025, 33.75, places=10)
        self.assertAlmostEqual(e025 * 4.0, e1, places=10)

    # ---- D-07 -------------------------------------------------------------
    def test_D07_missing_temperature(self):
        step = TimeStep(
            start_utc=datetime(2026, 1, 1, tzinfo=timezone.utc),
            duration_h=1.0,
        )
        inputs = [
            HourlyInput(
                step=step,
                temperature_c=None,
                electricity_price_eur_mwh=None,
            )
        ]
        with self.assertRaises(ValueError):
            calibrate_demand(inputs)

    def test_D07_nan_temperature(self):
        with self.assertRaises(ValueError):
            calibrate_demand(_make_inputs([float("nan")]))

    def test_D07_inf_temperature(self):
        with self.assertRaises(ValueError):
            calibrate_demand(_make_inputs([float("inf")]))

    def test_D07_negative_duration(self):
        with self.assertRaises(ValueError):
            TimeStep(
                start_utc=datetime(2026, 1, 1, tzinfo=timezone.utc),
                duration_h=-1.0,
            )

    def test_D07_duplicate_timestamp(self):
        t0 = datetime(2026, 1, 1, tzinfo=timezone.utc)
        step = TimeStep(start_utc=t0, duration_h=1.0)
        inputs = [
            HourlyInput(
                step=step, temperature_c=5.0,
                electricity_price_eur_mwh=None,
            ),
            HourlyInput(
                step=step, temperature_c=5.0,
                electricity_price_eur_mwh=None,
            ),
        ]
        with self.assertRaises(ValueError):
            calibrate_demand(inputs)

    def test_D07_timestamp_gap(self):
        t0 = datetime(2026, 1, 1, tzinfo=timezone.utc)
        inputs = [
            HourlyInput(
                step=TimeStep(start_utc=t0, duration_h=1.0),
                temperature_c=5.0, electricity_price_eur_mwh=None,
            ),
            HourlyInput(
                step=TimeStep(
                    start_utc=t0 + timedelta(hours=2), duration_h=1.0
                ),
                temperature_c=5.0, electricity_price_eur_mwh=None,
            ),
        ]
        with self.assertRaises(ValueError):
            calibrate_demand(inputs)

    # ---- D-08 -------------------------------------------------------------
    def test_D08_determinism(self):
        inputs = _make_inputs([17, 7, -3, 27])
        cal1, points1 = calibrate_and_calculate(
            inputs, allow_partial_period=True
        )
        cal2, points2 = calibrate_and_calculate(
            inputs, allow_partial_period=True
        )
        self.assertEqual(
            cal1.heat_coefficient_mwth_per_c,
            cal2.heat_coefficient_mwth_per_c,
        )
        self.assertEqual(
            cal1.electricity_coefficient_mw_per_c,
            cal2.electricity_coefficient_mw_per_c,
        )
        for p1, p2 in zip(points1, points2):
            self.assertEqual(p1.heat_demand_mwth, p2.heat_demand_mwth)
            self.assertEqual(
                p1.electricity_demand_mw, p2.electricity_demand_mw
            )

    # ---- Contract: calculate_demand reproducibility ----------------------
    def test_calculate_demand_reproducible(self):
        inputs = _make_inputs([17, 7, -3, 27])
        cal, points1 = calibrate_and_calculate(
            inputs, allow_partial_period=True
        )
        points2 = calculate_demand(inputs, cal)
        self.assertEqual(len(points1), len(points2))
        for p1, p2 in zip(points1, points2):
            self.assertEqual(p1.heat_demand_mwth, p2.heat_demand_mwth)
            self.assertEqual(
                p1.electricity_demand_mw, p2.electricity_demand_mw
            )

    # ---- New: full-year requirement by default ---------------------------
    def test_full_year_required_by_default(self):
        # 48 h gap-free input with mixed temperatures. degree_hours > 0
        # and base-load energy is far below the annual target, so without
        # the length check this would calibrate successfully. The only
        # reason for ValueError is the new full-year validation.
        inputs = _make_inputs([5.0, -5.0] * 24)
        self.assertEqual(len(inputs), 48)
        self.assertEqual(sum(h.step.duration_h for h in inputs), 48.0)
        with self.assertRaises(ValueError):
            calibrate_demand(inputs)


if __name__ == "__main__":
    unittest.main()
