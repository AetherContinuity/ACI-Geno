"""Hyväksymistestit T-01…T-40 (tieto/CONTRACT.md §9).

Vain synteettistä aineistoa. Jokainen testi rakentaa oman repojuuren väliaikaishakemistoon.
Verkkokutsut estetään koko moduulin ajaksi (T-40).
Ajo: python3 -m unittest discover -s tieto/tests -v
"""
from __future__ import annotations

import copy
import hashlib
import io
import json
import os
import socket
import sys
import tempfile
import unittest

TOOLS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools")
sys.path.insert(0, TOOLS)
import validoi_tieto as vt  # noqa: E402

_ALKUPERAINEN_SOCKET = socket.socket


class _EstettySocket:
    def __init__(self, *a, **k):
        raise RuntimeError("verkko estetty testeissä")


def setUpModule():
    socket.socket = _EstettySocket


def tearDownModule():
    socket.socket = _ALKUPERAINEN_SOCKET


B = {
    "skeema": "tn025-haku/1",
    "haku_id": "actions:100:1",
    "alku_utc": "2026-12-03T10:00:00Z",
    "loppu_utc": "2026-12-03T10:00:01Z",
    "ymparisto": "actions",
    "tekija": "synteettinen-testi",
    "laji": "julkinen-haku",
    "tarkoitus": "Validaattorin synteettinen testi",
    "kohde": {"lahde": "ERA5", "proxy": "aci-nve-proxy"},
    "pyynto": {
        "menetelma": "GET",
        "reitti": "/era5/hourly",
        "parametrit": {"lat": 62.89, "lng": 27.68,
                       "start": "2026-01-01T00:00:00Z", "end": "2026-01-02T00:00:00Z"},
        "post_runko": None,
    },
    "yritykset": [{"jarjestys": 1, "alku_utc": "2026-12-03T10:00:00Z",
                   "loppu_utc": "2026-12-03T10:00:01Z", "http_tila": 200, "runko": "ok",
                   "virhe_luokka": None}],
    "tila": "ok",
    "raskas": False,
    "valmis_haku": {"tarkistettu": True, "viitteet": [],
                    "perustelu": "Synteettinen testi, ei todellista aineistotarvetta"},
    "uudelleenhaku": None,
    "tulos": {"tyyppi": "actions-ajo", "paikannin": "100/1", "sha256": None},
    "opas_viite": "PROXYOPAS.md#aci-nve-proxy@SYNTEETTINEN",
    "kuivaharjoitus": False,
    "ajotodiste": {"actions_run_id": "100", "actions_run_attempt": 1, "pr": "PR-SYNTEETTINEN"},
    "ihmistarkastus": {"tarkistaja": "synteettinen-tarkastaja", "aika_utc": "2026-12-03T10:00:02Z",
                       "runko_ja_ansat": True, "julkaisu_ja_salaisuus": True},
}

U = {
    "skeema": "tn025-haku/1",
    "haku_id": "umm:synteettinen:1",
    "alku_utc": "2026-12-03T11:00:00Z",
    "loppu_utc": "2026-12-03T11:00:01Z",
    "ymparisto": "actions",
    "tekija": "synteettinen-testi",
    "laji": "umm-tapahtuma",
    "ihmistarkastus": {"tarkistaja": "synteettinen-tarkastaja", "aika_utc": "2026-12-03T11:00:02Z",
                       "runko_ja_ansat": None, "julkaisu_ja_salaisuus": True},
}

KANARIA = "UMM-SALAINEN-SISALTO"


def b(**muutokset):
    r = copy.deepcopy(B)
    r.update(muutokset)
    return r


def rivi(obj) -> str:
    return json.dumps(obj, ensure_ascii=False)


def katalogi(proxyt=vt.PROXYT):
    return {"skeema": "tn025-proxyt/1", "proxyt": [
        {"nimi": p, "dokumentaatio": "kuvattu", "ymparisto": ["tyotila", "actions"],
         "repo": f"AetherContinuity/{p}"} for p in proxyt]}


def opas(proxyt=vt.PROXYT):
    osat = ["# Synteettinen opas", ""]
    for p in proxyt:
        osat.append(f"## {p}")
        for i, k in enumerate(vt.KORTIN_KENTAT, 1):
            osat += [f"### {i}. {k}", "synteettinen", ""]
    return "\n".join(osat) + "\n"


class Pohja(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.juuri = self._tmp.name
        os.makedirs(os.path.join(self.juuri, "tieto", "loki"))
        os.makedirs(os.path.join(self.juuri, "tieto", "syotteet"))
        self.kirjoita("tieto/proxyt.json", json.dumps(katalogi()))
        self.kirjoita("tieto/PROXYOPAS.md", opas())
        self.loki([])

    def tearDown(self):
        self._tmp.cleanup()

    def kirjoita(self, polku, teksti, binaari=False):
        p = os.path.join(self.juuri, polku)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb" if binaari else "w", encoding=None if binaari else "utf-8") as f:
            f.write(teksti)

    def loki(self, rivit):
        self.kirjoita("tieto/loki/haut.jsonl", "".join(
            (r if isinstance(r, str) else rivi(r)) + "\n" for r in rivit))

    def aja(self):
        ulos = io.StringIO()
        koodi = vt.aja(["--repo-juuri", self.juuri], ulos=ulos)
        self.tuloste = ulos.getvalue()
        return koodi

    def koodit(self):
        return {r.split()[1] for r in self.tuloste.splitlines() if r.startswith("ERROR ")}

    def hyvaksytty(self):
        self.assertEqual(self.aja(), 0, self.tuloste)

    def hylatty(self, koodi):
        self.assertEqual(self.aja(), 1, self.tuloste)
        self.assertIn(koodi, self.koodit(), self.tuloste)


def fingrid(haku_id="actions:200:1", alku="2026-12-03T12:00:00.0Z", loppu="2026-12-03T12:00:01.0Z",
            parametrit=None, yritykset=None, run="200", tila="ok"):
    par = parametrit if parametrit is not None else {
        "ds": 124, "start": "2026-01-01T00:00:00Z", "end": "2026-01-01T01:00:00Z", "size": 2}
    r = b(haku_id=haku_id, alku_utc=alku, loppu_utc=loppu, tila=tila,
          kohde={"lahde": "Fingrid", "proxy": "aci-fingrid-proxy"},
          pyynto={"menetelma": "GET", "reitti": "/", "parametrit": par, "post_runko": None},
          opas_viite="PROXYOPAS.md#aci-fingrid-proxy@SYNTEETTINEN",
          ajotodiste={"actions_run_id": run, "actions_run_attempt": 1, "pr": "PR-SYNTEETTINEN"},
          tulos={"tyyppi": "actions-ajo", "paikannin": f"{run}/1", "sha256": None})
    r["yritykset"] = yritykset or [{"jarjestys": 1, "alku_utc": alku, "loppu_utc": loppu,
                                    "http_tila": 200, "runko": "ok", "virhe_luokka": None}]
    r["ihmistarkastus"]["aika_utc"] = "2026-12-03T13:00:00Z"
    return r


def vtv(haku_id, run, alku, loppu, yritykset=None, raskas=False, uudelleenhaku=None, tila="ok"):
    r = b(haku_id=haku_id, alku_utc=alku, loppu_utc=loppu, raskas=raskas, tila=tila,
          uudelleenhaku=uudelleenhaku,
          kohde={"lahde": "VTV", "proxy": "aci-avoimuus-proxy"},
          pyynto={"menetelma": "GET", "reitti": "/", "parametrit": {"r": "terms_all"}, "post_runko": None},
          opas_viite="PROXYOPAS.md#aci-avoimuus-proxy@SYNTEETTINEN",
          ajotodiste={"actions_run_id": run, "actions_run_attempt": 1, "pr": "PR-SYNTEETTINEN"},
          tulos={"tyyppi": "actions-ajo", "paikannin": f"{run}/1", "sha256": None})
    r["yritykset"] = yritykset or [{"jarjestys": 1, "alku_utc": alku, "loppu_utc": loppu,
                                    "http_tila": 200, "runko": "ok", "virhe_luokka": None}]
    r["ihmistarkastus"]["aika_utc"] = "2027-02-01T00:00:00Z"
    return r


class LokiTestit(Pohja):
    def test_T01_perusrivi(self):
        self.loki([B])
        self.hyvaksytty()

    def test_T02_tyhja(self):
        self.hyvaksytty()

    def test_T03_rikkinainen_json(self):
        self.loki([B, '{"skeema":'])
        self.hylatty("E-JSON")
        self.assertIn("tieto/loki/haut.jsonl:2", self.tuloste)
        self.assertNotIn('{"skeema":', self.tuloste)

    def test_T04_puuttuva_haku_id(self):
        r = b()
        del r["haku_id"]
        self.loki([r])
        self.hylatty("E-PAKOLLINEN")
        self.assertIn("haut.jsonl:1", self.tuloste)
        self.assertIn("haku_id", self.tuloste)

    def test_T05_lisakentta(self):
        self.loki([b(vastaus_otos="x")])
        self.hylatty("E-LISAKENTTA")

    def test_T06_kaksoisavain(self):
        self.loki([rivi(B)[:-1] + ', "tila": "ok"}'])
        self.hylatty("E-KAKSOISAVAIN")

    def test_T07_umm(self):
        self.loki([U])
        self.hyvaksytty()

    def test_T08_umm_pyynto(self):
        r = copy.deepcopy(U)
        r["pyynto"] = {"parametrit": {"q": KANARIA}}
        self.loki([r])
        self.hylatty("E-RAJOITUS")
        self.assertNotIn(KANARIA, self.tuloste)

    def test_T09_umm_tulos(self):
        r = copy.deepcopy(U)
        r["tulos"] = {"tyyppi": "repo-polku", "paikannin": "tieto/umm.csv", "sha256": None}
        self.loki([r])
        alkuperainen_open = open
        avatut = []

        def vahti(polku, *a, **k):
            avatut.append(str(polku))
            return alkuperainen_open(polku, *a, **k)
        vt.open = vahti
        try:
            self.hylatty("E-RAJOITUS")
        finally:
            del vt.open
        self.assertFalse(any("umm.csv" in p for p in avatut))

    def test_T10_umm_tyotila(self):
        r = copy.deepcopy(U)
        r["ymparisto"] = "tyotila"
        self.loki([r])
        self.hylatty("E-RAJOITUS-YMPARISTO")

    def test_T11_offrecord(self):
        for laji in ("off-record-tapahtuma", "offrecord"):
            with self.subTest(laji=laji):
                r = copy.deepcopy(U)
                r["laji"] = laji
                self.loki([r])
                self.hylatty("E-OFFRECORD")

    def test_T12_tyotila_nve(self):
        r = b(haku_id="tyotila:claude:1", ymparisto="tyotila",
              ajotodiste={"actions_run_id": None, "actions_run_attempt": None, "pr": "PR-SYNTEETTINEN"},
              tulos={"tyyppi": "ei-julkaistu", "paikannin": None, "sha256": None})
        self.loki([r])
        self.hyvaksytty()

    def test_T13_tyotila_suora(self):
        r = b(haku_id="tyotila:claude:1", ymparisto="tyotila", kohde={"lahde": "FMI", "proxy": None},
              ajotodiste={"actions_run_id": None, "actions_run_attempt": None, "pr": "PR-SYNTEETTINEN"},
              tulos={"tyyppi": "ei-julkaistu", "paikannin": None, "sha256": None},
              opas_viite="PROXYOPAS.md#aci-nve-proxy@SYNTEETTINEN")
        self.loki([r])
        self.hylatty("E-YMPARISTO")

    def test_T14_fingrid_kelvollinen(self):
        self.loki([fingrid()])
        self.hyvaksytty()

    def test_T15_fingrid_parametrit(self):
        perus = {"ds": 124, "start": "2026-01-01T00:00:00Z", "end": "2026-01-01T01:00:00Z", "size": 2}
        tapaukset = {
            "startTime": {k if k != "start" else "startTime": val for k, val in perus.items()},
            "size puuttuu": {k: val for k, val in perus.items() if k != "size"},
            "size 381": {**perus, "size": 381},
        }
        for nimi, par in tapaukset.items():
            with self.subTest(nimi):
                self.loki([fingrid(parametrit=par)])
                self.hylatty("E-FINGRID-PARAMETRI")

    def test_T16_runko_200(self):
        r = fingrid()
        r["yritykset"][0].update(runko="lahde_virhe", virhe_luokka="fingrid-429")
        self.loki([r])
        self.hylatty("E-RUNKO-200")

    def _kaksi_yritysta(self, toinen_alku, loppu):
        return [
            {"jarjestys": 1, "alku_utc": "2026-12-03T12:00:00Z", "loppu_utc": "2026-12-03T12:00:01Z",
             "http_tila": 200, "runko": "lahde_virhe", "virhe_luokka": "fingrid-429"},
            {"jarjestys": 2, "alku_utc": toinen_alku, "loppu_utc": loppu,
             "http_tila": 200, "runko": "ok", "virhe_luokka": None}]

    def test_T17_fingrid_backoff(self):
        self.loki([fingrid(alku="2026-12-03T12:00:00Z", loppu="2026-12-03T12:00:04Z",
                           yritykset=self._kaksi_yritysta("2026-12-03T12:00:03Z", "2026-12-03T12:00:04Z"))])
        self.hylatty("E-FINGRID-BACKOFF")
        self.loki([fingrid(alku="2026-12-03T12:00:00Z", loppu="2026-12-03T12:00:08Z",
                           yritykset=self._kaksi_yritysta("2026-12-03T12:00:07Z", "2026-12-03T12:00:08Z"))])
        self.hyvaksytty()

    def test_T18_fingrid_nelja_yritysta(self):
        ys = [{"jarjestys": i, "alku_utc": f"2026-12-03T12:00:{(i - 1) * 10:02d}Z",
               "loppu_utc": f"2026-12-03T12:00:{(i - 1) * 10 + 1:02d}Z", "http_tila": 503,
               "runko": "lahde_virhe", "virhe_luokka": "muu"} for i in range(1, 5)]
        self.loki([fingrid(alku="2026-12-03T12:00:00Z", loppu="2026-12-03T12:00:31Z",
                           yritykset=ys, tila="virhe")])
        self.hylatty("E-FINGRID-YRITYKSET")

    def test_T19_fingrid_vali(self):
        toinen = fingrid(haku_id="actions:201:1", run="201", alku="2026-12-03T12:00:02Z",
                         loppu="2026-12-03T12:00:03Z",
                         parametrit={"ds": 75, "start": "2026-01-01T00:00:00Z",
                                     "end": "2026-01-01T01:00:00Z", "size": 2})
        self.loki([fingrid(alku="2026-12-03T12:00:00Z", loppu="2026-12-03T12:00:01Z"), toinen])
        self.hylatty("E-FINGRID-VALI")

    def test_T20_era5_ikkuna(self):
        r = b()
        r["pyynto"]["parametrit"].update(start="2025-01-01T00:00:00Z", end="2026-02-06T00:00:00Z")
        self.loki([r])
        self.hylatty("E-ERA5-IKKUNA")
        r["pyynto"]["parametrit"].update(start="2025-01-01T00:00:00Z", end="2026-02-05T00:00:00Z")
        self.loki([r])
        self.hyvaksytty()

    def test_T21_rinnakkaiset(self):
        toinen = b(haku_id="actions:101:1",
                   ajotodiste={"actions_run_id": "101", "actions_run_attempt": 1, "pr": "PR-SYNTEETTINEN"},
                   tulos={"tyyppi": "actions-ajo", "paikannin": "101/1", "sha256": None},
                   alku_utc="2026-12-03T10:00:00.5Z", loppu_utc="2026-12-03T10:00:01.5Z")
        toinen["pyynto"]["parametrit"]["lat"] = 60.17
        toinen["yritykset"][0].update(alku_utc="2026-12-03T10:00:00.5Z", loppu_utc="2026-12-03T10:00:01.5Z")
        self.loki([B, toinen])
        self.hylatty("E-PARALLELLI")

    def test_T22_kaappausikkuna(self):
        r = b(raskas=True, alku_utc="2026-12-01T10:00:00Z", loppu_utc="2026-12-01T10:00:01Z")
        r["yritykset"][0].update(alku_utc="2026-12-01T10:00:00Z", loppu_utc="2026-12-01T10:00:01Z")
        self.loki([r])
        self.hylatty("E-KAAPPAUSIKKUNA")

    def test_T23_uudelleenhaku(self):
        toinen = b(haku_id="actions:101:1", alku_utc="2026-12-03T10:05:00Z", loppu_utc="2026-12-03T10:05:01Z",
                   ajotodiste={"actions_run_id": "101", "actions_run_attempt": 1, "pr": "PR-SYNTEETTINEN"},
                   tulos={"tyyppi": "actions-ajo", "paikannin": "101/1", "sha256": None})
        toinen["yritykset"][0].update(alku_utc="2026-12-03T10:05:00Z", loppu_utc="2026-12-03T10:05:01Z")
        toinen["ihmistarkastus"]["aika_utc"] = "2026-12-03T10:06:00Z"
        self.loki([B, toinen])
        self.hylatty("E-UUDELLEENHAKU")
        toinen["uudelleenhaku"] = {"edellinen_haku_id": "actions:100:1", "syy": "Synteettinen syy"}
        self.loki([B, toinen])
        self.hyvaksytty()

    def test_T24_vtv_30vrk(self):
        eka = vtv("actions:300:1", "300", "2026-12-03T10:00:00Z", "2026-12-03T10:00:01Z")
        toka = vtv("actions:301:1", "301", "2026-12-20T10:00:00Z", "2026-12-20T10:00:01Z",
                   uudelleenhaku={"edellinen_haku_id": "actions:300:1", "syy": "Synteettinen syy"})
        self.loki([eka, toka])
        self.hylatty("E-VTV-30VRK")

    def test_T25_vtv_lopeta(self):
        for tila in (403, 429):
            with self.subTest(tila=tila):
                ys = [{"jarjestys": 1, "alku_utc": "2026-12-03T10:00:00Z", "loppu_utc": "2026-12-03T10:00:01Z",
                       "http_tila": tila, "runko": "lahde_virhe", "virhe_luokka": "muu"},
                      {"jarjestys": 2, "alku_utc": "2026-12-03T10:00:10Z", "loppu_utc": "2026-12-03T10:00:11Z",
                       "http_tila": 200, "runko": "ok", "virhe_luokka": None}]
                self.loki([vtv("actions:300:1", "300", "2026-12-03T10:00:00Z", "2026-12-03T10:00:11Z",
                               yritykset=ys)])
                self.hylatty("E-VTV-LOPETA")

    def test_T26_vtv_raskas(self):
        self.loki([vtv("actions:300:1", "300", "2026-12-03T10:00:00Z", "2026-12-03T10:00:01Z", raskas=True)])
        self.hylatty("E-VTV-RASKAS")

    def test_T27_kuivaharjoitus_ilman_pr(self):
        self.loki([b(kuivaharjoitus=True,
                     ajotodiste={"actions_run_id": "100", "actions_run_attempt": 1, "pr": None})])
        self.hylatty("E-TODISTE")

    def test_T28_tuntematon_proxy(self):
        self.loki([b(kohde={"lahde": "ERA5", "proxy": "aci-olematon-proxy"})])
        self.hylatty("E-PROXY")

    def test_T29_katalogi_ja_opas(self):
        with self.subTest("kaksoiskappale"):
            k = katalogi()
            k["proxyt"].append(copy.deepcopy(k["proxyt"][0]))
            self.kirjoita("tieto/proxyt.json", json.dumps(k))
            self.hylatty("E-KATALOGI")
        with self.subTest("kortti puuttuu"):
            self.kirjoita("tieto/proxyt.json", json.dumps(katalogi()))
            self.kirjoita("tieto/PROXYOPAS.md", opas(vt.PROXYT[:-1]))
            self.hylatty("E-OPAS-KORTTI")


def csv_teksti(tunnit=3, poista=None, korvaa=None):
    rivit = ["aika_utc,lampotila_c"]
    for h in range(tunnit):
        if h == poista:
            continue
        rivit.append(f"2024-01-01T{h:02d}:00:00Z,{-5.0 + h:.1f}")
    if korvaa:
        rivit[korvaa[0]] = korvaa[1]
    return "\n".join(rivit) + "\n"


def manifesti(sha, rivit=3, **muutokset):
    m = {
        "skeema": "tn025-syote/1", "aineisto_id": "synteettinen", "haku_id": "actions:100:1",
        "data": "synteettinen.csv", "sha256": sha, "suure": "ulkolampotila", "yksikko": "°C",
        "aikaleima": "UTC", "vali_sekuntia": 3600, "alku_utc": "2024-01-01T00:00:00Z",
        "loppu_utc": "2024-01-01T03:00:00Z", "rivit": rivit, "kattavuus": "jatkuva-vali",
        "provenienssi": {"luokka": "A", "aineistolaji": "reanalyysi", "kuvaus": "Synteettinen reanalyysi",
                         "lahde_url": "https://example.invalid/synteettinen", "paikannin": "synteettinen ruutu",
                         "epavarmuus": "Synteettinen, ei todellista epävarmuutta",
                         "korvaa_paikallisen_havainnon": True},
        "rekisteri_viite": "tn-025-scenario-lab/S0-S1-aineistorekisteri.md#3",
        "julkaisu": {"luokka": "julkinen", "lahdeviite": "Synteettinen", "lisenssi": "Synteettinen"},
    }
    m.update(muutokset)
    return m


class SyoteTestit(Pohja):
    def syote(self, csv=None, **muutokset):
        csv = csv if csv is not None else csv_teksti()
        self.kirjoita("tieto/syotteet/synteettinen.csv", csv.encode("utf-8"), binaari=True)
        sha = hashlib.sha256(csv.encode("utf-8")).hexdigest()
        rivit = csv.count("\n") - 1
        m = manifesti(sha, rivit=rivit)
        m.update(muutokset)
        self.kirjoita("tieto/syotteet/synteettinen.json", json.dumps(m, ensure_ascii=False))
        r = b(tulos={"tyyppi": "repo-polku", "paikannin": "tieto/syotteet/synteettinen.csv", "sha256": sha})
        self.loki([r])
        return m

    def test_T30_kelvollinen_syote(self):
        self.syote()
        self.hyvaksytty()

    def test_T31_aukko(self):
        self.syote(csv=csv_teksti(poista=1))
        self.hylatty("E-SYOTE-AUKKO")

    def test_T32_sha_vaara(self):
        self.syote(sha256="0" * 64)
        self.hylatty("E-SYOTE-SHA256")

    def test_T33_arvot(self):
        tapaukset = {"tyhjä": (2, "2024-01-01T01:00:00Z,"), "NaN": (2, "2024-01-01T01:00:00Z,NaN"),
                     "kaksoisaika": (3, "2024-01-01T01:00:00Z,1.0")}
        for nimi, korvaa in tapaukset.items():
            with self.subTest(nimi):
                self.syote(csv=csv_teksti(korvaa=korvaa))
                self.assertEqual(self.aja(), 1, self.tuloste)
                self.assertTrue(self.koodit() & {"E-SYOTE-ARVO", "E-SYOTE-AIKA"}, self.tuloste)

    def test_T34_kalibrointivuosi(self):
        self.syote(kattavuus="kalibrointivuosi")
        self.hylatty("E-SYOTE-VUOSI")

    def test_T35_era5_luokka_o(self):
        m = manifesti(None)
        pr = dict(m["provenienssi"], luokka="O")
        self.syote(provenienssi=pr)
        self.hylatty("E-PROVENIENSSI")
        self.syote(provenienssi=dict(pr, luokka="A"))
        self.hyvaksytty()

    def test_T36_fmi_havainto(self):
        pr = {"luokka": "O", "aineistolaji": "havainto", "kuvaus": "Synteettinen asemahavainto",
              "lahde_url": "https://example.invalid/fmi", "paikannin": "asema 000000 (synteettinen)",
              "epavarmuus": "Synteettinen", "korvaa_paikallisen_havainnon": False}
        self.syote(provenienssi=pr)
        self.hyvaksytty()

    def test_T37_hakulinkki(self):
        self.syote(haku_id="actions:999:1")
        self.hylatty("E-SYOTE-HAKULINKKI")

    def test_T38_tulospolku(self):
        for paikannin in ("tieto/syotteet/puuttuu.csv", "../ulkopuolella.csv"):
            with self.subTest(paikannin):
                r = b(tulos={"tyyppi": "repo-polku", "paikannin": paikannin, "sha256": "0" * 64})
                self.loki([r])
                self.hylatty("E-TULOS-POLKU")


class TietosuojaTestit(Pohja):
    def test_T39_tulosteet(self):
        r = copy.deepcopy(U)
        r["pyynto"] = {"parametrit": {"q": KANARIA}}
        self.loki([r])
        self.aja()
        t08 = self.tuloste
        self.loki([B, '{"skeema":'])
        self.aja()
        t03 = self.tuloste
        self.loki([B])
        self.aja()
        ok = self.tuloste
        for teksti in (t08, t03, ok):
            for kielletty in (KANARIA, '{"skeema":', "62.89", "27.68", "2026-01-01T00:00:00Z"):
                self.assertNotIn(kielletty, teksti)

    def test_T40_verkko_estetty(self):
        self.assertIs(socket.socket, _EstettySocket)
        with self.assertRaises(RuntimeError):
            socket.socket()
        self.loki([B])
        self.hyvaksytty()


if __name__ == "__main__":
    unittest.main()


import era5_tuntisarja as et  # noqa: E402
from datetime import date  # noqa: E402

FIXTURE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "era5_synteettinen.json")


class Era5JasenninTestit(unittest.TestCase):
    """Synteettinen vastaus; ei todiste oikean rajapinnan rakenteesta (sopimus §3.2)."""

    def lue(self):
        with open(FIXTURE, "rb") as f:
            return f.read()

    def test_kelvollinen(self):
        sarja = et.jasenna(self.lue(), date(2024, 1, 1), date(2024, 1, 2))
        self.assertEqual(len(sarja), 24)
        self.assertEqual(sarja[0], ("2024-01-01T00:00:00Z", -10.0))

    def test_aukko_null_ja_rakenne_hylataan(self):
        perus = json.loads(self.lue())
        tapaukset = {
            "null": dict(perus, temperature_2m=[None] + perus["temperature_2m"][1:]),
            "aukko": dict(perus, time=perus["time"][:5] + ["2024-01-01T07:00"] + perus["time"][6:]),
            "rakenne": {"error": "x"},
            "n": dict(perus, n=23),
        }
        for nimi, d in tapaukset.items():
            with self.subTest(nimi):
                with self.assertRaises(ValueError):
                    et.jasenna(json.dumps(d).encode(), date(2024, 1, 1), date(2024, 1, 2))

    def test_vaara_tuntimaara(self):
        with self.assertRaises(ValueError):
            et.jasenna(self.lue(), date(2024, 1, 1), date(2024, 1, 3))


class TyyppiKestavyysTestit(Pohja):
    """ChatGPT:n tarkastuslöydös T-05: väärä tyyppi on validointivirhe (1), ei kaatuminen."""

    def test_katalogin_ymparisto_objekti(self):
        k = katalogi()
        k["proxyt"][0]["ymparisto"] = [{}]
        self.kirjoita("tieto/proxyt.json", json.dumps(k))
        self.hylatty("E-KATALOGI")

    def test_proxy_lista(self):
        self.loki([b(kohde={"lahde": "ERA5", "proxy": []})])
        self.hylatty("E-TYYPPI")

    def test_jokainen_kentta_vaaralla_tyypilla(self):
        def polut(o, p=()):
            if isinstance(o, dict):
                for k, val in o.items():
                    yield p + (k,)
                    yield from polut(val, p + (k,))
            elif isinstance(o, list):
                for i, val in enumerate(o):
                    yield p + (i,)
                    yield from polut(val, p + (i,))
        for perus in (B, U):
            for polku in polut(perus):
                for arvo in ([], {}, 1, None, "x", True, [{}], -1.5, "../x"):
                    r = copy.deepcopy(perus)
                    o = r
                    for k in polku[:-1]:
                        o = o[k]
                    o[polku[-1]] = arvo
                    self.loki([r])
                    self.assertIn(self.aja(), (0, 1), (polku, arvo))


class Era5PolkuTestit(Pohja):
    """ChatGPT:n tarkastuslöydös T-01: aineisto_id ei saa johtaa syötehakemiston ulkopuolelle."""

    def aja_keraaja(self, aid):
        vanha = dict(os.environ)
        os.environ.update(GITHUB_RUN_ID="1", GITHUB_RUN_ATTEMPT="1")
        try:
            return et.main(["--alku", "2024-01-01", "--loppu", "2024-01-02", "--aineisto-id", aid,
                            "--kattavuus", "jatkuva-vali", "--tarkistaja", "t", "--repo-juuri", self.juuri])
        finally:
            os.environ.clear()
            os.environ.update(vanha)

    def test_polkuhyokkays_hylataan_ennen_hakua(self):
        for aid in ("../x", "/tmp/x", "a/b", "", "A", "x" * 65):
            with self.subTest(aid=aid):
                self.assertEqual(self.aja_keraaja(aid), 2)

    def test_olemassa_olevaa_ei_ylikirjoiteta(self):
        self.kirjoita("tieto/syotteet/olemassa.csv", "x")
        self.assertEqual(self.aja_keraaja("olemassa"), 2)
        with open(os.path.join(self.juuri, "tieto", "syotteet", "olemassa.csv")) as f:
            self.assertEqual(f.read(), "x")
