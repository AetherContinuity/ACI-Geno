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


import v04  # noqa: E402
from datetime import datetime, timezone  # noqa: E402


class V04Units(unittest.TestCase):
    def setUp(self):
        self.reg = k.Registry()
        self.st = dict(mustakorpi=False, volaghy=False, smr="ajallaan", recovery=0.0)

    def test_variants_and_components(self):
        u = k.units(self.reg, "P7s-50", self.st)
        self.assertEqual(sum(1 for x in u.values() if x["kind"] == "smr"), 1)
        self.assertIn("Hakekattila", u)
        self.assertIn("PtX", u)
        self.assertEqual(sum(1 for x in k.units(self.reg, "P3-150", self.st).values() if x["kind"] == "smr"), 3)
        p0 = k.units(self.reg, "P0", self.st)
        self.assertEqual(set(p0), {"HP3", "Sähkökattila", "Varakattilat"})
        oil = k.units(self.reg, "P6o", self.st)["M1"]
        self.assertEqual(oil["fuel"], "oil")
        self.assertAlmostEqual(oil["el_eff"], self.reg.get("df_oil_el_eff"))

    def test_v03_names_unchanged(self):
        self.assertIn("HP2", k.units(self.reg, "P1", self.st))
        self.assertEqual(sum(1 for x in k.units(self.reg, "P2", self.st).values() if x["kind"] == "smr"), 3)

    def test_lowgrade_fraction(self):
        self.assertAlmostEqual(v04.lowgrade_fraction(self.reg, 1), 0.1)
        self.assertAlmostEqual(v04.lowgrade_fraction(self.reg, 7), 1 / 3)

    def test_smr_capex(self):
        r = self.reg
        self.assertEqual(v04.smr_capex(r, "P2-50", "low"), r.get("smr_series_capex_eur", "low"))
        self.assertEqual(v04.smr_capex(r, "P2-150", "high"), r.get("smr_foak_capex_eur", "high") + r.get("smr_series_capex_eur", "high"))

    def test_power_led_engines_dump_heat(self):
        # kysyntä katettu SMR:llä, korkea hinta -> moottorit ajavat sähköä, lämpö hukataan
        u = {"SMR1": dict(th=50, el=0, kind="smr"),
             "M1": dict(th=10, el=10, kind="engine", fuel_per_th=2.0, fuel="gas", el_eff=0.5)}
        t = datetime(2024, 7, 1, tzinfo=timezone.utc)
        r = v04.simulate(self.reg, "P6", u, [(t, 40.0, 0.0)], {t: 1000.0}, 2025, "low", 39.0)
        self.assertAlmostEqual(r["dumped_engine_heat_mwh"], 10.0)
        self.assertGreater(r["engine_power_only_mwh_el"], 0)
        self.assertAlmostEqual(r["unabsorbed_by_source"]["SMR"], 10.0)
        r2 = v04.simulate(self.reg, "P6", u, [(t, 40.0, 0.0)], {t: 10.0}, 2025, "low", 39.0)
        self.assertEqual(r2["dumped_engine_heat_mwh"], 0.0)


class M2V05(unittest.TestCase):
    def test_engines_run_for_power_and_dump_surplus(self):
        u = {"C": dict(th=100, el=50, kind="chp"), "B": dict(th=200, el=0, kind="hob", fuel_per_th=1.0),
             "M": dict(th=20, el=20, kind="engine", fuel_per_th=2.0),
             "E": dict(th=60, el=-60, kind="eboiler"), "R": dict(th=300, el=0, kind="reserve")}
        d, gap, dumped, fuel = k.dispatch_m2_v05(u, 110, 1, set(), True)
        self.assertEqual((d["C"], d["M"], d["B"], gap), (100, 20, 0, 0))
        self.assertEqual((dumped, fuel), (10, 40))
        d, gap, dumped, _ = k.dispatch_m2_v05(u, 400, 1, set(), False)
        self.assertEqual((d["C"], d["B"], d["R"], d["E"], d["M"] if "M" in d else 0), (100, 200, 100, 0, 0))

    def test_eboiler_last(self):
        u = {"R": dict(th=50, el=0, kind="reserve"), "E": dict(th=60, el=-60, kind="eboiler")}
        d, gap, _, _ = k.dispatch_m2_v05(u, 80, 1, set(), False)
        self.assertEqual((d["R"], d["E"], gap), (50, 30, 0))


if __name__ == "__main__":
    unittest.main()
