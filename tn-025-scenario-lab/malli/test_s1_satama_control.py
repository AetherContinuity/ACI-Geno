import unittest
from s1_satama_control import charging_fraction

class ControlTests(unittest.TestCase):
    def call(self, **kw):
        args=dict(price=80,threshold=20,remaining_hours=10,stock_kg=0,target_kg=50,rate_kg_h=10,capacity_kg=50)
        args.update(kw)
        return charging_fraction(**args)
    def test_wait(self): self.assertEqual(self.call(),0)
    def test_cheap(self): self.assertEqual(self.call(price=10),1)
    def test_deadline(self): self.assertEqual(self.call(remaining_hours=5),1)
    def test_fraction(self): self.assertAlmostEqual(self.call(remaining_hours=5,target_kg=45),.5)
    def test_full(self): self.assertEqual(self.call(stock_kg=50),0)
    def test_capacity(self): self.assertAlmostEqual(self.call(price=0,stock_kg=48),.2)
    def test_impossible(self): self.assertEqual(self.call(remaining_hours=1),1)
    def test_invalid(self):
        for kw in (dict(price=float("nan")),dict(stock_kg=-1),dict(rate_kg_h=0)):
            with self.assertRaises(ValueError): self.call(**kw)
    def test_sequence(self):
        stock=0
        for i,p in enumerate([80,10,90,90,90,90,90,90,90,90]):
            stock+=10*self.call(price=p,remaining_hours=10-i,stock_kg=stock)
        self.assertAlmostEqual(stock,50)

if __name__=="__main__": unittest.main()
