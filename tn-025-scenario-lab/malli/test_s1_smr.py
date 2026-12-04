import unittest
from s1_smr import SMRScenario, annual_capital_cost_eur

class SMRTests(unittest.TestCase):
    def test_delivery(self):
        s = SMRScenario(3, 50, 2035, .95, "LDR-50 example")
        self.assertEqual(s.offer(scenario_year=2034, availability=1).available_mwth, 0)
        o = s.offer(scenario_year=2035, availability=1)
        self.assertAlmostEqual(o.available_mwth, 142.5)
        self.assertEqual(o.coupled_electricity_mw, 0)
        self.assertEqual(s.offer(scenario_year=2035, availability=0).available_mwth, 0)

    def test_envelope(self):
        with self.assertRaises(ValueError):
            SMRScenario(4, 50, 2035, 1)
        with self.assertRaises(ValueError):
            SMRScenario(1, float("nan"), 2035, 1)
        self.assertEqual(SMRScenario(0, 50, 2035, 1).offer(
            scenario_year=2035, availability=1).available_mwth, 0)
        self.assertEqual(SMRScenario(4, 37.5, 2035, 1).offer(
            scenario_year=2035, availability=1).available_mwth, 150)

    def test_capital(self):
        self.assertEqual(annual_capital_cost_eur(capex_eur=100e6, rate=0, years=40), 2.5e6)
        self.assertAlmostEqual(annual_capital_cost_eur(capex_eur=100e6, rate=.05, years=40), 5827816.1166, places=2)
