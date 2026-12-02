"""Acceptance tests B-01…B-10; all inputs are synthetic."""
from __future__ import annotations

import copy
import math
import unittest

from core.types import HeatOffer, ParameterValue, Provenance
from heat.dispatch import dispatch_heat
from heat_balance import (
    HeatBalanceConfig,
    HeatStorageConfig,
    step_heat_balance,
)


def _p():
    return Provenance("A", "Synthetic heat-balance test parameter")


def _pv(value, unit):
    return ParameterValue(value, unit, _p())


def _storage(capacity=100.0, charge=40.0, discharge=40.0, loss=0.0):
    return HeatStorageConfig(
        energy_capacity=_pv(capacity, "MWhth"),
        max_charge_power=_pv(charge, "MWth"),
        max_discharge_power=_pv(discharge, "MWth"),
        standing_loss_rate=_pv(loss, "1/h"),
    )


def _config(storage=None, network=None, charge_priority=()):
    return HeatBalanceConfig(
        storage=storage,
        network_acceptance_limit=network,
        storage_charge_priority=charge_priority,
    )


def _offer(name, available, ratio=0.0, coupled=0.0, fuel=0.0):
    return HeatOffer(
        source=name,
        available_mwth=available,
        provenance=_p(),
        electricity_mw_per_mwth=ratio,
        coupled_electricity_mw=coupled,
        fuel_mw_lhv=fuel,
    )


class HeatBalanceTests(unittest.TestCase):
    def assertClose(self, actual, expected):
        self.assertTrue(math.isclose(actual, expected, rel_tol=0.0, abs_tol=1e-9),
                        f"{actual!r} != {expected!r}")

    def _assert_source_and_system_balances(self, result, demand, offers, opening=0.0):
        self.assertEqual(set(result.base.delivered_by_source_mwth), {o.source for o in offers})
        self.assertEqual(set(result.charge_by_source_mwth), {o.source for o in offers})
        self.assertEqual(set(result.rejected_by_source_mwth), {o.source for o in offers})
        delivered = sum(result.base.delivered_by_source_mwth.values()) + result.storage_discharge_mwth
        self.assertClose(demand, delivered + result.unmet_heat_mwth)
        for offer in offers:
            name = offer.source
            self.assertClose(
                offer.available_mwth,
                result.base.delivered_by_source_mwth[name]
                + result.charge_by_source_mwth[name]
                + result.rejected_by_source_mwth[name],
            )
        if result.storage is not None:
            self.assertClose(
                result.storage.closing_mwhth,
                opening - result.storage.standing_loss_mwhth
                + result.storage.charge_input_mwhth
                - result.storage.discharge_output_mwhth,
            )

    def test_B01_new_source_has_no_benefit_when_base_source_covers_demand(self):
        base_offer = _offer("A", 5.0)
        base = step_heat_balance(5.0, [base_offer], ["A"], config=_config(),
                                  opening_storage_mwhth=0.0)
        new_offer = _offer("B", 60.0, ratio=1.0 / 3.0)
        extended = step_heat_balance(5.0, [base_offer, new_offer], ["A", "B"],
                                     config=_config(), opening_storage_mwhth=0.0)
        self.assertClose(sum(base.base.delivered_by_source_mwth.values()), 5.0)
        self.assertClose(sum(extended.base.delivered_by_source_mwth.values()), 5.0)
        self.assertClose(extended.base.delivered_by_source_mwth["B"], 0.0)
        self.assertClose(extended.rejected_by_source_mwth["B"], 60.0)
        self.assertClose(extended.source_electricity_mw["B"], 0.0)
        self.assertClose(extended.heat_pump_electricity_mw, 0.0)
        self.assertClose(extended.unmet_heat_mwth, 0.0)
        self._assert_source_and_system_balances(extended, 5.0, [base_offer, new_offer])

    def test_B02_annual_energy_surplus_does_not_cover_earlier_peak(self):
        cfg = _config(_storage(50.0, 50.0, 50.0, 0.0), charge_priority=("src",))
        first = step_heat_balance(100.0, [_offer("src", 40.0)], ["src"],
                                  config=cfg, opening_storage_mwhth=0.0)
        second = step_heat_balance(10.0, [_offer("src", 200.0)], ["src"],
                                   config=cfg, opening_storage_mwhth=first.storage.closing_mwhth)
        self.assertClose(first.base.delivered_by_source_mwth["src"], 40.0)
        self.assertClose(first.storage_discharge_mwth, 0.0)
        self.assertClose(first.unmet_heat_mwth, 60.0)
        self.assertClose(first.storage.closing_mwhth, 0.0)
        self.assertClose(second.base.delivered_by_source_mwth["src"], 10.0)
        self.assertClose(second.charge_by_source_mwth["src"], 50.0)
        self.assertClose(second.rejected_by_source_mwth["src"], 140.0)
        self.assertClose(second.storage.closing_mwhth, 50.0)
        self._assert_source_and_system_balances(first, 100.0, [_offer("src", 40.0)])
        self._assert_source_and_system_balances(second, 10.0, [_offer("src", 200.0)],
                                                opening=first.storage.closing_mwhth)

    def test_B03_storage_moves_surplus_and_applies_standing_loss(self):
        cfg = _config(_storage(100.0, 40.0, 40.0, 0.1), charge_priority=("src",))
        first = step_heat_balance(20.0, [_offer("src", 100.0)], ["src"],
                                  config=cfg, opening_storage_mwhth=0.0)
        # Contract fixture: src remains present as a zero-MWth offer in t2.
        second = step_heat_balance(
            50.0, [_offer("src", 0.0)], ["src"], config=cfg,
            opening_storage_mwhth=first.storage.closing_mwhth,
        )
        self.assertClose(first.base.delivered_by_source_mwth["src"], 20.0)
        self.assertClose(first.charge_by_source_mwth["src"], 40.0)
        self.assertClose(first.rejected_by_source_mwth["src"], 40.0)
        self.assertClose(first.storage.closing_mwhth, 40.0)
        self.assertClose(second.storage.standing_loss_mwhth, 4.0)
        self.assertClose(second.storage_discharge_mwth, 36.0)
        self.assertClose(second.unmet_heat_mwth, 14.0)
        self.assertClose(second.storage.closing_mwhth, 0.0)
        self._assert_source_and_system_balances(first, 20.0, [_offer("src", 100.0)])
        self._assert_source_and_system_balances(
            second, 50.0, [_offer("src", 0.0)], opening=40.0
        )

    def test_B04_network_limit_is_aggregate_and_rejected_hp_uses_no_electricity(self):
        offers = [_offer("A", 40.0), _offer("HP4", 40.0, ratio=0.25)]
        result = step_heat_balance(60.0, offers, ["A", "HP4"],
                                   config=_config(network=_pv(50.0, "MWth")),
                                   opening_storage_mwhth=0.0)
        self.assertClose(result.base.delivered_by_source_mwth["A"], 40.0)
        self.assertClose(result.base.delivered_by_source_mwth["HP4"], 10.0)
        self.assertClose(result.rejected_by_source_mwth["HP4"], 30.0)
        self.assertClose(result.network_accepted_mwth, 50.0)
        self.assertClose(result.unmet_heat_mwth, 10.0)
        self.assertClose(result.source_electricity_mw["HP4"], 2.5)
        self.assertClose(result.heat_pump_electricity_mw, 2.5)
        self._assert_source_and_system_balances(result, 60.0, offers)

    def test_B05_network_limit_also_applies_to_storage_charge(self):
        offers = [_offer("HP4", 100.0, ratio=0.25)]
        cfg = _config(_storage(100.0, 50.0, 20.0, 0.0),
                      network=_pv(30.0, "MWth"), charge_priority=("HP4",))
        result = step_heat_balance(10.0, offers, ["HP4"], config=cfg,
                                   opening_storage_mwhth=0.0)
        self.assertClose(result.base.delivered_by_source_mwth["HP4"], 10.0)
        self.assertClose(result.charge_by_source_mwth["HP4"], 20.0)
        self.assertClose(result.rejected_by_source_mwth["HP4"], 70.0)
        self.assertClose(result.network_accepted_mwth, 30.0)
        self.assertClose(result.source_electricity_mw["HP4"], 7.5)
        self.assertClose(result.storage.closing_mwhth, 20.0)
        self._assert_source_and_system_balances(result, 10.0, offers)

    def test_B06_invalid_inputs_are_rejected(self):
        good = [_offer("src", 10.0)]
        cases = [
            ("negative demand", lambda: step_heat_balance(-1.0, good, ["src"], config=_config(),
                                                           opening_storage_mwhth=0.0)),
            ("nan demand", lambda: step_heat_balance(float("nan"), good, ["src"], config=_config(),
                                                      opening_storage_mwhth=0.0)),
            ("infinite duration", lambda: step_heat_balance(1.0, good, ["src"], float("inf"),
                                                             config=_config(), opening_storage_mwhth=0.0)),
            ("nan duration", lambda: step_heat_balance(1.0, good, ["src"], float("nan"),
                                                        config=_config(), opening_storage_mwhth=0.0)),
            ("negative duration", lambda: step_heat_balance(1.0, good, ["src"], -1.0,
                                                             config=_config(), opening_storage_mwhth=0.0)),
            ("zero duration", lambda: step_heat_balance(1.0, good, ["src"], 0.0,
                                                         config=_config(), opening_storage_mwhth=0.0)),
            ("nan opening state", lambda: step_heat_balance(1.0, good, ["src"],
                                                             config=_config(), opening_storage_mwhth=float("nan"))),
            ("infinite opening state", lambda: step_heat_balance(1.0, good, ["src"],
                                                                  config=_config(), opening_storage_mwhth=float("inf"))),
            ("nan offer", lambda: step_heat_balance(1.0, [_offer("src", float("nan"))], ["src"],
                                                     config=_config(), opening_storage_mwhth=0.0)),
            ("negative offer", lambda: step_heat_balance(1.0, [_offer("src", -1.0)], ["src"],
                                                          config=_config(), opening_storage_mwhth=0.0)),
            ("duplicate source", lambda: step_heat_balance(1.0, [good[0], good[0]], ["src", "src"],
                                                            config=_config(), opening_storage_mwhth=0.0)),
            ("incomplete priority", lambda: step_heat_balance(1.0, good, [], config=_config(),
                                                                opening_storage_mwhth=0.0)),
            ("wrong network unit", lambda: step_heat_balance(1.0, good, ["src"],
                                                              config=_config(network=_pv(10.0, "MW")),
                                                              opening_storage_mwhth=0.0)),
            ("negative network", lambda: step_heat_balance(1.0, good, ["src"],
                                                            config=_config(network=_pv(-1.0, "MWth")),
                                                            opening_storage_mwhth=0.0)),
            ("nan network", lambda: step_heat_balance(1.0, good, ["src"],
                                                       config=_config(network=_pv(float("nan"), "MWth")),
                                                       opening_storage_mwhth=0.0)),
            ("wrong storage unit", lambda: step_heat_balance(1.0, good, ["src"],
                config=_config(HeatStorageConfig(
                    energy_capacity=_pv(100.0, "MWh"),
                    max_charge_power=_pv(40.0, "MWth"),
                    max_discharge_power=_pv(40.0, "MWth"),
                    standing_loss_rate=_pv(0.0, "1/h"),
                )), opening_storage_mwhth=0.0)),
            ("negative storage capacity", lambda: step_heat_balance(1.0, good, ["src"],
                config=_config(HeatStorageConfig(
                    energy_capacity=_pv(-1.0, "MWhth"),
                    max_charge_power=_pv(40.0, "MWth"),
                    max_discharge_power=_pv(40.0, "MWth"),
                    standing_loss_rate=_pv(0.0, "1/h"),
                )), opening_storage_mwhth=0.0)),
            ("negative standing loss", lambda: step_heat_balance(1.0, good, ["src"],
                config=_config(HeatStorageConfig(
                    energy_capacity=_pv(100.0, "MWhth"),
                    max_charge_power=_pv(40.0, "MWth"),
                    max_discharge_power=_pv(40.0, "MWth"),
                    standing_loss_rate=_pv(-0.1, "1/h"),
                )), opening_storage_mwhth=0.0)),
            ("opening above capacity", lambda: step_heat_balance(1.0, good, ["src"],
                                                                  config=_config(_storage(10.0)),
                                                                  opening_storage_mwhth=11.0)),
            ("loss × duration > 1", lambda: step_heat_balance(1.0, good, ["src"], 2.0,
                                                               config=_config(_storage(loss=0.75)),
                                                               opening_storage_mwhth=10.0)),
            ("unknown charge source", lambda: step_heat_balance(1.0, good, ["src"],
                                                                 config=_config(_storage(), charge_priority=("missing",)),
                                                                 opening_storage_mwhth=0.0)),
            ("zero CHP offer with coupling", lambda: step_heat_balance(
                0.0, [_offer("chp", 0.0, coupled=1.0)], ["chp"],
                config=_config(), opening_storage_mwhth=0.0)),
            ("storage disabled with nonzero opening", lambda: step_heat_balance(
                1.0, good, ["src"], config=_config(), opening_storage_mwhth=1.0)),
            ("storage disabled with charge priority", lambda: step_heat_balance(
                1.0, good, ["src"], config=_config(charge_priority=("src",)),
                opening_storage_mwhth=0.0)),
            ("duplicate charge priority", lambda: step_heat_balance(
                1.0, good, ["src"], config=_config(_storage(), charge_priority=("src", "src")),
                opening_storage_mwhth=0.0)),
        ]
        for name, run in cases:
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    run()

    def test_B07_half_hour_uses_energy_not_power_as_storage_state(self):
        cfg = _config(_storage(100.0, 0.0, 20.0, 0.2))
        result = step_heat_balance(50.0, [_offer("src", 10.0)], ["src"], 0.5,
                                   config=cfg, opening_storage_mwhth=30.0)
        self.assertClose(result.base.delivered_by_source_mwth["src"], 10.0)
        self.assertClose(result.storage.standing_loss_mwhth, 3.0)
        self.assertClose(result.storage_discharge_mwth, 20.0)
        self.assertClose(result.unmet_heat_mwth, 20.0)
        self.assertClose(result.storage.closing_mwhth, 17.0)
        self._assert_source_and_system_balances(result, 50.0, [_offer("src", 10.0)],
                                                opening=30.0)

    def test_B08_deterministic_and_does_not_mutate_inputs(self):
        cfg = _config(_storage(100.0, 40.0, 40.0, 0.1), charge_priority=("src",))
        offers = [_offer("src", 100.0)]
        zero_offer = [_offer("src", 0.0)]
        original_offers = copy.deepcopy(offers)

        def run_two_intervals():
            first = step_heat_balance(20.0, offers, ["src"], config=cfg,
                                      opening_storage_mwhth=0.0)
            second = step_heat_balance(50.0, zero_offer, ["src"], config=cfg,
                                       opening_storage_mwhth=first.storage.closing_mwhth)
            return first, second

        series_one = run_two_intervals()
        series_two = run_two_intervals()
        self.assertEqual(series_one, series_two)
        self.assertEqual(offers, original_offers)
        self.assertClose(series_one[0].storage.closing_mwhth, 40.0)
        self.assertClose(series_one[1].storage.closing_mwhth, 0.0)

        # Independent B-03 t1 calls start from the same explicit E0, not hidden state.
        self.assertEqual(series_one[0], run_two_intervals()[0])

        # B-07 is deterministic as well, including its non-hourly duration.
        half_hour_config = _config(_storage(100.0, 0.0, 20.0, 0.2))
        half_hour_offers = [_offer("src", 10.0)]
        half_one = step_heat_balance(
            50.0, half_hour_offers, ["src"], 0.5,
            config=half_hour_config, opening_storage_mwhth=30.0,
        )
        half_two = step_heat_balance(
            50.0, half_hour_offers, ["src"], 0.5,
            config=half_hour_config, opening_storage_mwhth=30.0,
        )
        self.assertEqual(half_one, half_two)
        self.assertClose(half_one.storage.closing_mwhth, 17.0)

    def test_float_rounding_reproduction_unmet_residual_is_zero(self):
        offers = [
            _offer("s0", 15.77),
            _offer("s1", 6.66),
            _offer("s2", 40.0),
            _offer("s3", 49.46),
            _offer("s4", 44.3),
        ]
        cfg = _config(
            _storage(87.4, 40.0, 40.0, 0.0),
            charge_priority=("s3", "s1"),
        )
        result = step_heat_balance(
            84.247, offers, ["s0", "s1", "s2", "s3", "s4"], 0.5,
            config=cfg, opening_storage_mwhth=37.11,
        )
        self.assertClose(result.unmet_heat_mwth, 0.0)
        self.assertClose(result.storage_discharge_mwth, 0.0)
        self.assertGreater(result.storage.charge_input_mwhth, 0.0)
        self._assert_source_and_system_balances(result, 84.247, offers, opening=37.11)

    def test_float_rounding_reproduction_does_not_charge_and_discharge(self):
        offers = [
            _offer("s0", 3.879),
            _offer("s1", 27.846),
            _offer("s2", 49.61),
        ]
        cfg = _config(
            _storage(96.1, 40.0, 40.0, 0.0),
            charge_priority=("s1", "s2"),
        )
        result = step_heat_balance(
            73.344, offers, ["s0", "s1", "s2"], 0.5,
            config=cfg, opening_storage_mwhth=18.67,
        )
        self.assertClose(result.unmet_heat_mwth, 0.0)
        self.assertClose(result.storage_discharge_mwth, 0.0)
        self.assertGreater(result.storage.charge_input_mwhth, 0.0)
        self.assertClose(result.storage.discharge_output_mwhth, 0.0)
        self._assert_source_and_system_balances(result, 73.344, offers, opening=18.67)

    def test_float_rounding_network_limit_residual_does_not_charge_while_discharging(self):
        offers = [
            _offer("s0", 18.327),
            _offer("s1", 63.8),
            _offer("s2", 50.027),
            _offer("s3", 4.8),
        ]
        cfg = _config(
            _storage(216.3, 26.63, 41.86, 0.01),
            network=_pv(62.27, "MWth"),
            charge_priority=("s2", "s3", "s1", "s0"),
        )
        result = step_heat_balance(
            82.4742, offers, ["s2", "s3", "s1", "s0"], 0.5,
            config=cfg, opening_storage_mwhth=12.726,
        )
        self.assertClose(result.network_accepted_mwth, 62.27)
        self.assertClose(result.storage.charge_input_mwhth, 0.0)
        self.assertGreater(result.storage.discharge_output_mwhth, 0.0)
        self.assertEqual(result.storage.charge_input_mwhth, 0.0)
        self._assert_source_and_system_balances(
            result, 82.4742, offers, opening=12.726
        )

    def test_float_rounding_discharge_is_bounded_in_energy_units(self):
        offers = [_offer("s0", 10.4)]
        cfg = _config(_storage(5.05, 24.0, 54.93, 0.01))
        result = step_heat_balance(
            174.0609, offers, ["s0"], 1.0 / 3.0,
            config=cfg, opening_storage_mwhth=3.867,
        )
        self.assertClose(
            result.storage.discharge_output_mwhth,
            result.storage.opening_mwhth - result.storage.standing_loss_mwhth,
        )
        self.assertEqual(result.storage.closing_mwhth, 0.0)
        self.assertGreater(result.storage_discharge_mwth, 0.0)
        self.assertEqual(result.storage.charge_input_mwhth, 0.0)
        self._assert_source_and_system_balances(
            result, 174.0609, offers, opening=3.867
        )

    def test_B09_storage_off_matches_existing_heat_dispatch(self):
        fixtures = [
            (40.0, [_offer("dc_hp", 60.0, ratio=1.0 / 3.0)], ["dc_hp"]),
            (100.0, [_offer("chp", 50.0, coupled=10.0, fuel=100.0),
                     _offer("hp", 60.0, ratio=1.0 / 3.0)], ["chp", "hp"]),
            (0.0, [_offer("hp", 60.0, ratio=1.0 / 3.0)], ["hp"]),
            (100.0, [_offer("chp", 40.0), _offer("hp", 30.0, ratio=1.0 / 3.0)],
             ["chp", "hp"]),
            (50.0, [_offer("A", 40.0), _offer("B", 40.0)], ["A", "B"]),
            (50.0, [_offer("A", 40.0), _offer("B", 40.0)], ["B", "A"]),
        ]
        for demand, offers, priority in fixtures:
            with self.subTest(demand=demand, priority=priority):
                old = dispatch_heat(demand, offers, priority)
                new = step_heat_balance(demand, offers, priority, config=_config(),
                                        opening_storage_mwhth=0.0)
                self.assertEqual(dict(new.base.delivered_by_source_mwth),
                                 dict(old.delivered_by_source_mwth))
                self.assertEqual(dict(new.rejected_by_source_mwth),
                                 dict(old.rejected_by_source_mwth))
                self.assertClose(new.base.unmet_heat_mwth, old.unmet_heat_mwth)
                self.assertClose(new.heat_pump_electricity_mw,
                                 old.heat_pump_electricity_mw)
                self.assertIsNone(new.storage)

    def test_B10_only_explicitly_prioritized_source_can_charge(self):
        offers = [_offer("A", 50.0), _offer("B", 50.0)]
        cfg = _config(_storage(100.0, 40.0, 0.0, 0.0), charge_priority=("B",))
        result = step_heat_balance(0.0, offers, ["A", "B"], config=cfg,
                                   opening_storage_mwhth=0.0)
        self.assertClose(result.charge_by_source_mwth["A"], 0.0)
        self.assertClose(result.charge_by_source_mwth["B"], 40.0)
        self.assertClose(result.rejected_by_source_mwth["A"], 50.0)
        self.assertClose(result.rejected_by_source_mwth["B"], 10.0)
        self.assertClose(result.storage.closing_mwhth, 40.0)
        self.assertClose(result.network_accepted_mwth, 40.0)
        self._assert_source_and_system_balances(result, 0.0, offers)


if __name__ == "__main__":
    unittest.main()
