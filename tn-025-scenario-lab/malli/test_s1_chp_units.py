import unittest
from s1_chp_units import unit_offers, unit_heat_cost

class UnitTests(unittest.TestCase):
    def test_cost(self):
        hp2,hp3=unit_offers()
        for offer,expected in ((hp2,52.4),(hp3,67.8)):
            self.assertAlmostEqual(unit_heat_cost(offer,fuel_eur_mwh=30,
                taxable_co2_t_per_mwh_fuel=.2,ets_eur_t=80,other_eur_mwhth=5,
                electricity_revenue_eur_mwh=40),expected)
    def test_exit(self):
        hp2,hp3=unit_offers(hp2_availability=0,hp3_variant="card")
        self.assertEqual(hp2.available_mwth,0)
        self.assertEqual(hp3.fuel_mw_lhv,159)
