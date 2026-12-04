import unittest
from s1_chemical_storage import ChemicalStorage, engine_output

class ChemicalStorageTests(unittest.TestCase):
    def setUp(self):
        self.s=ChemicalStorage("methanol",100,40,0,20,30)
    def step(self,**kw):
        args=dict(opening_mwh=50,production_mwh=0,delivery_mwh=0,
                  requested_fuel_mwh=30,duration_h=1)
        args.update(kw)
        return self.s.step(**args)
    def test_normal_reserve(self):
        r=self.step()
        self.assertEqual(r["used_mwh"],10)
        self.assertEqual(r["closing_mwh"],40)
    def test_emergency(self):
        r=self.step(emergency=True)
        self.assertEqual(r["used_mwh"],30)
        self.assertEqual(r["reserve_shortfall_mwh"],20)
    def test_charge_limit(self):
        r=self.step(production_mwh=30,delivery_mwh=10,requested_fuel_mwh=0)
        self.assertEqual(r["accepted_mwh"],20)
        self.assertEqual(r["rejected_mwh"],20)
    def test_capacity(self):
        r=self.step(opening_mwh=95,delivery_mwh=20,requested_fuel_mwh=0)
        self.assertEqual(r["closing_mwh"],100)
        self.assertEqual(r["rejected_mwh"],15)
    def test_conservation(self):
        self.s=ChemicalStorage("methane",100,0,.01,20,30)
        r=self.step(production_mwh=15,delivery_mwh=10,duration_h=2)
        self.assertAlmostEqual(50+25-r["rejected_mwh"]-r["loss_mwh"]-r["used_mwh"],r["closing_mwh"])
    def test_invalid(self):
        for v in (-1,float("nan"),float("inf")):
            with self.assertRaises(ValueError):
                self.step(delivery_mwh=v)
        with self.assertRaises(ValueError):
            self.step(duration_h=0)
    def test_engine(self):
        r=engine_output(100,.45,.4)
        self.assertAlmostEqual(r["electricity_mwh"],45)
        self.assertAlmostEqual(r["recoverable_heat_mwh"],40)
        self.assertAlmostEqual(sum(r.values()),100)
        with self.assertRaises(ValueError):
            engine_output(100,.6,.5)
