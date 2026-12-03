"""Tests for evidence-separated Haapaniemi CHP nominal-point helpers."""
import unittest

from chp_envelope import (
    HAAPANIEMI_2_2016,
    HAAPANIEMI_2_2016_JANUARY,
    HAAPANIEMI_2_2019_PERMIT_EVIDENCE,
    HAAPANIEMI_3_2016_CARD,
    HAAPANIEMI_3_HISTORICAL,
    evaluate_heat_only_bypass,
    evaluate_nominal_line,
)


class ChpEnvelopeTests(unittest.TestCase):
    def test_h2_rated_point_keeps_flue_gas_recovery_separate(self):
        point = evaluate_nominal_line(
            HAAPANIEMI_2_2016,
            1.0,
            recovered_heat_mwth=50.0,
        )
        self.assertEqual(point.chp_heat_mwth, 200.0)
        self.assertEqual(point.recovered_heat_mwth, 50.0)
        self.assertEqual(point.total_heat_mwth, 250.0)
        self.assertEqual(point.electric_power_mw, 70.0)
        self.assertEqual(point.fuel_input_mw_lhv, 280.0)

    def test_h2_half_load_is_only_a_proportional_scenario_point(self):
        point = evaluate_nominal_line(HAAPANIEMI_2_2016, 0.5)
        self.assertEqual(point.chp_heat_mwth, 100.0)
        self.assertEqual(point.electric_power_mw, 35.0)
        self.assertEqual(point.fuel_input_mw_lhv, 140.0)

    def test_conflicting_h2_2016_source_variants_remain_distinct(self):
        self.assertEqual(HAAPANIEMI_2_2016_JANUARY.fuel_input_mw_lhv, 245.0)
        self.assertEqual(HAAPANIEMI_2_2016_JANUARY.chp_heat_mwth, 160.0)
        self.assertEqual(HAAPANIEMI_2_2016.fuel_input_mw_lhv, 280.0)
        self.assertEqual(HAAPANIEMI_2_2016.chp_heat_mwth, 200.0)

    def test_2019_permit_turbine_rating_conflict_is_preserved(self):
        self.assertEqual(HAAPANIEMI_2_2019_PERMIT_EVIDENCE["turbine_prose_backpressure_mw"], 29.0)
        self.assertEqual(HAAPANIEMI_2_2019_PERMIT_EVIDENCE["electric_power_table_mw"], 70.0)

    def test_h3_source_variants_remain_distinct(self):
        self.assertEqual(HAAPANIEMI_3_2016_CARD.fuel_input_mw_lhv, 159.0)
        self.assertEqual(HAAPANIEMI_3_HISTORICAL.fuel_input_mw_lhv, 180.0)

    def test_h3_published_nominal_point(self):
        point = evaluate_nominal_line(HAAPANIEMI_3_HISTORICAL, 1.0)
        self.assertEqual(point.total_heat_mwth, 100.0)
        self.assertEqual(point.electric_power_mw, 50.0)
        self.assertEqual(point.fuel_input_mw_lhv, 180.0)

    def test_heat_only_bypass_does_not_invent_fuel_curve(self):
        point = evaluate_heat_only_bypass(
            "Haapaniemi (bypass scenario)",
            120.0,
            scenario_heat_cap_mwth=150.0,
        )
        self.assertEqual(point["electric_power_mw"], 0.0)
        self.assertIsNone(point["fuel_input_mw_lhv"])

    def test_invalid_load_fraction_rejected(self):
        for fraction in (-0.1, 1.1, float("nan")):
            with self.subTest(fraction=fraction):
                with self.assertRaises(ValueError):
                    evaluate_nominal_line(HAAPANIEMI_2_2016, fraction)

    def test_recovery_limit_is_independent_and_enforced(self):
        with self.assertRaises(ValueError):
            evaluate_nominal_line(
                HAAPANIEMI_2_2016,
                0.5,
                recovered_heat_mwth=50.1,
            )

    def test_heat_only_cap_must_be_explicit(self):
        with self.assertRaises(ValueError):
            evaluate_heat_only_bypass(
                "Haapaniemi 2",
                151.0,
                scenario_heat_cap_mwth=150.0,
            )


if __name__ == "__main__":
    unittest.main()
