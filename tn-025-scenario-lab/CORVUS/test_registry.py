import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from datetime import datetime,timezone,timedelta
from registry import ingest,experience
T=datetime(2026,12,4,tzinfo=timezone.utc)
R=dict(source="metsa",status="validated",finished_at=T.isoformat())
class Tests(unittest.TestCase):
    def test_replay(self):
        with TemporaryDirectory() as d:
            p=Path(d)/"memory.db"
            ingest(p,"1",[R])
            ingest(p,"1",[R])
            ingest(p,"2",[dict(R,status="failed")])
            self.assertEqual(experience(p,T)["metsa"],dict(attempts=2,validated=1,failed=1))
            self.assertEqual(experience(p,T-timedelta(seconds=1)),{})
    def test_conflict(self):
        with TemporaryDirectory() as d:
            p=Path(d)/"memory.db"
            ingest(p,"1",[R])
            with self.assertRaises(ValueError): ingest(p,"1",[dict(R,status="failed")])
    def test_invalid(self):
        with TemporaryDirectory() as d:
            with self.assertRaises(ValueError): ingest(Path(d)/"m.db","1",[dict(R,status="unknown")])
