import unittest
from types import SimpleNamespace as N
from diagnostic_ledger import source_rows, storage_row, electricity_row
from diagnostic_validation import validate_source, validate_storage

class LedgerTests(unittest.TestCase):
    def test_source(self):
        o=N(source="chp",available_mwth=100,fuel_mw_lhv=200,coupled_electricity_mw=50)
        h=N(base=N(delivered_by_source_mwth={"chp":45}),charge_by_source_mwth={"chp":10},
            rejected_by_source_mwth={"chp":45},source_electricity_mw={"chp":0})
        r=source_rows([o],[o],h,.5)["chp"]
        self.assertEqual(r["q_offered_mwh"],50)
        self.assertAlmostEqual(r["fuel_input_mwh_lhv"],55)
        self.assertIsNone(r["q_rejected_mwh"])
        self.assertEqual(validate_source(r),"pass")
    def test_storage(self):
        self.assertEqual(validate_storage(storage_row(10,4,2,1,11)),"pass")
        self.assertEqual(validate_storage(storage_row(10,None,2,1,11)),"not_evaluable")
        with self.assertRaises(ValueError): validate_storage(storage_row(10,4,2,1,12))
    def test_power(self):
        r=electricity_row(N(imported_mw=2,exported_mw=0),-5,.5)
        self.assertEqual(r["known_partial_eur"],-5)
        self.assertIsNone(r["net_cost_eur"])
        self.assertTrue(r["has_missing_components"])

if __name__=="__main__": unittest.main()
