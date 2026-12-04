import unittest
from planner import Capability
from learning import learned_plan
K=("kuopio","ndvi","1","observed")
P={"missing":(K,)}
A=Capability("a",K,"a",1,1)
B=Capability("b",K,"b",1,1)
E={"a":dict(attempts=8,validated=0,failed=8),"b":dict(attempts=8,validated=8,failed=0)}
class Tests(unittest.TestCase):
    def test_learn(self):
        r=learned_plan(P,[A,B],E,1,enabled_sources=("a","b"))
        self.assertEqual(r["tasks"][0]["capability"],"b")
    def test_cold(self):
        self.assertEqual(learned_plan(P,[A],{},1,enabled_sources=("a",))["scores"]["a"]["validation_estimate"],.5)
    def test_policy(self):
        self.assertFalse(learned_plan(P,[A,B],E,1)["tasks"])
        self.assertFalse(learned_plan(P,[A,B],E,0,enabled_sources=("a","b"))["tasks"])
    def test_priority(self):
        from dataclasses import replace
        self.assertEqual(learned_plan(P,[replace(A,priority=2),B],E,1,enabled_sources=("a","b"))["tasks"][0]["capability"],"a")
    def test_invalid(self):
        with self.assertRaises(ValueError): learned_plan(P,[A],{"a":dict(attempts=1,validated=2,failed=0)},1)
