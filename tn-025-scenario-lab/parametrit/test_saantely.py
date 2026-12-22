from __future__ import annotations

import json
import tempfile
import unittest
from datetime import date, datetime, timezone
from pathlib import Path

from saantely import DEFAULT_PATH, Saantely, SaantelyError


class Registry(unittest.TestCase):
    def setUp(self):
        self.r = Saantely()

    def test_loads_and_hashes(self):
        self.assertEqual(len(self.r.sha256), 64)
        self.assertIn("sahkovero_luokka_ii", self.r)

    def test_tax_period_boundary(self):
        self.assertAlmostEqual(self.r.sahkovero(date(2024, 6, 1)), 0.63)
        self.assertAlmostEqual(self.r.sahkovero(date(2026, 3, 31)), 0.63)
        self.assertAlmostEqual(self.r.sahkovero(date(2026, 4, 1)), 1.35)
        self.assertAlmostEqual(self.r.sahkovero(date(2026, 4, 1), luokka_i=True), 23.25)

    def test_missing_period_is_error(self):
        with self.assertRaises(SaantelyError):
            self.r.arvo("fingrid_kulutusmaksu", date(2023, 6, 1))
        with self.assertRaises(SaantelyError):
            self.r.arvo("ei_ole", date(2024, 1, 1))

    def test_winter_weekday_grid_fee_local_time(self):
        ts = [datetime(2024, 1, 3, 4, 59, tzinfo=timezone.utc),   # ke 06:59 paikallista
              datetime(2024, 1, 3, 5, 0, tzinfo=timezone.utc),    # ke 07:00
              datetime(2024, 1, 3, 18, 59, tzinfo=timezone.utc),  # ke 20:59
              datetime(2024, 1, 6, 12, 0, tzinfo=timezone.utc),   # la
              datetime(2024, 3, 6, 12, 0, tzinfo=timezone.utc)]   # maaliskuu
        out = self.r.sahkokattila_lisa(ts, verkko_talviarkipaiva_eur_mwh=11.98, verkko_muu_eur_mwh=6.0)
        self.assertEqual([round(x, 2) for x in out], [6.63, 12.61, 12.61, 6.63, 6.63])
        with self.assertRaises(SaantelyError):
            self.r.sahkokattila_lisa([datetime(2024, 1, 3, 12)], verkko_talviarkipaiva_eur_mwh=1, verkko_muu_eur_mwh=1)

    def test_chp_fuel_zero_rating_switch(self):
        self.assertEqual(Saantely.chp_polttoaine(36.2), 36.2)
        self.assertAlmostEqual(Saantely.chp_polttoaine(36.2, nollaluokitus_pois=True, eua_eur_t=74.0,
                                                       puu_co2_t_per_mwh=0.4032), 36.2 + 74.0 * 0.4032)
        with self.assertRaises(SaantelyError):
            Saantely.chp_polttoaine(36.2, nollaluokitus_pois=True)

    def test_state_record(self):
        t = self.r.tila(date(2024, 12, 31), nollaluokitus_pois=True)
        self.assertTrue(t["kytkimet"]["nollaluokitus_pois"])
        self.assertFalse(t["kytkimet"]["sahkokattila_luokka_i"])
        self.assertEqual(t["sha256"], self.r.sha256)
        with self.assertRaises(SaantelyError):
            self.r.tila(date(2024, 1, 1), tuntematon=True)


class Validation(unittest.TestCase):
    def _load(self, mutate):
        raw = json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
        mutate(raw)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "s.json"
            p.write_text(json.dumps(raw), encoding="utf-8")
            return Saantely(p)

    def test_overlapping_periods_rejected(self):
        def m(raw):
            raw["saadokset"][0]["arvot"][0]["loppu"] = "2026-04-01"
        with self.assertRaises(SaantelyError):
            self._load(m)

    def test_unknown_status_rejected(self):
        def m(raw):
            raw["saadokset"][0]["tila"] = "luultavasti"
        with self.assertRaises(SaantelyError):
            self._load(m)

    def test_no_model_effect_needs_reason(self):
        def m(raw):
            s = next(x for x in raw["saadokset"] if x["mallivaikutus"] is None)
            del s["mallivaikutus_peruste"]
        with self.assertRaises(SaantelyError):
            self._load(m)

    def test_source_required(self):
        def m(raw):
            raw["saadokset"][0]["lahde"] = []
        with self.assertRaises(SaantelyError):
            self._load(m)


if __name__ == "__main__":
    unittest.main()
