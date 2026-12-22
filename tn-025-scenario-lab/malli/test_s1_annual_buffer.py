"""Tests for s1_annual_buffer (22.12.2026): equivalence, closure, large store, SMR, displacement."""
from __future__ import annotations

import unittest
from datetime import datetime, timedelta, timezone

from core.types import TimeStep
from demand.temperature_demand import DemandPoint, calibrate_demand, calculate_demand
from s1_annual import run_annual_s1
from s1_annual_buffer import HAAPANIEMI_POWER_TO_HEAT_2024, run_annual_s1_buffer
from s1_control import control_hour
from s1_hourly import kuopio_storage_config, kuopio_upper_bound_offers
from test_s1_annual_integration import DATA, read_fmi_inputs


T0 = datetime(2024, 1, 1, tzinfo=timezone.utc)


def points(demands, duration=1.0):
    return [DemandPoint(step=TimeStep(start_utc=T0 + timedelta(hours=i * duration), duration_h=duration),
                        heat_demand_mwth=float(q), electricity_demand_mw=0.0)
            for i, q in enumerate(demands)]


class Equivalence(unittest.TestCase):
    """Default parameters reproduce the locked run_annual_s1 on the 2024 year."""

    @classmethod
    def setUpClass(cls):
        inputs = read_fmi_inputs(DATA)
        cls.year = calculate_demand(inputs, calibrate_demand(inputs))

    def test_defaults_match_locked_function(self):
        for kwargs in ({}, {"charge_surplus_from_haapaniemi": True},
                       {"charge_surplus_from_haapaniemi": True, "heat_centres_offer_mwth": 50.0,
                        "storage_charge_power_mwth": 40.0}):
            old = run_annual_s1(self.year, **kwargs).to_dict()
            new = run_annual_s1_buffer(self.year, **kwargs).to_dict()
            for key, value in old.items():
                self.assertEqual(new[key], value, (kwargs, key))
            self.assertLess(new["annual_balance_residual_mwhth"], 1e-6)

    def test_haapaniemi_total_includes_charge(self):
        s = run_annual_s1_buffer(self.year, charge_surplus_from_haapaniemi=True)
        self.assertGreater(s.haapaniemi_charge_mwhth, 0.0)
        self.assertAlmostEqual(s.haapaniemi_total_heat_mwhth,
                               s.haapaniemi_heat_mwhth + s.haapaniemi_charge_mwhth, places=6)
        self.assertAlmostEqual(s.chp_electricity_mwhe,
                               s.haapaniemi_total_heat_mwhth * HAAPANIEMI_POWER_TO_HEAT_2024, places=6)


class AnalyticLargeStore(unittest.TestCase):
    """Hand-calculable multi-interval cases with a 90 GWh store."""

    def test_smr_charges_flat_and_store_closes(self):
        # 50 MW SMR, Haapaniemi off, heat centres off: SMR covers demand, surplus charges.
        demand = [20.0] * 10 + [120.0] * 5
        s = run_annual_s1_buffer(points(demand), smr_offer_mwth=50.0, haapaniemi_offer_mwth=0.0,
                                 heat_centres_offer_mwth=0.0, storage_energy_capacity_mwhth=90000.0,
                                 storage_charge_power_mwth=85.0, storage_discharge_power_mwth=200.0,
                                 storage_standing_loss_per_h=0.0, opening_storage_mwhth=100.0)
        # Hours 1-10: SMR 20 direct + 30 charge. Hours 11-15: SMR 50 direct, 70 from store.
        self.assertAlmostEqual(s.smr_charge_mwhth, 300.0, places=6)
        self.assertAlmostEqual(s.smr_delivered_mwhth, 10 * 20 + 5 * 50, places=6)
        self.assertAlmostEqual(s.storage_discharge_mwhth, 350.0, places=6)
        self.assertAlmostEqual(s.storage_final_soc_mwhth, 100.0 + 300.0 - 350.0, places=6)
        self.assertAlmostEqual(s.unmet_heat_mwhth, 0.0, places=6)
        self.assertLess(s.annual_balance_residual_mwhth, 1e-6)

    def test_loss_and_half_hour_steps_close(self):
        demand = [10.0] * 8 + [300.0] * 8
        s = run_annual_s1_buffer(points(demand, duration=0.5), smr_offer_mwth=150.0,
                                 haapaniemi_offer_mwth=0.0, heat_centres_offer_mwth=0.0,
                                 storage_energy_capacity_mwhth=90000.0, storage_charge_power_mwth=85.0,
                                 storage_discharge_power_mwth=200.0, storage_standing_loss_per_h=0.001,
                                 opening_storage_mwhth=5000.0)
        self.assertGreater(s.storage_loss_mwhth, 0.0)
        self.assertGreater(s.smr_rejected_mwhth, 0.0)  # 150-10-85 = 55 MW rejected in low hours
        self.assertLess(s.annual_balance_residual_mwhth, 1e-6)
        self.assertLessEqual(s.storage_max_soc_mwhth, 90000.0 + 1e-9)
        self.assertGreaterEqual(s.storage_min_soc_mwhth, -1e-9)

    def test_displacement_respects_reserve_but_deficit_may_use_it(self):
        base = dict(haapaniemi_offer_mwth=100.0, storage_energy_capacity_mwhth=1000.0,
                    storage_discharge_power_mwth=200.0, storage_standing_loss_per_h=0.0,
                    opening_storage_mwhth=500.0)
        # 150 MW demand: heat centres would run 50 MW; store displaces down to the 400 MWh reserve.
        s = run_annual_s1_buffer(points([150.0] * 4), displace_heat_centres_from_storage=True,
                                 storage_reserve_mwhth=400.0, **base)
        self.assertAlmostEqual(s.storage_displacement_mwhth, 100.0, places=6)
        self.assertAlmostEqual(s.storage_final_soc_mwhth, 400.0, places=6)
        self.assertAlmostEqual(s.heat_centres_heat_mwhth, 4 * 50.0 - 100.0, places=6)
        # Heat centres capped at 0: true deficit may draw below the reserve.
        d = run_annual_s1_buffer(points([150.0] * 4), displace_heat_centres_from_storage=True,
                                 storage_reserve_mwhth=400.0, heat_centres_offer_mwth=0.0, **base)
        self.assertAlmostEqual(d.storage_final_soc_mwhth, 500.0 - 200.0, places=6)
        self.assertAlmostEqual(d.unmet_heat_mwhth, 0.0, places=6)

    def test_rejects_opening_above_capacity(self):
        with self.assertRaises(ValueError):
            run_annual_s1_buffer(points([10.0]), opening_storage_mwhth=900.0)


class ControlReserveSemantics(unittest.TestCase):
    """s1_control: reserve limits active cost displacement only; deficit discharge may use it (katselmointi löydös 3)."""

    def test_passive_deficit_may_go_below_reserve(self):
        storage = kuopio_storage_config()
        offers = tuple(o for o in kuopio_upper_bound_offers())
        zero = tuple(o.__class__(source=o.source, available_mwth=0.0, provenance=o.provenance,
                                 electricity_mw_per_mwth=o.electricity_mw_per_mwth) for o in offers)
        costs = {o.source: 50.0 for o in offers}
        p = points([60.0])[0]
        r = control_hour(p, zero, costs, storage=storage, opening_mwh=100.0, future_cost=10.0,
                         spread=0.0, reserve_mwh=80.0, mode="C")
        self.assertAlmostEqual(r["closing_mwh"], 40.0, places=6)
        self.assertAlmostEqual(r["unmet_heat_mw"], 0.0, places=6)


class PriceControl(unittest.TestCase):
    """Causal price rule: CHP charges in high-price hours, store displaces CHP in low-price hours."""

    base = dict(haapaniemi_offer_mwth=100.0, heat_centres_offer_mwth=0.0,
                storage_energy_capacity_mwhth=10000.0, storage_charge_power_mwth=30.0,
                storage_discharge_power_mwth=200.0, storage_standing_loss_per_h=0.0)

    def test_fixed_thresholds_shift_chp_electricity_to_high_prices(self):
        demand = [50.0] * 6
        prices = [200.0, 200.0, 50.0, 50.0, 5.0, 5.0]
        s = run_annual_s1_buffer(points(demand), electricity_price_eur_mwh=prices,
                                 price_high_eur_mwh=150.0, price_low_eur_mwh=10.0, **self.base)
        r = HAAPANIEMI_POWER_TO_HEAT_2024
        # High: CHP 50 direct + 30 charge (2 h) -> 60 MWh stored. Mid: store gives 50, then 10 (CHP 0, 40).
        # Low: store empty, CHP 50 + 50.
        self.assertEqual((s.high_price_hours, s.low_price_hours), (2, 2))
        self.assertAlmostEqual(s.haapaniemi_charge_mwhth, 60.0, places=6)
        self.assertAlmostEqual(s.haapaniemi_displaced_mwhth, 60.0, places=6)
        self.assertAlmostEqual(s.storage_final_soc_mwhth, 0.0, places=6)
        self.assertAlmostEqual(s.haapaniemi_total_heat_mwhth, 300.0, places=6)
        self.assertAlmostEqual(s.chp_electricity_value_eur, r * (80 * 200 * 2 + 40 * 50 + 50 * 5 * 2), places=4)
        self.assertLess(s.annual_balance_residual_mwhth, 1e-6)

    def test_reserve_limits_low_price_displacement(self):
        s = run_annual_s1_buffer(points([50.0] * 2), electricity_price_eur_mwh=[5.0, 5.0],
                                 price_high_eur_mwh=150.0, price_low_eur_mwh=10.0,
                                 opening_storage_mwhth=100.0, storage_reserve_mwhth=70.0, **self.base)
        self.assertAlmostEqual(s.haapaniemi_displaced_mwhth, 30.0, places=6)
        self.assertAlmostEqual(s.storage_final_soc_mwhth, 70.0, places=6)

    def test_electric_boiler_charges_in_low_price_hours(self):
        s = run_annual_s1_buffer(points([50.0] * 2), electricity_price_eur_mwh=[5.0, 300.0],
                                 price_high_eur_mwh=150.0, price_low_eur_mwh=10.0,
                                 electric_boiler_mwth=20.0, **self.base)
        self.assertAlmostEqual(s.electric_boiler_electricity_mwhe, 20.0, places=6)
        self.assertAlmostEqual(s.electric_boiler_cost_eur, 100.0, places=6)
        self.assertLess(s.annual_balance_residual_mwhth, 1e-6)

    def test_rolling_thresholds_need_24h_history(self):
        prices = [5.0] * 23 + [500.0]
        s = run_annual_s1_buffer(points([50.0] * 24), electricity_price_eur_mwh=prices, **self.base)
        self.assertEqual(s.high_price_hours + s.low_price_hours, 0)
        s2 = run_annual_s1_buffer(points([50.0] * 26), electricity_price_eur_mwh=[5.0] * 24 + [500.0, 1.0],
                                  **self.base)
        self.assertEqual(s2.high_price_hours, 1)

    def test_electric_boiler_adder_is_cost_only(self):
        kw = dict(electricity_price_eur_mwh=[5.0, 300.0], price_high_eur_mwh=150.0, price_low_eur_mwh=10.0,
                  electric_boiler_mwth=20.0, **self.base)
        plain = run_annual_s1_buffer(points([50.0] * 2), **kw)
        added = run_annual_s1_buffer(points([50.0] * 2), electric_boiler_adder_eur_mwh=[7.0, 99.0], **kw)
        self.assertAlmostEqual(added.electric_boiler_adder_cost_eur, 140.0, places=6)
        self.assertAlmostEqual(added.electric_boiler_cost_eur, plain.electric_boiler_cost_eur, places=9)
        self.assertAlmostEqual(added.electric_boiler_electricity_mwhe, plain.electric_boiler_electricity_mwhe, places=9)
        flat = run_annual_s1_buffer(points([50.0] * 2), electric_boiler_adder_eur_mwh=7.0, **kw)
        self.assertAlmostEqual(flat.electric_boiler_adder_cost_eur, 140.0, places=6)
        with self.assertRaises(ValueError):
            run_annual_s1_buffer(points([50.0] * 2), electric_boiler_adder_eur_mwh=[7.0], **kw)
        with self.assertRaises(ValueError):
            run_annual_s1_buffer(points([50.0] * 2), electric_boiler_adder_eur_mwh=1.0)

    def test_haapaniemi_outage_series_uses_store_then_heat_centres(self):
        kw = dict(haapaniemi_offer_mwth=100.0, heat_centres_offer_mwth=0.0,
                  storage_energy_capacity_mwhth=60.0, storage_charge_power_mwth=30.0,
                  storage_discharge_power_mwth=200.0, storage_standing_loss_per_h=0.0, opening_storage_mwhth=60.0)
        s = run_annual_s1_buffer(points([50.0] * 3), haapaniemi_offer_series_mwth=[100.0, 0.0, 0.0], **kw)
        # Hour 2: store gives 50 (SOC 60 -> 10); hour 3: store gives 10, 40 unmet.
        self.assertAlmostEqual(s.unmet_heat_mwhth, 40.0, places=6)
        s2 = run_annual_s1_buffer(points([50.0] * 3), haapaniemi_offer_series_mwth=[100.0, 0.0, 0.0],
                                  **{**kw, "heat_centres_offer_mwth": 40.0})
        self.assertAlmostEqual(s2.unmet_heat_mwhth, 0.0, places=6)
        with self.assertRaises(ValueError):
            run_annual_s1_buffer(points([50.0] * 3), haapaniemi_offer_series_mwth=[1.0], **kw)

    def test_displacement_leaves_room_for_deficit_discharge(self):
        # Demand 354 > CHP 300 + heat centres 50: the store already covers 4 MW of deficit.
        # Displacement must not push total discharge past the 200 MW limit.
        s = run_annual_s1_buffer(points([354.0]), haapaniemi_offer_mwth=300.0, heat_centres_offer_mwth=50.0,
                                 storage_energy_capacity_mwhth=12500.0, opening_storage_mwhth=7000.0,
                                 storage_charge_power_mwth=120.0, storage_discharge_power_mwth=200.0,
                                 storage_standing_loss_per_h=0.0, storage_reserve_mwhth=3125.0,
                                 displace_heat_centres_from_storage=True,
                                 electricity_price_eur_mwh=[50.0], price_high_eur_mwh=150.0, price_low_eur_mwh=10.0)
        self.assertAlmostEqual(s.unmet_heat_mwhth, 0.0, places=6)
        self.assertLess(s.annual_balance_residual_mwhth, 1e-6)

    def test_cost_rule_runs_boiler_when_cheaper_than_chp_heat(self):
        # CHP heat cost at fuel 36,2: 36,2*(1+r)/0,9 - r*p. At p=10 the boiler (10 + 5) is cheaper; at p=60 it is not.
        kw = dict(electricity_price_eur_mwh=[10.0, 60.0], price_high_eur_mwh=150.0, price_low_eur_mwh=1.0,
                  electric_boiler_mwth=20.0, chp_fuel_eur_mwh=36.2, electric_boiler_adder_eur_mwh=5.0, **self.base)
        pct = run_annual_s1_buffer(points([50.0] * 2), **kw)
        self.assertAlmostEqual(pct.electric_boiler_heat_mwhth, 0.0, places=6)  # 10 is not a low-price hour here
        cost = run_annual_s1_buffer(points([50.0] * 2), electric_boiler_rule="cost", **kw)
        self.assertEqual(cost.electric_boiler_cheap_hours, 1)
        self.assertGreaterEqual(cost.electric_boiler_heat_mwhth, 20.0 - 1e-6)
        self.assertAlmostEqual(cost.unmet_heat_mwhth, 0.0, places=6)
        self.assertLess(cost.annual_balance_residual_mwhth, 1e-6)
        with self.assertRaises(ValueError):
            run_annual_s1_buffer(points([50.0] * 2), electric_boiler_rule="cost",
                                 **{k: v for k, v in kw.items() if k != "chp_fuel_eur_mwh"})

    def test_price_series_length_checked(self):
        with self.assertRaises(ValueError):
            run_annual_s1_buffer(points([50.0] * 3), electricity_price_eur_mwh=[1.0, 2.0])


class SeasonalTarget(unittest.TestCase):
    """Calendar fill target: below target CHP charges at mid prices and the target blocks displacement."""

    def test_ramp_charges_at_mid_price_and_blocks_displacement(self):
        start = datetime(2024, 10, 15, tzinfo=timezone.utc)  # mid-ramp: target ~ 1/2 of capacity
        pts = [DemandPoint(step=TimeStep(start_utc=start + timedelta(hours=i), duration_h=1.0),
                           heat_demand_mwth=50.0, electricity_demand_mw=0.0) for i in range(4)]
        common = dict(haapaniemi_offer_mwth=100.0, heat_centres_offer_mwth=0.0,
                      storage_energy_capacity_mwhth=1000.0, storage_charge_power_mwth=30.0,
                      storage_discharge_power_mwth=200.0, storage_standing_loss_per_h=0.0,
                      price_high_eur_mwh=150.0, price_low_eur_mwh=10.0, opening_storage_mwhth=100.0)
        mid = run_annual_s1_buffer(pts, electricity_price_eur_mwh=[50.0] * 4, seasonal_target=True, **common)
        self.assertAlmostEqual(mid.target_charge_mwhth, 120.0, places=6)
        off = run_annual_s1_buffer(pts, electricity_price_eur_mwh=[50.0] * 4, **common)
        self.assertAlmostEqual(off.haapaniemi_charge_mwhth, 0.0, places=6)
        low = run_annual_s1_buffer(pts, electricity_price_eur_mwh=[5.0] * 4, seasonal_target=True, **common)
        self.assertAlmostEqual(low.haapaniemi_displaced_mwhth, 0.0, places=6)  # 100 MWh < target, no draw-down
        self.assertLess(low.annual_balance_residual_mwhth, 1e-6)

    def test_no_target_outside_ramp(self):
        pts = points([50.0] * 4)  # January
        s = run_annual_s1_buffer(pts, electricity_price_eur_mwh=[50.0] * 4, seasonal_target=True,
                                 haapaniemi_offer_mwth=100.0, price_high_eur_mwh=150.0, price_low_eur_mwh=10.0)
        self.assertAlmostEqual(s.target_charge_mwhth, 0.0, places=6)

    def test_target_requires_prices(self):
        with self.assertRaises(ValueError):
            run_annual_s1_buffer(points([50.0]), seasonal_target=True)


class ChpFuelRule(unittest.TestCase):
    """High-price CHP charging must cover fuel; stored heat is worthless if SMR heat is being rejected."""

    def test_smr_rejection_raises_breakeven(self):
        common = dict(haapaniemi_offer_mwth=100.0, heat_centres_offer_mwth=0.0, smr_offer_mwth=100.0,
                      storage_energy_capacity_mwhth=1000.0, storage_charge_power_mwth=10.0,
                      storage_standing_loss_per_h=0.0, price_high_eur_mwh=150.0, price_low_eur_mwh=10.0,
                      chp_fuel_eur_mwh=36.2, chp_total_efficiency=0.9)
        # Hours 0-1: SMR surplus 80 MW, only 10 MW chargeable -> rejected. Breakeven with zero heat value ~ 242.7.
        s = run_annual_s1_buffer(points([20.0] * 4), electricity_price_eur_mwh=[50.0, 50.0, 200.0, 300.0], **common)
        self.assertEqual((s.chp_charge_blocked_hours, s.chp_breakeven_charge_hours), (1, 1))

    def test_without_smr_high_price_above_window_median_charges(self):
        s = run_annual_s1_buffer(points([50.0] * 3), electricity_price_eur_mwh=[50.0, 50.0, 200.0],
                                 haapaniemi_offer_mwth=100.0, heat_centres_offer_mwth=0.0,
                                 storage_energy_capacity_mwhth=1000.0, storage_charge_power_mwth=30.0,
                                 storage_standing_loss_per_h=0.0, price_high_eur_mwh=150.0,
                                 price_low_eur_mwh=10.0, chp_fuel_eur_mwh=36.2)
        self.assertEqual((s.chp_charge_blocked_hours, s.chp_breakeven_charge_hours), (0, 1))
        self.assertAlmostEqual(s.haapaniemi_charge_mwhth, 30.0, places=6)
        r = HAAPANIEMI_POWER_TO_HEAT_2024
        self.assertAlmostEqual(s.chp_fuel_cost_eur, (50 + 50 + 80) * (1 + r) / 0.9 * 36.2, places=4)


class SpringDrain(unittest.TestCase):
    def test_ceiling_blocks_chp_charging_in_summer_but_not_smr(self):
        start = datetime(2024, 6, 1, tzinfo=timezone.utc)
        pts = [DemandPoint(step=TimeStep(start_utc=start + timedelta(hours=i), duration_h=1.0),
                           heat_demand_mwth=50.0, electricity_demand_mw=0.0) for i in range(4)]
        common = dict(haapaniemi_offer_mwth=100.0, heat_centres_offer_mwth=0.0,
                      storage_energy_capacity_mwhth=1000.0, storage_charge_power_mwth=30.0,
                      storage_standing_loss_per_h=0.0, storage_reserve_mwhth=100.0, opening_storage_mwhth=200.0,
                      electricity_price_eur_mwh=[300.0] * 4, price_high_eur_mwh=150.0, price_low_eur_mwh=10.0)
        free = run_annual_s1_buffer(pts, **common)
        self.assertAlmostEqual(free.haapaniemi_charge_mwhth, 120.0, places=6)
        capped = run_annual_s1_buffer(pts, spring_drain_month=5, **common)
        self.assertAlmostEqual(capped.haapaniemi_charge_mwhth, 0.0, places=6)
        smr = run_annual_s1_buffer(pts, spring_drain_month=5, smr_offer_mwth=70.0, **common)
        self.assertAlmostEqual(smr.smr_charge_mwhth, 80.0, places=6)


if __name__ == "__main__":
    unittest.main()
