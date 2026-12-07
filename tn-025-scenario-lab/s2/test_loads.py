import unittest
from loads import Load, allocate
from power import balance_power

class LoadTests(unittest.TestCase):
    def test_priority(self):
        r=allocate([Load("critical",40,0),Load("industry",30,1),Load("electrolysis",50,2)],65)
        self.assertEqual([r[k]["served_mw"] for k in ("critical","industry","electrolysis")],[40,25,0])
    def test_ties(self):
        r=allocate([Load("a",20,1),Load("b",40,1)],30)
        self.assertEqual(r["a"]["served_mw"],10)
        self.assertEqual(r["b"]["served_mw"],20)
    def test_power_integration(self):
        loads=[Load("a",40,0),Load("b",60,1)]
        p=balance_power(demand_mw=100,generation_mw=65,import_limit_mw=10,export_limit_mw=0)
        r=allocate(loads,p.served_mw)
        self.assertAlmostEqual(sum(x["unmet_mw"] for x in r.values()),p.unmet_mw)
    def test_zero(self):
        self.assertEqual(allocate([Load("a",0,0)],0)["a"]["served_mw"],0)
    def test_invalid(self):
        for loads in ([Load("a",1,0),Load("a",2,1)],[Load("a",float("nan"),0)],[Load("a",-1,0)]):
            with self.assertRaises(ValueError): allocate(loads,10)
