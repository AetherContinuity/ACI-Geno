import unittest
from s1_satama_heat import recover_heat

class SatamaHeatTests(unittest.TestCase):
    def run_case(self, **kw):
        a=dict(source_mw=6,source_k=338.15,target_k=358.15,
               approach_k=5,recovery_fraction=.9,network_headroom_mw=10,
               pump_limit_mwe=3,cop=4)
        a.update(kw)
        return recover_heat(**a)
    def test_direct(self):
        r=self.run_case(source_k=370)
        self.assertAlmostEqual(r["accepted_heat_mw"],5.4)
        self.assertEqual(r["pump_electric_mw"],0)
    def test_pump_balance(self):
        r=self.run_case()
        self.assertAlmostEqual(r["accepted_heat_mw"],7.2)
        self.assertAlmostEqual(r["pump_electric_mw"],1.8)
        self.assertAlmostEqual(r["source_extracted_mw"]+r["rejected_source_mw"],6)
        self.assertAlmostEqual(r["accepted_heat_mw"],r["source_extracted_mw"]+r["pump_electric_mw"])
    def test_network_limit(self):
        r=self.run_case(network_headroom_mw=2)
        self.assertAlmostEqual(r["accepted_heat_mw"],2)
    def test_pump_limit(self):
        r=self.run_case(pump_limit_mwe=.5)
        self.assertAlmostEqual(r["accepted_heat_mw"],2)
    def test_no_sink(self):
        r=self.run_case(network_headroom_mw=0)
        self.assertEqual(r["accepted_heat_mw"],0)
        self.assertEqual(r["rejected_source_mw"],6)
    def test_no_pump(self):
        self.assertEqual(self.run_case(cop=None)["accepted_heat_mw"],0)
    def test_invalid(self):
        for a in (dict(cop=100),dict(recovery_fraction=1.1),dict(source_mw=float("nan"))):
            with self.assertRaises(ValueError):
                self.run_case(**a)
