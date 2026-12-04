import unittest
from datetime import datetime, timezone, timedelta
from dataclasses import replace
from ontology import Entity, Relation, dependencies
T=datetime(2026,12,4,tzinfo=timezone.utc)
E=[Entity(x,"fixture",x) for x in ("fuel","chp","heat","power")]
def edge(a,b):
    return Relation(a,b,"supports","observed","synthetic fixture",T,T,T)
R=[edge("fuel","chp"),edge("chp","heat"),edge("chp","power")]
class Tests(unittest.TestCase):
    def test_paths(self):
        p=dependencies(E,R,"fuel",T)
        self.assertEqual(set(p),{"chp","heat","power"})
        self.assertEqual(len(p["heat"]),2)
    def test_cycle(self):
        self.assertEqual(len(dependencies(E,R+[edge("heat","fuel")],"fuel",T)),3)
    def test_assumed(self):
        r=[replace(R[0],kind="assumed")]+R[1:]
        self.assertFalse(dependencies(E,r,"fuel",T))
        self.assertEqual(len(dependencies(E,r,"fuel",T,kinds=("observed","assumed"))),3)
    def test_late(self):
        self.assertFalse(dependencies(E,[replace(R[0],retrieved_at=T+timedelta(days=1))],"fuel",T))
    def test_expired(self):
        self.assertFalse(dependencies(E,[replace(R[0],valid_until=T+timedelta(days=1))],"fuel",T+timedelta(days=1)))
    def test_unknown(self):
        with self.assertRaises(ValueError): dependencies(E,[edge("fuel","unknown")],"fuel",T)
    def test_non_dependency(self):
        self.assertFalse(dependencies(E,[replace(R[0],predicate="owns")],"fuel",T))
if __name__=="__main__": unittest.main()
