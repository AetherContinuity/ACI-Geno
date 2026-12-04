import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from executor import Handler, execute
from planner import Capability, plan
K=("kuopio","ndvi","1","observed")
C=Capability("ndvi",K,"corine",1,2)
TASKS=plan({"missing":(K,)},[C],2,enabled_sources=("corine",))["tasks"]
class Tests(unittest.TestCase):
    def run_case(self, approved=("ndvi",),budget=2,validator=lambda b: {"ok":True},tasks=TASKS):
        with TemporaryDirectory() as d:
            calls=[]
            def acquire():
                calls.append(1)
                return b"fixture"
            h=Handler("ndvi","corine",2,acquire,validator)
            r=execute(tasks,{"ndvi":h},approved,budget,d)
            return r,calls,list(Path(d).glob("*.raw")),Path(d,"journal.jsonl").exists()
    def test_cycle(self):
        r,c,raw,j=self.run_case()
        self.assertEqual(r["results"][0]["status"],"validated")
        self.assertEqual((len(c),len(raw),j,r["remaining_budget"]),(1,1,True,0))
    def test_unapproved(self): self.assertFalse(self.run_case(approved=())[1])
    def test_budget(self): self.assertFalse(self.run_case(budget=1)[1])
    def test_duplicate(self): self.assertEqual(len(self.run_case(tasks=TASKS+TASKS,budget=4)[1]),1)
    def test_failure(self):
        def bad(b): raise ValueError("fixture")
        r,c,raw,j=self.run_case(validator=bad)
        self.assertEqual(r["results"][0]["status"],"failed")
        self.assertEqual((len(raw),j,r["remaining_budget"]),(1,True,0))
    def test_tampered(self):
        self.assertFalse(self.run_case(tasks=[dict(TASKS[0],cost=1)])[1])
