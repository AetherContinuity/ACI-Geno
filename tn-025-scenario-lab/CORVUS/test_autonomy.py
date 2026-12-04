import unittest
from tempfile import TemporaryDirectory
from datetime import datetime,timezone,timedelta
from pathlib import Path
from autonomy import mission
from planner import Capability
from executor import Handler
from situation import Observation
from registry import experience
K=("kuopio","catalogue","count","observed")
C=Capability("catalogue",K,"fixture",1,1)
def derive(r):
    t=datetime.fromisoformat(r["finished_at"])
    return [Observation(K[0],K[1],2,K[2],K[3],r["raw_sha256"],t,t,t,t+timedelta(hours=1))]
class Tests(unittest.TestCase):
    def test_reuse(self):
        with TemporaryDirectory() as d:
            h=Handler(C.id,C.source,1,lambda:b"fixture",lambda b:{"count":2})
            args=([K],[C],{C.id:h},[C.id],[C.source],3,3,derive)
            r=mission(d,[],*args)
            self.assertEqual(len(r["cycles"]),1)
            self.assertEqual(r["remaining_budget"],2)
            self.assertFalse(r["cycles"][0]["after"]["missing"])
            s=mission(d,r["observations"],*args)
            self.assertEqual(s["remaining_budget"],3)
            self.assertEqual(experience(Path(d)/"experience.sqlite",datetime.now(timezone.utc))["fixture"]["attempts"],1)
    def test_failure_stops(self):
        with TemporaryDirectory() as d:
            def bad(): raise ValueError("fixture")
            h=Handler(C.id,C.source,1,bad,lambda b:{})
            r=mission(d,[],[K],[C],{C.id:h},[C.id],[C.source],3,3,derive)
            self.assertEqual(len(r["cycles"]),1)
            self.assertEqual(r["remaining_budget"],2)
    def test_bound(self):
        with self.assertRaises(ValueError): mission(".",[],[],[],{},[],[],1,11,derive)
