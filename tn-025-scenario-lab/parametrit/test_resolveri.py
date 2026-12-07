import json
import tempfile
import unittest
from pathlib import Path

from resolveri import DEFAULT_PATH, ParameterError, Registry


def _write(params):
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8")
    json.dump({"schema": "aci/tn025-param/v0.1", "parameters": params}, f)
    f.close()
    return Path(f.name)


def _p(**kw):
    base = {"id": "x", "unit": "MW", "class": "O", "source": "lähde", "value": 1.0, "low": None, "high": None}
    base.update(kw)
    return base


class ShippedRegistry(unittest.TestCase):
    def test_loads(self):
        r = Registry(DEFAULT_PATH)
        self.assertEqual(r.get("hp2_rated_electric_mw"), 70)

    def test_open_items_are_none_not_zero(self):
        r = Registry(DEFAULT_PATH)
        self.assertIsNone(r.optional("hp2_modernisation_capex_eur"))
        with self.assertRaises(ParameterError):
            r.get("hp2_modernisation_capex_eur")

    def test_range_only_needs_variant(self):
        r = Registry(DEFAULT_PATH)
        with self.assertRaises(ParameterError):
            r.get("smr_foak_capex_eur")
        self.assertEqual(r.get("smr_foak_capex_eur", "high"), 360e6)


class Validation(unittest.TestCase):
    def test_unregistered_id_fails(self):
        r = Registry(_write([_p()]))
        with self.assertRaises(ParameterError):
            r.get("ei_ole")

    def test_missing_source_fails(self):
        with self.assertRaises(ParameterError):
            Registry(_write([_p(source="")]))

    def test_missing_unit_fails(self):
        with self.assertRaises(ParameterError):
            Registry(_write([_p(unit="")]))

    def test_unknown_class_fails(self):
        with self.assertRaises(ParameterError):
            Registry(_write([_p(**{"class": "X"})]))

    def test_open_class_with_value_fails(self):
        with self.assertRaises(ParameterError):
            Registry(_write([_p(**{"class": "?"})]))

    def test_value_without_class_open_fails(self):
        with self.assertRaises(ParameterError):
            Registry(_write([_p(value=None)]))

    def test_inverted_range_fails(self):
        with self.assertRaises(ParameterError):
            Registry(_write([_p(value=None, low=2, high=1)]))

    def test_value_outside_range_fails(self):
        with self.assertRaises(ParameterError):
            Registry(_write([_p(value=5, low=1, high=2)]))

    def test_duplicate_fails(self):
        with self.assertRaises(ParameterError):
            Registry(_write([_p(), _p()]))

    def test_unknown_variant_fails(self):
        with self.assertRaises(ParameterError):
            Registry(_write([_p()])).get("x", "mid")


class Snapshot(unittest.TestCase):
    def test_records_only_used_and_hash_changes_with_value(self):
        a = Registry(_write([_p(), _p(id="y")]))
        a.get("x")
        s1 = a.snapshot()
        self.assertEqual([p["id"] for p in s1["parameters"]], ["x"])
        b = Registry(_write([_p(value=2.0), _p(id="y")]))
        b.get("x")
        self.assertNotEqual(s1["sha256"], b.snapshot()["sha256"])

    def test_missing_is_recorded(self):
        r = Registry(_write([_p(**{"class": "?", "value": None, "source": ""})]))
        r.optional("x")
        self.assertIsNone(r.snapshot()["parameters"][0]["value"])


if __name__ == "__main__":
    unittest.main()
