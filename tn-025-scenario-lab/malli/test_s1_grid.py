import unittest
from s1_grid import GridInterface, shared_heat_power

class GridTests(unittest.TestCase):
    def test_unknown(self):
        r = GridInterface("Mustakorpi").assess(loads_mw={"dc":500},
            generation_mw={}, year=2035)
        self.assertEqual(r["import_status"], "unknown")
        self.assertIsNone(r["import_shortfall_mw"])
    def test_limits(self):
        g = GridInterface("example",200,100,2028)
        for year, contingency, expected in ((2027,False,300),(2035,False,100),(2035,True,200)):
            r = g.assess(loads_mw={"dc":500}, generation_mw={"gas":200},
                year=year, contingency=contingency)
            self.assertEqual(r["import_shortfall_mw"],expected)
    def test_shared(self):
        self.assertEqual(shared_heat_power(available_mwe=60, boiler_requested_mwe=60,
            pump_requested_mwe=30, priority=("pump","boiler")),{"pump":30,"boiler":30})
    def test_invalid(self):
        with self.assertRaises(ValueError):
            GridInterface("x",float("nan"))
