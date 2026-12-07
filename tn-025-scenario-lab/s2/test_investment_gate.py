import unittest
from investment_gate import assess
from staged_investment import screen

class InvestmentTests(unittest.TestCase):
    def test_eligible(self):
        self.assertEqual(assess([1,2],.96,3,5,4)["decision"],"eligible_for_review")
    def test_missing(self):
        self.assertEqual(assess([1,None],.96,3,5,4)["decision"],"defer")
    def test_funding(self):
        self.assertIn("funding",assess([1,2],.96,3,3,4)["reasons"])
    def test_loss(self):
        self.assertIn("cashflow",assess([1,-2],.96,3,5,4)["reasons"])
    def test_history(self):
        self.assertIn("insufficient_history",assess([1],.96,3,5,4)["reasons"])
    def test_availability(self):
        self.assertIn("availability",assess([1,2],.90,3,5,4)["reasons"])
    def test_npv(self):
        self.assertIn("incremental_npv",assess([1,2],.96,-3,5,4)["reasons"])
    def test_staged(self):
        r=screen()
        self.assertAlmostEqual(r["upfront"]["initial_eur"],3*r["staged"]["initial_eur"])
        self.assertGreater(r["staged"]["nominal_eur"],r["upfront"]["nominal_eur"])
        self.assertLess(r["staged"]["pv_eur"],r["upfront"]["pv_eur"])

if __name__=="__main__":
    unittest.main()
