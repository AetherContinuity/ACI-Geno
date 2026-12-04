import unittest
from s1_synthesis import Synthesis

class SynthesisTests(unittest.TestCase):
    def run_case(self,product="CH3OH",**kw):
        s=Synthesis(product,100,.2,.5,1)
        a=dict(hydrogen_kg=100,co2_kg=1000,product_headroom_kg=100,
               requested_kg=100,duration_h=1)
        a.update(kw)
        return s.step(**a)
    def test_mass(self):
        for p in ("CH3OH","CH4"):
            r=self.run_case(p)
            self.assertAlmostEqual(r["hydrogen_used_kg"]+r["co2_used_kg"],
                                   r["produced_kg"]+r["water_kg"])
    def test_hydrogen(self):
        r=self.run_case(hydrogen_kg=10)
        self.assertAlmostEqual(r["hydrogen_used_kg"],10)
    def test_co2(self):
        r=self.run_case(co2_kg=50)
        self.assertAlmostEqual(r["co2_used_kg"],50)
    def test_minimum(self):
        self.assertEqual(self.run_case(product_headroom_kg=19)["produced_kg"],0)
    def test_energy(self):
        r=self.run_case()
        self.assertAlmostEqual(r["auxiliary_mwh"],.05)
        self.assertAlmostEqual(r["reaction_heat_mwh"],.1)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            self.run_case(hydrogen_kg=float("nan"))
