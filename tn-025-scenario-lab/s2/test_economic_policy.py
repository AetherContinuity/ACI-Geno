import unittest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"malli"))
from s1_market import MarketHour
from economic_policy import HeatCandidate, boiler_candidate, heat_requests, commitment_proposals
from commitment import Limits, State

class EconomicTests(unittest.TestCase):
    def test_price_reversal(self):
        for price,expected in [(10,40),(100,0)]:
            b=boiler_candidate("boiler",MarketHour(price,0,40,60,60))
            r=heat_requests([b,HeatCandidate("chp",100,40)],40)
            self.assertEqual(r["boiler"],expected)
    def test_charge(self):
        r=heat_requests([HeatCandidate("a",60,10)],20,15)
        self.assertEqual(r["a"],35)
    def test_startup(self):
        r=commitment_proposals({"a":40},{"a":State("off",0,10)},{"a":Limits(10,60,20,2,1,1)},1)
        self.assertEqual(r["a"],State("starting",0,1))
    def test_negative_cost(self):
        r=heat_requests([HeatCandidate("a",60,-10)],0)
        self.assertEqual(r["a"],0)
