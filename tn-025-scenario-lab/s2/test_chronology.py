import unittest
from datetime import datetime, timedelta, timezone
from chronology import Snapshot, Interval, run
from commitment import Limits, State, step

class ChronologyTests(unittest.TestCase):
    def setUp(self):
        self.t=datetime(2024,1,1,tzinfo=timezone.utc)
        self.initial=Snapshot(10,{"unit":State("off",0,10)})
    def interval(self,i):
        return Interval(self.t+timedelta(hours=i),1,20,2)
    def dispatch(self,i,s):
        u=step(Limits(2,10,2,2,1,1),s.units["unit"],10,i.duration_h)
        discharge=min(s.storage_mwhth,i.heat_demand_mwth*i.duration_h)
        return Snapshot(s.storage_mwhth-discharge,{"unit":u}),{"discharge_mwh":discharge}
    def test_carry(self):
        r=run([self.interval(i) for i in range(4)],self.initial,self.dispatch)
        self.assertEqual([x["closing"].units["unit"].power_mw for x in r["rows"]],[0,0,2,4])
        self.assertEqual(r["closing"].storage_mwhth,2)
        self.assertEqual(self.initial.storage_mwhth,10)
    def test_gap(self):
        with self.assertRaises(ValueError): run([self.interval(0),self.interval(2)],self.initial,self.dispatch)
    def test_empty(self):
        with self.assertRaises(ValueError): run([],self.initial,self.dispatch)
    def test_immutable(self):
        with self.assertRaises(TypeError): self.initial.units["other"]=State("off",0,0)
