import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_k_paatos as k  # noqa: E402


class H1(unittest.TestCase):
    def test_conflict_rule_and_share(self):
        r = k.h1(k.Registry())
        self.assertEqual(len(r["combos"]), 30)
        for c in r["combos"]:
            self.assertEqual(c["conflict"], 2035 - c["lead_y"] < c["licence_year"])
        self.assertAlmostEqual(r["conflict_share"], 10 / 30, places=3)


class Dispatch(unittest.TestCase):
    def test_merit_order_and_deficit(self):
        u = {"S": dict(th=50, el=0, kind="smr"), "C": dict(th=100, el=50, kind="chp"),
             "R": dict(th=30, el=0, kind="reserve")}
        d, gap, _ = k.dispatch(u, 200, 1, set(), 0)
        self.assertEqual((d["S"], d["C"], d["R"]), (50, 100, 30))
        self.assertEqual(gap, 20)

    def test_engine_fuel_limit(self):
        u = {"M": dict(th=10, el=10, kind="engine", fuel_per_th=2.0)}
        d, gap, fuel = k.dispatch(u, 10, 1, set(), 8.0)
        self.assertEqual(d["M"], 4.0)
        self.assertEqual(fuel, 8.0)
        self.assertEqual(gap, 6.0)

    def test_seasonal_unit_off_in_summer(self):
        u = {"X": dict(th=50, el=0, kind="ext_season")}
        self.assertEqual(k.dispatch(u, 40, 7, {1}, 0)[1], 40)


if __name__ == "__main__":
    unittest.main()
