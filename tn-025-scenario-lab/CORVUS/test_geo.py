import unittest
from datetime import datetime, timezone
from geo import BBox, sentinel_catalogue
T=datetime(2026,12,4,tzinfo=timezone.utc)
A=BBox(27.5,62.8,27.8,63.0)
I=dict(id="fixture",datetime="2026-12-01T10:00:00Z",cloud=15)
class Tests(unittest.TestCase):
    def test_bounds(self):
        with self.assertRaises(ValueError): BBox(27,63,26,64)
    def test_intersection(self):
        self.assertTrue(A.intersects(BBox(27.6,62.9,28,63.1)))
        self.assertFalse(A.intersects(BBox(28,63,29,64)))
    def test_catalogue(self):
        r=sentinel_catalogue(dict(n=1,items=[I],matched=200),A,T)
        self.assertIsNone(r["scenes"][0]["scene_footprint"])
        self.assertEqual(r["completeness"],"unknown")
        self.assertEqual(r["scenes"][0]["known_at"],T)
    def test_count(self):
        with self.assertRaises(ValueError): sentinel_catalogue(dict(n=2,items=[I]),A,T)
    def test_duplicate(self):
        with self.assertRaises(ValueError): sentinel_catalogue(dict(n=2,items=[I,I]),A,T)
    def test_future(self):
        with self.assertRaises(ValueError): sentinel_catalogue(dict(n=1,items=[dict(I,datetime="2027-01-01T00:00:00Z")]),A,T)
    def test_cloud(self):
        with self.assertRaises(ValueError): sentinel_catalogue(dict(n=1,items=[dict(I,cloud=101)]),A,T)
