import unittest
from s1_mass_storage import MassStorage

class MassStorageTests(unittest.TestCase):
    def setUp(self):
        self.s=MassStorage("H2","synthetic",100,40,20,30,0,2,1,5)
    def step(self,**kw):
        a=dict(opening_kg=50,incoming_kg=0,requested_kg=30,duration_h=1)
        a.update(kw)
        return self.s.step(**a)
    def test_reserve(self):
        self.assertEqual(self.step()["supplied_kg"],10)
        self.assertEqual(self.step(emergency=True)["supplied_kg"],30)
    def test_conservation(self):
        r=self.step(incoming_kg=40)
        self.assertAlmostEqual(50+40-r["rejected_kg"]-r["loss_kg"]-r["supplied_kg"],r["closing_kg"])
        self.assertEqual(r["accepted_kg"],20)
        self.assertAlmostEqual(r["auxiliary_mwh"],.075)
    def test_capacity(self):
        self.assertEqual(self.step(opening_kg=95,incoming_kg=20,requested_kg=0)["closing_kg"],100)
    def test_loss(self):
        self.s=MassStorage("CO2","synthetic",100,0,20,30,.1,0,0,0)
        r=self.step(requested_kg=0,duration_h=2)
        self.assertAlmostEqual(r["closing_kg"],40.5)
    def test_invalid(self):
        for v in (-1,float("nan"),float("inf")):
            with self.assertRaises(ValueError):
                self.step(incoming_kg=v)
        with self.assertRaises(ValueError):
            self.step(duration_h=0)
