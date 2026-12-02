# fuel/test_storage.py
"""Rajapintasopimuksen testit F-01–F-09."""
import unittest

from core.types import Provenance
from fuel.storage import (
    StorageConfig,
    delivery_rate,
    step_storage,
)

TOL = 1e-9


class StorageTests(unittest.TestCase):
    def make_config(self, capacity=25020.0, rate=490.0, name="LNG"):
        provenance = Provenance("A", "Testisyöte")
        return StorageConfig(
            fuel_name=name,
            capacity_mwh_lhv=capacity,
            delivery_rate_mwh_per_h=rate,
            provenance={
                "capacity_mwh_lhv": provenance,
                "delivery_rate_mwh_per_h": provenance,
            },
        )

    def check_step(
        self, result, deliveries, requested, consumption, closing,
        served, offset=None,
    ):
        pairs = (
            (result.state.deliveries_mwh_lhv, deliveries),
            (result.requested_mwh_lhv, requested),
            (result.state.consumption_mwh_lhv, consumption),
            (result.state.closing_mwh_lhv, closing),
            (result.served_fraction, served),
        )
        for actual, expected in pairs:
            self.assertAlmostEqual(actual, expected, delta=TOL)
        if offset is None:
            self.assertIsNone(result.depleted_offset_h)
        else:
            self.assertAlmostEqual(
                result.depleted_offset_h, offset, delta=TOL
            )

    def test_f01_full_storage(self):
        # Käsin: min(490, 0)=0; kulutus 490; 25020-490=24530.
        result = step_storage(25020.0, 490.0, self.make_config())
        self.check_step(result, 0.0, 490.0, 490.0, 24530.0, 1.0)
        self.assertEqual(result.state.fuel_name, "LNG")

    def test_f02_balance(self):
        # Käsin: täydennys min(490, 490)=490; saldo 24530+490-490=24530.
        result = step_storage(24530.0, 490.0, self.make_config())
        self.check_step(result, 490.0, 490.0, 490.0, 24530.0, 1.0)

    def test_f03_blockade(self):
        # Käsin: 51*490=24990 ja 25020-24990=30. Väli 52: 30/490
        # = 0,061224489795918366; väli 53: kulutus ja served ovat 0.
        config = self.make_config(rate=0.0)
        opening = 25020.0
        for interval in range(1, 54):
            result = step_storage(opening, 490.0, config)
            if interval <= 51:
                closing = 25020.0 - interval * 490.0
                self.check_step(
                    result, 0.0, 490.0, 490.0, closing, 1.0
                )
            elif interval == 52:
                expected = 0.061224489795918366
                self.check_step(
                    result, 0.0, 490.0, 30.0, 0.0, expected, expected
                )
                self.assertEqual(result.state.closing_mwh_lhv, 0.0)
            else:
                self.check_step(
                    result, 0.0, 490.0, 0.0, 0.0, 0.0
                )
            opening = result.state.closing_mwh_lhv

    def test_f04_quarter_hour(self):
        # Käsin: 490*0,25=122,5; saldo 1000+122,5-122,5=1000.
        result = step_storage(
            1000.0, 490.0, self.make_config(), duration_h=0.25
        )
        self.check_step(
            result, 122.5, 122.5, 122.5, 1000.0, 1.0
        )

    def test_f05_capacity_limit(self):
        # Käsin: min(490, 25020-24800)=220; pyyntö 0; loppu 25020.
        result = step_storage(24800.0, 0.0, self.make_config())
        self.check_step(result, 220.0, 0.0, 0.0, 25020.0, 0.0)

    def test_f06_delivery_rate_helper(self):
        # Käsin: 2*245=490,0 ja 0*245=0,0.
        self.assertAlmostEqual(delivery_rate(2, 245), 490.0, delta=TOL)
        self.assertAlmostEqual(delivery_rate(0, 245), 0.0, delta=TOL)

    def test_f07_errors(self):
        # Käsin määrätty odotus: jokainen virhesyöte antaa ValueErrorin.
        valid = self.make_config()
        cases = (
            ("capacity_nan", lambda: self.make_config(capacity=float("nan"))),
            ("rate_inf", lambda: self.make_config(rate=float("inf"))),
            ("negative_capacity", lambda: self.make_config(capacity=-1.0)),
            ("negative_rate", lambda: self.make_config(rate=-1.0)),
            ("empty_name", lambda: self.make_config(name="")),
            ("blank_name", lambda: self.make_config(name="   ")),
            ("opening_nan", lambda: step_storage(float("nan"), 0.0, valid)),
            ("negative_opening", lambda: step_storage(-1.0, 0.0, valid)),
            ("opening_over_capacity", lambda: step_storage(25021.0, 0.0, valid)),
            ("request_inf", lambda: step_storage(0.0, float("inf"), valid)),
            ("negative_request", lambda: step_storage(0.0, -1.0, valid)),
            ("zero_duration", lambda: step_storage(0.0, 0.0, valid, 0.0)),
            ("negative_duration", lambda: step_storage(0.0, 0.0, valid, -1.0)),
            ("nan_duration", lambda: step_storage(0.0, 0.0, valid, float("nan"))),
            ("inf_duration", lambda: step_storage(0.0, 0.0, valid, float("inf"))),
            ("trucks_nan", lambda: delivery_rate(float("nan"), 245.0)),
            ("negative_truck_energy", lambda: delivery_rate(2.0, -245.0)),
        )
        for name, action in cases:
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    action()

    def test_f08_balance(self):
        # Käsin: opening+deliveries-consumption-closing=0 jokaisella
        # välillä; core/types.py:137-140 laskee saman residualin.
        config = self.make_config()
        results = [
            step_storage(25020.0, 490.0, config),
            step_storage(24530.0, 490.0, config),
            step_storage(1000.0, 490.0, config, 0.25),
            step_storage(24800.0, 0.0, config),
        ]
        blockade = self.make_config(rate=0.0)
        opening = 25020.0
        for _ in range(53):
            result = step_storage(opening, 490.0, blockade)
            results.append(result)
            opening = result.state.closing_mwh_lhv
        for index, result in enumerate(results):
            with self.subTest(step=index):
                self.assertAlmostEqual(
                    result.state.residual_mwh, 0.0, delta=TOL
                )
                self.assertGreaterEqual(result.state.closing_mwh_lhv, 0.0)

    def test_f09_determinism(self):
        # Käsin: molemmissa 122,5 täydennystä ja kulutusta sekä
        # closing 24800; samat dataclass-kentät ovat tasan yhtä suuret.
        config = self.make_config()
        first = step_storage(24800.0, 490.0, config, 0.25)
        second = step_storage(24800.0, 490.0, config, 0.25)
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
