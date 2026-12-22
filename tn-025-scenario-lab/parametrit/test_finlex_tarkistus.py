from __future__ import annotations

import json
import unittest

from finlex_tarkistus import REKISTERI, finlex_saadokset, jasenna, vertaa

XML = """<AknXmlList><Results>
<akomaNtoso><finlex:isInForce value="true"/><FRBRdate date="2026-03-20" name="dateConsolidated"/>
<finlex:amendedBy><finlex:statuteReference><finlex:ref href="/x">1261/1997</finlex:ref></finlex:statuteReference>
<finlex:statuteReference><finlex:ref href="/y">186/2026</finlex:ref></finlex:statuteReference>
<finlex:statuteReference><finlex:ref href="/z">1352/2025</finlex:ref></finlex:statuteReference></finlex:amendedBy></akomaNtoso>
<akomaNtoso><finlex:isInForce value="true"/><FRBRdate date="2026-01-02" name="dateConsolidated"/>
<finlex:amendedBy><finlex:statuteReference><finlex:ref href="/x">1261/1997</finlex:ref></finlex:statuteReference></finlex:amendedBy></akomaNtoso>
</Results></AknXmlList>"""


class Finlex(unittest.TestCase):
    def test_register_statutes(self):
        self.assertEqual(finlex_saadokset(json.loads(REKISTERI.read_text(encoding="utf-8"))), ["1996/1260", "2007/446"])

    def test_parse_sorts_by_year_then_number(self):
        t = jasenna(XML)
        self.assertEqual(t["muutettu_saadoksilla"], ["1261/1997", "1352/2025", "186/2026"])
        self.assertTrue(t["voimassa"])
        self.assertEqual(t["ajantasaistettu"], "2026-03-20")

    def test_parse_requires_amendment_list(self):
        with self.assertRaises(ValueError):
            jasenna("<akomaNtoso/>")

    def test_compare(self):
        vanha = {"muutettu_saadoksilla": ["1261/1997"], "voimassa": True}
        uusi = jasenna(XML)
        e = vertaa(vanha, uusi)
        self.assertEqual(e["uudet"], ["1352/2025", "186/2026"])
        self.assertFalse(e["voimassa_muuttui"])
        self.assertTrue(vertaa(None, uusi)["ensimmainen"])
        self.assertEqual(vertaa(uusi, uusi)["uudet"], [])


if __name__ == "__main__":
    unittest.main()
