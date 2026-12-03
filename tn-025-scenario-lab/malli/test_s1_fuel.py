import unittest
from s1_fuel import Inventory, prepare, limit_offers, settle, used_fuel
from s1_chp_units import unit_offers

class FuelTests(unittest.TestCase):
    def test_chain(self):
        opening = Inventory(100,50,20)
        delivery = Inventory(20,10,5)
        ready, loss = prepare(opening,delivery,duration_h=1,chipping_mw=40,yield_fraction=.9)
        self.assertEqual(ready,Inventory(80,96,25))
        closing = settle(ready,chip_use=80,oil_use=10)
        self.assertAlmostEqual(sum(vars(opening).values())+sum(vars(delivery).values()),
            sum(vars(closing).values())+90+loss)
    def test_shared_chp(self):
        offers = limit_offers(unit_offers(),available_mwh=350,duration_h=1)
        self.assertAlmostEqual(sum(o.fuel_mw_lhv for o in offers),350)
        self.assertAlmostEqual(offers[0].available_mwth,200)
        self.assertAlmostEqual(offers[1].available_mwth,100*70/180)
        use = used_fuel(offers,{o.source:o.available_mwth for o in offers},1)
        self.assertAlmostEqual(settle(Inventory(0,350,0),chip_use=use,oil_use=0).chips,0)
    def test_empty(self):
        offers = limit_offers(unit_offers(),available_mwh=0,duration_h=1)
        self.assertTrue(all(o.available_mwth==0 for o in offers))
        with self.assertRaises(ValueError):
            settle(Inventory(0,0,0),chip_use=1,oil_use=0)
