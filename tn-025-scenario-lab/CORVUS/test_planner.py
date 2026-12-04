import unittest
from planner import Capability, plan
K=("kuopio","ndvi","1","observed")
L=("kuopio","temperature","C","observed")
C=[Capability("ndvi",K,"corine",2,2),Capability("weather",L,"weather",1,1)]
P={"missing":(K,L)}
class Tests(unittest.TestCase):
    def test_budget(self):
        r=plan(P,C,2,enabled_sources=("corine","weather"))
        self.assertEqual([x["capability"] for x in r["tasks"]],["ndvi"])
        self.assertEqual(r["remaining_budget"],0)
    def test_disabled(self): self.assertFalse(plan(P,C,3)["tasks"])
    def test_pending(self):
        self.assertEqual(len(plan(P,C,3,pending=("ndvi",),enabled_sources=("corine","weather"))["tasks"]),1)
    def test_complete(self): self.assertFalse(plan({"missing":()},C,3,enabled_sources=("corine",))["tasks"])
    def test_invalid(self):
        with self.assertRaises(ValueError): plan(P,C,-1)
    def test_duplicate(self):
        with self.assertRaises(ValueError): plan(P,C+C,3)
