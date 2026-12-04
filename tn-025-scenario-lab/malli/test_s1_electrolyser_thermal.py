import unittest
from math import exp
from s1_electrolyser_thermal import ThermalStack

class ThermalTests(unittest.TestCase):
    def setUp(self):
        self.s=ThermalStack(.1,.01,330,370,5,5)
    def step(self,**kw):
        a=dict(opening_k=350,ambient_k=300,duration_h=1,
               reaction_heat_mw=0,heater_mw=0,cooling_mw=0,producing=False)
        a.update(kw)
        return self.s.step(**a)
    def test_cooling(self):
        self.assertAlmostEqual(self.step()["closing_k"],300+50*exp(-.1))
    def test_hold(self):
        self.assertAlmostEqual(self.step(heater_mw=.5)["closing_k"],350)
    def test_balance(self):
        r=self.step(reaction_heat_mw=1,producing=True,cooling_mw=.2)
        self.assertAlmostEqual(r["stored_heat_mwh"]+r["ambient_loss_mwh"],.8)
    def test_cold_start(self):
        with self.assertRaises(ValueError):
            self.step(opening_k=320,producing=True)
    def test_limits(self):
        for a in (dict(heater_mw=6),dict(duration_h=0),dict(reaction_heat_mw=1),dict(opening_k=369,heater_mw=5)):
            with self.assertRaises(ValueError):
                self.step(**a)
