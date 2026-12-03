import unittest
from s1_waste_heat import volaghy_offer, mustakorpi_offer

class WasteHeatTests(unittest.TestCase):
    def test_volaghy(self):
        self.assertEqual(volaghy_offer(operating_fraction=1).available_mwth, 80)
        self.assertEqual(volaghy_offer(operating_fraction=0).available_mwth, 0)
    def test_pump(self):
        o = mustakorpi_offer(operating_fraction=1, recovered_fraction=.5, cop=3, pump_limit_mwe=30)
        self.assertEqual(o.available_mwth, 90)
        self.assertEqual(o.available_mwth*o.electricity_mw_per_mwth, 30)
        with self.assertRaises(ValueError):
            mustakorpi_offer(operating_fraction=1, recovered_fraction=.5, cop=1, pump_limit_mwe=30)
