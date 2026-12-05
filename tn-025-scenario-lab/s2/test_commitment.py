import unittest
from commitment import Limits, State, step

class CommitmentTests(unittest.TestCase):
    def setUp(self):
        self.l=Limits(20,100,10,2,3,2)
    def test_startup(self):
        s=step(self.l,State("off",0,2),100,1)
        self.assertEqual(s,State("starting",0,1))
        s=step(self.l,s,100,1)
        self.assertEqual(s,State("starting",0,2))
        self.assertEqual(step(self.l,s,100,1),State("running",20,1))
    def test_down_time(self):
        self.assertEqual(step(self.l,State("off",0,1),100,1),State("off",0,2))
    def test_up_time(self):
        self.assertEqual(step(self.l,State("running",20,1),0,1),State("running",20,2))
    def test_ramp(self):
        self.assertEqual(step(self.l,State("running",40,3),100,1).power_mw,50)
        self.assertEqual(step(self.l,State("running",40,3),0,1).power_mw,30)
    def test_stop(self):
        self.assertEqual(step(self.l,State("running",20,3),0,1),State("off",0,1))
    def test_invalid(self):
        with self.assertRaises(ValueError): step(self.l,State("off",0,2),float("nan"),1)
