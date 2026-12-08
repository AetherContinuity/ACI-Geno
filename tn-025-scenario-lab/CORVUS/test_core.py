import tempfile
import unittest
from pathlib import Path
from core import Core

T="2026-12-05T12:00:00Z"
def obs(**kw):
    return dict(dict(entity="Kuopio",metric="heat",source="fixture:A",unit="MW",kind="observed",
                     value=10,valid_at=T,known_at=T,retrieved_at=T),**kw)

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.path=Path(self.tmp.name)/"memory.sqlite"
        self.c=Core(self.path)
    def tearDown(self):
        self.c.close()
        self.tmp.cleanup()
    def test_persistence(self):
        i=self.c.identity
        self.assertEqual(self.c.ingest(obs()),self.c.ingest(obs()))
        self.c.close()
        self.c=Core(self.path)
        self.assertEqual(i,self.c.identity)
        self.assertEqual(len(self.c.assess(T)["latest"]),1)
    def test_no_future_knowledge(self):
        self.c.ingest(obs(retrieved_at="2026-12-06T00:00:00Z"))
        self.assertFalse(self.c.assess(T)["latest"])
    def test_change_conflict_expiry(self):
        self.c.ingest(obs(value=9,valid_at="2026-12-04T00:00:00Z"))
        self.c.ingest(obs())
        self.c.ingest(obs(source="fixture:B",value=11))
        self.c.ingest(obs(source="fixture:C",expires_at=T))
        r=self.c.assess(T)
        self.assertEqual(len(r["changes"]),1)
        self.assertEqual(len(r["conflicts"]),1)
        self.assertTrue(any(x["reason"]=="stale" for x in r["tasks"]))
    def test_assumption_not_observation(self):
        self.c.ingest(obs(kind="assumed"))
        self.assertEqual(self.c.assess(T,[("Kuopio","heat")])["tasks"][0]["reason"],"missing_current_observation")
    def test_invalid(self):
        for o in [obs(value=float("nan")),obs(known_at="2026-12-04T00:00:00Z"),obs(valid_at="2026-12-05T12:00:00")]:
            with self.assertRaises(ValueError):
                self.c.ingest(o)

if __name__=="__main__":
    unittest.main()
