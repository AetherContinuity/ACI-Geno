import unittest
from datetime import datetime, timezone, timedelta
from dataclasses import replace
from situation import Observation, situation

T=datetime(2026,12,4,12,tzinfo=timezone.utc)
H=timedelta(hours=1)
O=Observation("kuopio","temperature",-10,"C","observed","fixture",T-H,T-H,T-H,T+H)
class Tests(unittest.TestCase):
    def test_current(self): self.assertEqual(situation([O],T)["current"],(O,))
    def test_late(self): self.assertFalse(situation([replace(O,retrieved_at=T+H)],T)["current"])
    def test_stale(self): self.assertEqual(situation([O],T+H)["stale"],(O,))
    def test_forecast(self):
        f=replace(O,kind="forecast",valid_at=T+H,expires_at=T+2*H)
        self.assertEqual(situation([f],T)["future"],(f,))
    def test_conflict(self):
        self.assertEqual(len(situation([O,replace(O,source="other",value=-12)],T)["current"]),2)
    def test_missing(self):
        key=("satama","stock","kg","simulated")
        self.assertEqual(situation([O],T,[key])["missing"],(key,))
    def test_kind(self):
        with self.assertRaises(ValueError): replace(O,kind="unknown")
    def test_naive(self):
        with self.assertRaises(ValueError): situation([O],T.replace(tzinfo=None))
    def test_future_observed(self):
        with self.assertRaises(ValueError): replace(O,valid_at=T)
    def test_nonfinite(self):
        with self.assertRaises(ValueError): replace(O,value=float("nan"))
if __name__=="__main__": unittest.main()
