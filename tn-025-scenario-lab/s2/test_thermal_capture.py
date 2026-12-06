import unittest
from thermal_capture import HeatStream, capture, rated_fleet

class ThermalCaptureTests(unittest.TestCase):
    def run_capture(self, temperature=65., target=.9, headroom=100.):
        return capture([HeatStream("jacket",10.,90.,50.),HeatStream("exhaust",20.,375.,100.)],
            emitted_t=20.,target=target,headroom_t=headroom,thermal_mwh_t=1.,
            electric_mwh_t=.15,regeneration_c=temperature)
    def test_conservation(self):
        r=self.run_capture()
        self.assertAlmostEqual(r["captured_t"]+r["emitted_t"],20.)
        self.assertAlmostEqual(sum(r["heat_used"].values()),r["captured_t"])
        self.assertAlmostEqual(sum(r["heat_remaining"].values())+sum(r["heat_used"].values()),30.)
        self.assertAlmostEqual(r["electric_mwh"],r["captured_t"]*.15)
    def test_temperature(self):
        r=self.run_capture(120.)
        self.assertEqual(r["heat_used"]["jacket"],0.)
        self.assertLess(r["captured_t"],self.run_capture().get("captured_t")+1e-9)
    def test_headroom(self):
        self.assertAlmostEqual(self.run_capture(headroom=2.)["captured_t"],2.)
    def test_zero_capture(self):
        self.assertEqual(self.run_capture(target=0.)["captured_t"],0.)
    def test_fleet(self):
        r=rated_fleet(4)
        self.assertAlmostEqual(r["gross_mw"],73.736)
        self.assertAlmostEqual(r["gross_mw"]+r["residual_energy_mw"],r["fuel_mw"])
if __name__=="__main__":
    unittest.main()
