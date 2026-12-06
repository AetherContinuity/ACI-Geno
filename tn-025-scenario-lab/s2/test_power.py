import unittest
from power import balance_power

class PowerTests(unittest.TestCase):
    def test_deficit(self):
        r=balance_power(demand_mw=100,generation_mw=65,import_limit_mw=10,export_limit_mw=0)
        self.assertEqual((r.imported_mw,r.served_mw,r.unmet_mw),(10,75,25))
    def test_island(self):
        r=balance_power(demand_mw=100,generation_mw=65,import_limit_mw=0,export_limit_mw=0)
        self.assertEqual(r.unmet_mw,35)
    def test_surplus(self):
        r=balance_power(demand_mw=20,generation_mw=65,import_limit_mw=0,export_limit_mw=10)
        self.assertEqual((r.exported_mw,r.curtailed_mw),(10,35))
    def test_conservation(self):
        for d in (0,20,100):
            for g in (0,65,150):
                r=balance_power(demand_mw=d,generation_mw=g,import_limit_mw=10,export_limit_mw=5)
                self.assertAlmostEqual(g+r.imported_mw,r.served_mw+r.exported_mw+r.curtailed_mw)
                self.assertAlmostEqual(d,r.served_mw+r.unmet_mw)
    def test_invalid(self):
        for v in (-1,float('nan'),float('inf'),True):
            with self.assertRaises(ValueError):
                balance_power(demand_mw=v,generation_mw=0,import_limit_mw=0,export_limit_mw=0)
