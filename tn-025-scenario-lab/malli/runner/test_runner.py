"""Coordinator contract tests R-01..R-08; all values are synthetic."""
import math
import unittest
from datetime import datetime, timedelta, timezone
from dataclasses import replace
from types import SimpleNamespace

from core.types import FuelState, HourlyInput, Provenance, TimeStep
from demand.temperature_demand import DemandPoint, calibrate_demand
from fuel.storage import StorageConfig
from runner.config import (
    GasEngineSpec, HeatSourceSpec, LoadSpec, ScenarioConfig, s1_v02_scenario,
)
from runner.hour import run_hour, run_series


def _p():
    return Provenance("A", "Synthetic runner test value")


def _storage(rate=490.0):
    return StorageConfig(
        "LNG", 25020.0, rate,
        {"capacity_mwh_lhv": _p(), "delivery_rate_mwh_per_h": _p()},
    )


def _scenario(load=True, rate=490.0):
    heat = (
        HeatSourceSpec("pitkalahti", 3.5, _p()),
        HeatSourceSpec("dc_hp", 30.0, _p(), electricity_mw_per_mwth=1.0/3.0),
        HeatSourceSpec("sahkokattila", 60.0, _p(), price_max_eur_mwh=20.0,
                       electricity_mw_per_mwth=1.0),
        HeatSourceSpec("chp", 250.0, _p(),
                       coupled_electricity_mw_per_mwth=0.199),
        HeatSourceSpec("varakattilat", 362.1, _p()),
    )
    return ScenarioConfig(
        name="R",
        heat_sources=heat,
        gas_engines=(GasEngineSpec("VE2", 200.0, 490.0, 100.0, "LNG", _p()),),
        loads=(LoadSpec("mustakorpi", 500.0, _p()),) if load else (),
        storages=(_storage(rate),),
        initial_storage_mwh_lhv={"LNG": 25020.0},
    )


def _input(hour=0, price=10.0, duration=1.0, temperature=5.0):
    start = datetime(2026, 1, 1, tzinfo=timezone.utc) + timedelta(hours=hour)
    step = TimeStep(start, duration)
    return HourlyInput(step, temperature, price)


def _demand(inp, heat=100.0, electricity=50.0):
    return DemandPoint(inp.step, heat, electricity)


def _fuel_step(opening, requested_mw, config, duration_h=1.0):
    deliveries = min(
        config.delivery_rate_mwh_per_h * duration_h,
        config.capacity_mwh_lhv - opening,
    )
    available = opening + deliveries
    requested = requested_mw * duration_h
    consumption = min(requested, available)
    closing = 0.0 if consumption == available else available - consumption
    served = 0.0 if requested == 0.0 else consumption / requested
    offset = (
        consumption / requested_mw
        if consumption > 0.0 and closing == 0.0 else None
    )
    state = FuelState("LNG", opening, deliveries, consumption, closing)
    return SimpleNamespace(
        state=state,
        requested_mwh_lhv=requested,
        served_fraction=served,
        depleted_offset_h=offset,
    )


class RunnerTests(unittest.TestCase):
    def test_R01_heat_and_power_dispatch(self):
        inp = _input(price=10.0)
        out = run_hour(inp, _demand(inp), _scenario(), {"LNG": 25020.0}, _fuel_step)
        r = out.result
        self.assertAlmostEqual(r.heat.delivered_by_source_mwth["pitkalahti"], 3.5)
        self.assertAlmostEqual(r.heat.delivered_by_source_mwth["dc_hp"], 30.0)
        self.assertAlmostEqual(r.heat.delivered_by_source_mwth["sahkokattila"], 60.0)
        self.assertAlmostEqual(r.heat.delivered_by_source_mwth["chp"], 6.5)
        self.assertAlmostEqual(r.power.demand_total_mw, 620.0)
        self.assertAlmostEqual(r.power.demand_mw["dc_hp_sahko"], 10.0)
        self.assertAlmostEqual(r.power.demand_mw["sahkokattila_sahko"], 60.0)
        self.assertAlmostEqual(r.power.generation_mw["chp"], 1.2935)
        self.assertAlmostEqual(r.power.imports_mw, 618.7065)
        self.assertEqual(r.power.exports_mw, 0.0)
        self.assertEqual(r.power.unserved_mw, 0.0)
        self.assertEqual(out.storage_closing_mwh_lhv["LNG"], 25020.0)

    def test_R02_price_disables_boiler(self):
        inp = _input(price=50.0)
        out = run_hour(inp, _demand(inp, heat=20.0), _scenario(), {"LNG": 25020.0}, _fuel_step)
        heat = out.result.heat
        self.assertAlmostEqual(heat.delivered_by_source_mwth["pitkalahti"], 3.5)
        self.assertAlmostEqual(heat.delivered_by_source_mwth["dc_hp"], 16.5)
        self.assertAlmostEqual(heat.rejected_by_source_mwth["dc_hp"], 13.5)
        self.assertEqual(heat.delivered_by_source_mwth["sahkokattila"], 0.0)
        self.assertAlmostEqual(heat.heat_pump_electricity_mw, 5.5)

    def test_R03_blockade_and_partial_engine_hour(self):
        scenario = replace(
            _scenario(load=False, rate=0.0),
            initial_storage_mwh_lhv={"LNG": 600.0},
        )
        inputs = [_input(hour=i, price=150.0) for i in range(3)]
        calibration = calibrate_demand(
            inputs,
            heat_annual_mwh=0.0,
            heat_base_mw=0.0,
            electricity_annual_mwh=300.0,
            electricity_temperature_share=0.0,
            allow_partial_period=True,
        )
        result = run_series(inputs, calibration, scenario, _fuel_step)
        expected_electric = [200.0, 200.0 * 110.0 / 490.0, 0.0]
        expected_closing = [110.0, 0.0, 0.0]
        expected_consumption = [490.0, 110.0, 0.0]
        for i, hour in enumerate(result.hours):
            self.assertAlmostEqual(
                hour.power.generation_mw["VE2"], expected_electric[i]
            )
            self.assertAlmostEqual(
                hour.fuel[0].closing_mwh_lhv, expected_closing[i]
            )
            self.assertAlmostEqual(
                hour.fuel[0].consumption_mwh_lhv, expected_consumption[i]
            )
        expected_depletion = inputs[1].step.start_utc + timedelta(hours=110.0 / 490.0)
        self.assertEqual(result.first_depletion_utc["LNG"], expected_depletion)
        self.assertAlmostEqual(result.closing_storage_mwh_lhv["LNG"], 0.0)

    def test_R04_missing_or_nonfinite_price_is_error(self):
        for price in (None, float("nan"), float("inf"), float("-inf")):
            with self.subTest(price=price):
                inp = _input(price=price)
                with self.assertRaises(ValueError):
                    run_hour(
                        inp, _demand(inp), _scenario(),
                        {"LNG": 25020.0}, _fuel_step,
                    )

    def test_disabled_price_bound_source_does_not_require_price(self):
        scenario = ScenarioConfig(
            name="disabled-price-source",
            heat_sources=(
                HeatSourceSpec(
                    "disabled", 5.0, _p(), enabled=False,
                    price_max_eur_mwh=20.0,
                ),
            ),
            gas_engines=(),
            loads=(),
            storages=(),
            initial_storage_mwh_lhv={},
        )
        inp = _input(price=None)
        out = run_hour(inp, _demand(inp, heat=0.0, electricity=0.0), scenario, {})
        self.assertEqual(out.result.heat.delivered_by_source_mwth["disabled"], 0.0)
        self.assertEqual(out.result.heat.unmet_heat_mwth, 0.0)

    def test_ve2_quarter_hour_scales_nonzero_fuel_energy(self):
        scenario = ScenarioConfig(
            name="R05-fuel-duration",
            heat_sources=(),
            gas_engines=(
                GasEngineSpec("VE2", 200.0, 490.0, 100.0, "LNG", _p()),
            ),
            loads=(),
            storages=(_storage(rate=0.0),),
            initial_storage_mwh_lhv={"LNG": 25020.0},
        )
        inp = _input(price=150.0, duration=0.25)
        out = run_hour(
            inp, _demand(inp, heat=0.0, electricity=0.0),
            scenario, {"LNG": 25020.0}, _fuel_step,
        )
        fuel = out.result.fuel[0]
        self.assertAlmostEqual(out.result.power.generation_mw["VE2"], 200.0)
        self.assertAlmostEqual(fuel.consumption_mwh_lhv, 122.5)
        self.assertAlmostEqual(fuel.closing_mwh_lhv, 24897.5)
        self.assertAlmostEqual(out.result.step.duration_h, 0.25)

    def _year(self):
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        return [
            HourlyInput(
                TimeStep(start + timedelta(hours=i), 1.0),
                5.0 + 20.0 * math.sin(2.0 * math.pi * i / 8760.0),
                0.0,
            )
            for i in range(8760)
        ]

    def test_R06_full_year_balances(self):
        inputs = self._year()
        calibration = calibrate_demand(inputs)
        result = run_series(inputs, calibration, s1_v02_scenario("S1a"))
        self.assertEqual(len(result.hours), 8760)
        for hour in result.hours:
            self.assertLess(abs(hour.power.residual_mw), 1e-6)
            self.assertLess(
                abs(hour.demand.heat_mwth
                    - sum(hour.heat.delivered_by_source_mwth.values())
                    - hour.heat.unmet_heat_mwth),
                1e-6,
            )
            for fuel in hour.fuel:
                self.assertLess(abs(fuel.residual_mwh), 1e-6)

    def test_R07_determinism(self):
        inputs = self._year()
        calibration = calibrate_demand(inputs)
        scenario = s1_v02_scenario("S1a")
        first = run_series(inputs, calibration, scenario)
        second = run_series(inputs, calibration, scenario)
        self.assertEqual(first, second)

    def test_linked_load_and_source_electricity_are_separate_ledger_items(self):
        scenario = ScenarioConfig(
            name="linked-load",
            heat_sources=(
                HeatSourceSpec(
                    "linked", 5.0, _p(),
                    electricity_mw_per_mwth=0.5,
                    linked_load_mw=12.5,
                ),
            ),
            gas_engines=(),
            loads=(),
            storages=(),
            initial_storage_mwh_lhv={},
        )
        inp = _input(price=10.0)
        out = run_hour(
            inp, _demand(inp, heat=4.0, electricity=50.0),
            scenario, {},
        )
        ledger = out.result.power.demand_mw
        self.assertAlmostEqual(ledger["linked_linked_load"], 12.5)
        self.assertAlmostEqual(ledger["linked_sahko"], 2.0)
        self.assertAlmostEqual(out.result.power.demand_total_mw, 64.5)

        # The source remains available even when zero heat is dispatched.
        zero = run_hour(
            inp, _demand(inp, heat=0.0, electricity=50.0),
            scenario, {},
        )
        self.assertEqual(zero.result.heat.delivered_by_source_mwth["linked"], 0.0)
        self.assertAlmostEqual(zero.result.power.demand_mw["linked_linked_load"], 12.5)
        self.assertNotIn("linked_sahko", zero.result.power.demand_mw)
        self.assertAlmostEqual(zero.result.power.demand_total_mw, 62.5)

    def test_R05_R01_dispatch_at_quarter_hour(self):
        inp = _input(price=10.0, duration=0.25)
        out = run_hour(
            inp, _demand(inp, heat=100.0, electricity=50.0),
            _scenario(), {"LNG": 25020.0}, _fuel_step,
        )
        r = out.result
        # Power rates and dispatch remain equal to R-01; interval energy scales with 0.25 h.
        self.assertAlmostEqual(r.step.duration_h, 0.25)
        self.assertAlmostEqual(r.heat.delivered_by_source_mwth["pitkalahti"], 3.5)
        self.assertAlmostEqual(r.heat.delivered_by_source_mwth["dc_hp"], 30.0)
        self.assertAlmostEqual(r.heat.delivered_by_source_mwth["sahkokattila"], 60.0)
        self.assertAlmostEqual(r.heat.delivered_by_source_mwth["chp"], 6.5)
        self.assertAlmostEqual(r.power.demand_total_mw, 620.0)
        self.assertAlmostEqual(r.power.demand_mw["dc_hp_sahko"], 10.0)
        self.assertAlmostEqual(r.power.demand_mw["sahkokattila_sahko"], 60.0)
        self.assertAlmostEqual(r.power.generation_mw["chp"], 1.2935)
        self.assertAlmostEqual(r.power.imports_mw, 618.7065)
        self.assertEqual(r.power.exports_mw, 0.0)
        self.assertEqual(r.power.unserved_mw, 0.0)
        self.assertEqual(out.storage_closing_mwh_lhv["LNG"], 25020.0)
        self.assertAlmostEqual(r.fuel[0].consumption_mwh_lhv, 0.0)

    def test_R08_demand_step_mismatch_is_error(self):
        inp = _input()
        other = _input(hour=1)
        with self.assertRaises(ValueError):
            run_hour(inp, _demand(other), _scenario(), {"LNG": 25020.0}, _fuel_step)


if __name__ == "__main__":
    unittest.main()
