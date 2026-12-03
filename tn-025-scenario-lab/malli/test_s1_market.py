import unittest
from s1_market import MarketHour, chp_net_heat_cost

class MarketTests(unittest.TestCase):
    def test_cheap_power(self):
        offer = MarketHour(10, 5, 40, 80, 90).boiler_offer()
        self.assertEqual(offer.available_mwth, 60)

    def test_expensive_power(self):
        self.assertEqual(MarketHour(100, 5, 40, 60, 60).boiler_offer().available_mwth, 0)

    def test_grid_limit_and_efficiency(self):
        offer = MarketHour(-10, 5, 40, 50, 20, .95).boiler_offer()
        self.assertAlmostEqual(offer.available_mwth, 19)
        self.assertAlmostEqual(offer.available_mwth * offer.electricity_mw_per_mwth, 20)

    def test_no_availability(self):
        self.assertEqual(MarketHour(0, 0, 40, 0, 60).boiler_offer().available_mwth, 0)

    def test_invalid_inputs(self):
        for value in (float("nan"), float("inf"), -1, True):
            with self.assertRaises(ValueError):
                MarketHour(10, 5, 40, value, 60)

    def test_chp_cost(self):
        self.assertAlmostEqual(chp_net_heat_cost(
            fuel_eur_mwh=30, fuel_mwh_per_mwhth=1.5,
            taxable_co2_t_per_mwh_fuel=.2, ets_eur_t=80,
            other_eur_mwhth=5, electricity_mwh_per_mwhth=.4,
            electricity_revenue_eur_mwh=50), 54)

    def test_equal_cost(self):
        self.assertEqual(MarketHour(35, 5, 40, 60, 60).boiler_offer().available_mwth, 0)

if __name__ == "__main__":
    unittest.main()
