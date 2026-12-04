import unittest
from s1_electrochemistry import Cell, plant_point, F, H2_KG_PER_MOL

class ElectrochemistryTests(unittest.TestCase):
    def setUp(self):
        self.c=Cell("ALK",100,1,353.15,1.18,1.48,.0001,.1,.001,.95,100,3000)
    def test_faraday(self):
        p=self.c.point(1000,temperature_k=353.15)
        self.assertAlmostEqual(p["hydrogen_kg_h"],100*1000*.95/(2*F)*H2_KG_PER_MOL*3600)
    def test_balance(self):
        for j in (0,100,1000,3000):
            p=self.c.point(j,temperature_k=353.15)
            self.assertAlmostEqual(p["dc_mw"]+p["external_heat_mw"],p["reaction_enthalpy_mw"]+p["heat_rejection_mw"])
    def test_envelope(self):
        for j in (1,3001,float("nan"),float("inf"),-1):
            with self.assertRaises(ValueError):
                self.c.point(j,temperature_k=353.15)
        with self.assertRaises(ValueError):
            self.c.point(1000,temperature_k=300)
    def test_external_heat(self):
        c=Cell("SOEC",100,1,1000,1.,1.3,0,0,0,1,100,3000)
        with self.assertRaises(ValueError):
            plant_point(c,1000,temperature_k=1000,rectifier_efficiency=.95,auxiliary_mw=.01,heat_available_mw=0)
        p=plant_point(c,1000,temperature_k=1000,rectifier_efficiency=.95,auxiliary_mw=.01,heat_available_mw=.04)
        self.assertAlmostEqual(p["external_heat_mw"],.03)
        self.assertAlmostEqual(p["ac_mw"],.1/.95+.01)
