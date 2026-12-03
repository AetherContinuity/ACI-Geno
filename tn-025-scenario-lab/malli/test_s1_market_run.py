import unittest
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from core.types import HeatOffer, Provenance
from s1_hourly import kuopio_storage_config
from s1_market import MarketHour
from s1_market_run import MarketStep, run_market_steps

class MarketRunTests(unittest.TestCase):
    def step(self, hour, demand, price, capacity):
        point = SimpleNamespace(heat_demand_mwth=demand,
            step=SimpleNamespace(start_utc=datetime(2026, 12, 1, tzinfo=timezone.utc)+timedelta(hours=hour), duration_h=1))
        offer = HeatOffer(source="chp", available_mwth=capacity,
            coupled_electricity_mw=capacity*.4, fuel_mw_lhv=capacity*1.5,
            provenance=Provenance("A", "Synthetic scenario"))
        return MarketStep(point, MarketHour(price, 5, 40, 60, 60), (offer,), (("chp",40),))

    def test_charge_then_discharge(self):
        rows = run_market_steps([self.step(0,20,10,30),self.step(1,70,100,30)],
            storage=kuopio_storage_config(),opening_storage_mwhth=0,charge_boiler=True)
        self.assertAlmostEqual(rows[0]["boiler_electricity_mwh"],60)
        self.assertAlmostEqual(rows[0]["closing_storage_mwhth"],40)
        self.assertAlmostEqual(rows[1]["closing_storage_mwhth"],0)
        self.assertAlmostEqual(rows[1]["heat_balance"].unmet_heat_mwth,0)
        self.assertAlmostEqual(rows[1]["coupled_generation_mwh"],12)
        self.assertAlmostEqual(rows[1]["coupled_fuel_mwh"],45)
        self.assertAlmostEqual(rows[0]["net_heat_cost_eur"],900)

    def test_gap_rejected(self):
        with self.assertRaises(ValueError):
            run_market_steps([self.step(0,20,10,30),self.step(2,70,100,30)],
                storage=kuopio_storage_config(),opening_storage_mwhth=0,charge_boiler=True)

if __name__ == "__main__":
    unittest.main()
