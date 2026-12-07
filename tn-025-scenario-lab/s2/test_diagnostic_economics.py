import unittest
from diagnostic_economics import amount, totals, delta

class DiagnosticEconomicsTests(unittest.TestCase):
    def test_missing(self):
        self.assertIsNone(amount(2,None))
        self.assertIsNone(amount(None,0))
        self.assertEqual(amount(0,None),0)
        self.assertEqual(totals({"power":12,"fuel":None},{"sales":2}),
                         dict(known_partial_eur=10,net_cost_eur=None,has_missing_components=True))
    def test_signed(self):
        self.assertEqual(amount(2,-5),-10)
        self.assertEqual(totals({"power":-10},{"sales":3})["net_cost_eur"],-13)
        self.assertEqual(delta({"fuel":3,"heat":None},{"fuel":5,"heat":0}),{"fuel":-2,"heat":None})
    def test_invalid(self):
        for v in (float("nan"),float("inf"),True):
            with self.assertRaises(ValueError): amount(1,v)
        with self.assertRaises(ValueError): amount(-1,5)
        with self.assertRaises(ValueError): delta({"a":1},{"b":1})

if __name__=="__main__":
    unittest.main()
