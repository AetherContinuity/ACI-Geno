import unittest
from datetime import datetime, timezone, timedelta

from types import MappingProxyType
from core.types import (
    Demand, FuelState, HeatDispatch, HeatOffer, HourlyInput,
    ParameterValue, PowerLedger, Provenance, TimeStep,
)


class CoreTypeTests(unittest.TestCase):
    def setUp(self):
        self.provenance = Provenance(
            state="A", description="Unit-test assumption",
            uncertainty="Synthetic test value",
        )

    def test_provenance_rejects_unknown_state(self):
        with self.assertRaises(ValueError):
            Provenance(state="X", description="bad")

    def test_provenance_requires_description(self):
        with self.assertRaises(ValueError):
            Provenance(state="O", description=" ")

    def test_parameter_value_requires_unit(self):
        with self.assertRaises(ValueError):
            ParameterValue(3.0, "", self.provenance)

    def test_timestep_requires_timezone(self):
        with self.assertRaises(ValueError):
            TimeStep(datetime(2026, 12, 2, 12, 0))

    def test_timestep_requires_utc(self):
        helsinki = timezone(timedelta(hours=2))
        with self.assertRaises(ValueError):
            TimeStep(datetime(2026, 12, 2, 12, 0, tzinfo=helsinki))

    def test_timestep_accepts_utc_and_non_hour_duration(self):
        step = TimeStep(datetime(2026, 12, 2, tzinfo=timezone.utc), 0.25)
        self.assertEqual(step.duration_h, 0.25)

    def test_timestep_rejects_non_finite_and_non_positive_duration(self):
        invalid_durations = (
            float("nan"),
            float("inf"),
            float("-inf"),
            0.0,
            -0.25,
        )

        for duration in invalid_durations:
            with self.subTest(duration=duration):
                with self.assertRaisesRegex(
                    ValueError,
                    "duration_h must be finite and positive",
                ):
                    TimeStep(
                        datetime(2026, 12, 2, tzinfo=timezone.utc),
                        duration,
                    )

    def test_demand_rejects_negative_values(self):
        with self.assertRaises(ValueError):
            Demand(electricity_mw=-1.0, heat_mwth=10.0)

    def test_heat_offer_rejects_negative_capacity(self):
        with self.assertRaises(ValueError):
            HeatOffer("DC", -1.0, self.provenance)

    def test_heat_dispatch_rejects_negative_pump_power(self):
        with self.assertRaises(ValueError):
            HeatDispatch({}, {}, 0.0, -0.1)

    def test_power_ledger_residual(self):
        ledger = PowerLedger(
            generation_mw={"CHP": 10.0},
            demand_mw={"base": 8.0, "heat_pump": 1.0},
            imports_mw=0.0,
            exports_mw=1.0,
        )
        self.assertAlmostEqual(ledger.residual_mw, 0.0)

    def test_fuel_balance_residual(self):
        state = FuelState("LNG", 100.0, 20.0, 35.0, 85.0)
        self.assertAlmostEqual(state.residual_mwh, 0.0)


if __name__ == "__main__":
    unittest.main()
