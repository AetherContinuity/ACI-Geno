"""Hyväksymistestit tietomoduulille, mukaan lukien johdannaisketju.

Vain synteettistä aineistoa. Jokainen testi rakentaa oman repojuuren väliaikaishakemistoon.
Verkkokutsut estetään koko moduulin ajaksi (T-40).
Ajo: python3 -m unittest discover -s tieto/tests -v
"""
from __future__ import annotations

import contextlib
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
    "tulos": {"tyyppi": "actions-ajo", "paikannin": "100/1", "sha256": None, "manifesti_sha256": None},
    "opas_viite": "PROXYOPAS.md#aci-nve-proxy@SYNTEETTINEN",
    "kuivaharjoitus": False,
    "ajotodiste": {"actions_run_id": "100", "actions_run_attempt": 1, "pr": "PR-SYNTEETTINEN",
                   "ehdokas_sha256": "AUTO"},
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


def sinetoi(r):
    """Testiapuri: korvaa ehdokas_sha256-arvon "AUTO" rivin oikealla tiivisteellä (sopimus §4.3)."""
    if isinstance(r, dict) and isinstance(r.get("ajotodiste"), dict) \
            and r["ajotodiste"].get("ehdokas_sha256") == "AUTO":
        r = copy.deepcopy(r)
        r["ajotodiste"]["ehdokas_sha256"] = vt.ehdokas_tiiviste(r)
    return r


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
        rivit = [sinetoi(r) for r in rivit]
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
          ajotodiste={"actions_run_id": run, "actions_run_attempt": 1, "pr": "PR-SYNTEETTINEN",
                      "ehdokas_sha256": "AUTO"},
          tulos={"tyyppi": "actions-ajo", "paikannin": f"{run}/1", "sha256": None, "manifesti_sha256": None})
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
          ajotodiste={"actions_run_id": run, "actions_run_attempt": 1, "pr": "PR-SYNTEETTINEN",
                      "ehdokas_sha256": "AUTO"},
          tulos={"tyyppi": "actions-ajo", "paikannin": f"{run}/1", "sha256": None, "manifesti_sha256": None})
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
        r["tulos"] = {"tyyppi": "repo-polku", "paikannin": "tieto/umm.csv", "sha256": None, "manifesti_sha256": None}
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
              ajotodiste={"actions_run_id": None, "actions_run_attempt": None, "pr": "PR-SYNTEETTINEN",
                          "ehdokas_sha256": None},
              tulos={"tyyppi": "ei-julkaistu", "paikannin": None, "sha256": None, "manifesti_sha256": None})
        self.loki([r])
        self.hyvaksytty()

    def test_T13_tyotila_suora(self):
        r = b(haku_id="tyotila:claude:1", ymparisto="tyotila", kohde={"lahde": "FMI", "proxy": None},
              ajotodiste={"actions_run_id": None, "actions_run_attempt": None, "pr": "PR-SYNTEETTINEN",
                          "ehdokas_sha256": None},
              tulos={"tyyppi": "ei-julkaistu", "paikannin": None, "sha256": None, "manifesti_sha256": None},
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
                   ajotodiste={"actions_run_id": "101", "actions_run_attempt": 1, "pr": "PR-SYNTEETTINEN",
                               "ehdokas_sha256": "AUTO"},
                   tulos={"tyyppi": "actions-ajo", "paikannin": "101/1", "sha256": None, "manifesti_sha256": None},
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
                   ajotodiste={"actions_run_id": "101", "actions_run_attempt": 1, "pr": "PR-SYNTEETTINEN",
                               "ehdokas_sha256": "AUTO"},
                   tulos={"tyyppi": "actions-ajo", "paikannin": "101/1", "sha256": None, "manifesti_sha256": None})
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
                     ajotodiste={"actions_run_id": "100", "actions_run_attempt": 1, "pr": None,
                                 "ehdokas_sha256": "AUTO"})])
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
        mt = json.dumps(m, ensure_ascii=False).encode("utf-8")
        self.kirjoita("tieto/syotteet/synteettinen.json", mt, binaari=True)
        r = b(tulos={"tyyppi": "repo-polku", "paikannin": "tieto/syotteet/synteettinen.csv", "sha256": sha,
                     "manifesti_sha256": hashlib.sha256(mt).hexdigest()})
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
                r = b(tulos={"tyyppi": "repo-polku", "paikannin": paikannin, "sha256": "0" * 64,
                             "manifesti_sha256": None})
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
from datetime import date, datetime, timedelta, timezone  # noqa: E402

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


def era5_vastaus(url):
    """Synteettinen proxyvastaus pyynnön päivämääristä (end sisältyy)."""
    from urllib.parse import parse_qs, urlparse
    from datetime import datetime as _dt, timedelta as _td
    q = parse_qs(urlparse(url).query)
    a = _dt.strptime(q["start"][0], "%Y-%m-%d")
    tunnit = ((_dt.strptime(q["end"][0], "%Y-%m-%d") - a).days + 1) * 24
    ajat = [(a + _td(hours=h)).strftime("%Y-%m-%dT%H:%M") for h in range(tunnit)]
    return json.dumps({"source": "synteettinen", "n": tunnit, "time": ajat,
                       "temperature_2m": [round(-5 + 0.1 * (h % 24), 1) for h in range(tunnit)]}).encode()


class KeraajaPohja(Pohja):
    def keraa(self, aid="kuopio", alku="2024-12-31", loppu="2025-01-02"):
        self.kutsut = []

        def tupla(url):
            self.kutsut.append(url)
            return 200, era5_vastaus(url)
        vanha_hae, vanha_env = et.hae, dict(os.environ)
        et.hae = tupla
        os.environ.update(GITHUB_RUN_ID="700", GITHUB_RUN_ATTEMPT="1", GITHUB_SHA="0" * 40)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                return et.main(["--alku", alku, "--loppu", loppu, f"--aineisto-id={aid}",
                                "--kattavuus", "jatkuva-vali", "--repo-juuri", self.juuri])
        finally:
            et.hae = vanha_hae
            os.environ.clear()
            os.environ.update(vanha_env)

    def aja_vaihe(self, vaihe):
        ulos = io.StringIO()
        koodi = vt.aja(["--repo-juuri", self.juuri, "--vaihe", vaihe], ulos=ulos)
        self.tuloste = ulos.getvalue()
        return koodi

    def lue_rivi(self):
        with open(os.path.join(self.juuri, "tieto/loki/haut.jsonl"), encoding="utf-8") as f:
            return json.loads(f.read().splitlines()[-1])

    def viimeistele(self, rivi, **muutokset):
        r = copy.deepcopy(rivi)
        r["ihmistarkastus"] = {"tarkistaja": "synteettinen-tarkastaja", "aika_utc": "2099-01-01T00:00:00Z",
                               "runko_ja_ansat": True, "julkaisu_ja_salaisuus": True}
        r["ajotodiste"]["pr"] = "PR-SYNTEETTINEN"
        for k, val in muutokset.items():
            r[k] = val
        return r


class V011Testit(KeraajaPohja):
    """Sopimus v0.1.1: T-41…T-52."""

    def test_T41_repojuuri(self):
        self.kirjoita("tn-025-scenario-lab/tieto/proxyt.json", "{rikki")
        self.kirjoita("tn-025-scenario-lab/tieto/loki/haut.jsonl", "{rikki\n")
        self.loki([B])
        self.hyvaksytty()

    def test_T42_julkaisu(self):
        sy = SyoteTestit("test_T30_kelvollinen_syote")
        sy.juuri, sy.kirjoita, sy.loki = self.juuri, self.kirjoita, self.loki
        perus = manifesti(None)["julkaisu"]
        virheelliset = [
            {k: v for k, v in perus.items() if k != "luokka"},
            {k: v for k, v in perus.items() if k != "lahdeviite"},
            {k: v for k, v in perus.items() if k != "lisenssi"},
            dict(perus, lahdeviite="   "), dict(perus, lisenssi=""), dict(perus, luokka="salainen"),
            dict(perus, luokka="ei-julkaistu"),
        ]
        for ju in virheelliset:
            with self.subTest(ju=ju):
                SyoteTestit.syote(sy, julkaisu=ju)
                self.hylatty("E-SYOTE-JULKAISU")
        for luokka in ("julkinen", "kooste"):
            SyoteTestit.syote(sy, julkaisu=dict(perus, luokka=luokka))
            self.hyvaksytty()

    def test_T43_keraajan_paivat(self):
        self.assertEqual(self.keraa(), 0)
        self.assertEqual(len(self.kutsut), 1)
        self.assertIn("start=2024-12-31", self.kutsut[0])
        self.assertIn("end=2025-01-01", self.kutsut[0])
        with open(os.path.join(self.juuri, "tieto/syotteet/kuopio.csv")) as f:
            self.assertEqual(len(f.read().splitlines()) - 1, 48)
        with open(os.path.join(self.juuri, "tieto/syotteet/kuopio.json")) as f:
            m = json.load(f)
        self.assertEqual((m["alku_utc"], m["loppu_utc"]), ("2024-12-31T00:00:00Z", "2025-01-02T00:00:00Z"))

    def test_T44_era5_rajat(self):
        for start, end, ok in (("2025-01-01", "2026-02-04", True), ("2025-01-01", "2026-02-05", False),
                               ("2025-01-02", "2025-01-01", False)):
            with self.subTest(start=start, end=end):
                r = b()
                r["pyynto"]["parametrit"].update(start=start, end=end)
                self.loki([r])
                if ok:
                    self.hyvaksytty()
                else:
                    self.hylatty("E-ERA5-IKKUNA")
        for paivat, ok in ((400, True), (401, False)):
            with self.subTest(manifestipaivat=paivat):
                ajat = [datetime(2024, 1, 1, tzinfo=timezone.utc) + timedelta(hours=h) for h in range(paivat * 24)]
                csv = "aika_utc,lampotila_c\n" + "".join(t.strftime("%Y-%m-%dT%H:%M:%SZ") + ",1.0\n" for t in ajat)
                loppu = (ajat[-1] + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
                sy = SyoteTestit("test_T30_kelvollinen_syote")
                sy.juuri, sy.kirjoita, sy.loki = self.juuri, self.kirjoita, self.loki
                SyoteTestit.syote(sy, csv=csv, loppu_utc=loppu)
                if ok:
                    self.hyvaksytty()
                else:
                    self.hylatty("E-ERA5-IKKUNA")

    def test_T45_ds105(self):
        par = {"ds": 105, "start": "2026-01-01T00:00:00Z", "end": "2026-01-01T01:00:00Z", "size": 2}
        for tarkoitus in ("Spot-hinta", "Kulutuksen vertailu"):
            with self.subTest(tarkoitus=tarkoitus):
                r = fingrid(parametrit=par)
                r["tarkoitus"] = tarkoitus
                self.loki([r])
                self.hylatty("E-FINGRID-DS105")

    def test_T46_tunnisteet(self):
        for aid in ("", "A", "-a", "_a", "a/b", "a.b", "x" * 65, "abc\n", "../x"):
            with self.subTest(keraaja=aid):
                self.assertEqual(self.keraa(aid=aid), 2)
                self.assertEqual(self.kutsut, [])
        for aid in ("A", "-a", "a.b", "x" * 65, "abc\n"):
            with self.subTest(validaattori=aid):
                m = manifesti(None, aineisto_id=aid, data=None, sha256=None, rivit=0,
                              loppu_utc="2024-01-01T00:00:00Z",
                              julkaisu={"luokka": "ei-julkaistu", "lahdeviite": "S", "lisenssi": "S"})
                self.kirjoita("tieto/syotteet/x.json", json.dumps(m))
                self.loki([B])
                self.hylatty("E-SYOTE-ID")
                os.remove(os.path.join(self.juuri, "tieto/syotteet/x.json"))
        for aid in ("a", "a" * 64):
            with self.subTest(kelvollinen=aid):
                self.assertEqual(self.keraa(aid=aid), 0)

    def test_T47_ei_ylikirjoitusta(self):
        for paate in (".csv", ".json"):
            with self.subTest(paate=paate):
                self.loki([])
                self.kirjoita("tieto/syotteet/olemassa" + paate, "x")
                self.assertEqual(self.keraa(aid="olemassa"), 2)
                self.assertEqual(self.kutsut, [])
                with open(os.path.join(self.juuri, "tieto/syotteet/olemassa" + paate)) as f:
                    self.assertEqual(f.read(), "x")
                with open(os.path.join(self.juuri, "tieto/loki/haut.jsonl")) as f:
                    self.assertEqual(f.read(), "")
                os.remove(os.path.join(self.juuri, "tieto/syotteet/olemassa" + paate))

    def test_T48_odottava_ihmistarkastus(self):
        self.assertEqual(self.keraa(), 0)
        self.assertEqual(self.aja_vaihe("actions-ehdokas"), 0, self.tuloste)
        self.assertEqual(self.aja_vaihe("lopullinen"), 1)
        self.assertIn("E-IHMISTARKASTUS-ODOTTAA", self.koodit())
        ehdokas = self.lue_rivi()
        osittain = copy.deepcopy(ehdokas)
        osittain["ihmistarkastus"]["tarkistaja"] = "joku"
        umm = copy.deepcopy(U)
        umm["ihmistarkastus"] = {k: None for k in vt.TARKASTUS_KENTAT}
        tyotila = b(haku_id="tyotila:claude:1", ymparisto="tyotila",
                    ajotodiste={"actions_run_id": None, "actions_run_attempt": None, "pr": "P",
                                "ehdokas_sha256": None},
                    tulos={"tyyppi": "ei-julkaistu", "paikannin": None, "sha256": None, "manifesti_sha256": None},
                    ihmistarkastus={k: None for k in vt.TARKASTUS_KENTAT})
        for nimi, rivit, koodi in (("osittain", [osittain], "E-IHMISTARKASTUS"),
                                   ("umm", [ehdokas, umm], "E-IHMISTARKASTUS-ODOTTAA"),
                                   ("tyotila", [ehdokas, tyotila], "E-IHMISTARKASTUS-ODOTTAA")):
            for vaihe in ("actions-ehdokas", "lopullinen"):
                with self.subTest(nimi=nimi, vaihe=vaihe):
                    self.loki(rivit)
                    self.assertEqual(self.aja_vaihe(vaihe), 1)
                    self.assertIn(koodi, self.koodit(), self.tuloste)

    def test_T49_viimeistely(self):
        self.assertEqual(self.keraa(), 0)
        ehdokas = self.lue_rivi()
        self.loki([self.viimeistele(ehdokas)])
        self.assertEqual(self.aja_vaihe("lopullinen"), 0, self.tuloste)
        tapaukset = (("tarkistaja", "", "E-IHMISTARKASTUS"),
                     ("aika_utc", "2000-01-01T00:00:00Z", "E-IHMISTARKASTUS-AIKA"),
                     ("runko_ja_ansat", False, "E-IHMISTARKASTUS"),
                     ("julkaisu_ja_salaisuus", False, "E-IHMISTARKASTUS"))
        for kentta, arvo, koodi in tapaukset:
            with self.subTest(kentta=kentta):
                r = self.viimeistele(ehdokas)
                r["ihmistarkastus"][kentta] = arvo
                self.loki([r])
                self.assertEqual(self.aja_vaihe("lopullinen"), 1)
                self.assertIn(koodi, self.koodit())
        r = self.viimeistele(ehdokas)
        r["ajotodiste"]["pr"] = None
        self.loki([r])
        self.assertEqual(self.aja_vaihe("lopullinen"), 1)
        self.assertIn("E-TODISTE", self.koodit())

    def test_T50_ehdokkaan_tiedostot(self):
        self.assertEqual(self.keraa(), 0)
        ehdokas = self.lue_rivi()
        csv_polku = os.path.join(self.juuri, "tieto/syotteet/kuopio.csv")
        with open(csv_polku, "rb") as f:
            alkuperainen = f.read()
        os.remove(csv_polku)
        self.assertEqual(self.aja_vaihe("actions-ehdokas"), 1)
        self.assertTrue(self.koodit() & {"E-TULOS-POLKU", "E-SYOTE-POLKU"})
        self.kirjoita("tieto/syotteet/kuopio.csv", alkuperainen.replace(b"-5.0", b"-5.1", 1), binaari=True)
        self.assertEqual(self.aja_vaihe("actions-ehdokas"), 1)
        self.assertTrue(self.koodit() & {"E-TULOS-SHA256", "E-SYOTE-SHA256"})
        self.kirjoita("tieto/syotteet/kuopio.csv", alkuperainen, binaari=True)
        self.assertEqual(self.aja_vaihe("actions-ehdokas"), 0, self.tuloste)
        self.loki([self.viimeistele(ehdokas)])
        self.assertEqual(self.aja_vaihe("lopullinen"), 0, self.tuloste)
        r = self.viimeistele(ehdokas)
        r["tulos"] = dict(r["tulos"], tyyppi="actions-ajo", paikannin="700/1")
        self.loki([r])
        self.assertEqual(self.aja_vaihe("lopullinen"), 1)
        self.assertIn("E-TULOS-TYYPPI", self.koodit())

    def test_T51_muut_muutokset_hylataan(self):
        self.assertEqual(self.keraa(), 0)
        ehdokas = self.lue_rivi()
        muutokset = {
            "parametri": lambda r: r["pyynto"]["parametrit"].update(lat=60.0),
            "tila": lambda r: r.update(tila="tyhja"),
            "tulos.sha256": lambda r: r["tulos"].update(sha256="0" * 64),
            "alku_utc": lambda r: r.update(alku_utc="2026-01-01T00:00:00Z"),
        }
        for nimi, muuta in muutokset.items():
            with self.subTest(nimi):
                r = self.viimeistele(ehdokas)
                muuta(r)
                self.loki([r])
                self.assertEqual(self.aja_vaihe("lopullinen"), 1)
                self.assertIn("E-EHDOKAS-TIIVISTE", self.koodit(), self.tuloste)

    def test_T52_manifestin_tiiviste(self):
        self.assertEqual(self.keraa(), 0)
        ehdokas = self.lue_rivi()
        self.loki([self.viimeistele(ehdokas)])
        mpolku = os.path.join(self.juuri, "tieto/syotteet/kuopio.json")
        with open(mpolku, "rb") as f:
            alkuperainen = f.read()
        self.kirjoita("tieto/syotteet/kuopio.json", alkuperainen.replace(b"\n}", b" \n}"), binaari=True)
        self.assertEqual(self.aja_vaihe("lopullinen"), 1)
        self.assertIn("E-TULOS-SHA256", self.koodit())
        self.kirjoita("tieto/syotteet/kuopio.json", alkuperainen, binaari=True)
        r = self.viimeistele(ehdokas)
        r["tulos"]["manifesti_sha256"] = None
        self.loki([r])
        self.assertEqual(self.aja_vaihe("lopullinen"), 1)
        self.assertIn("E-SYOTE-HAKULINKKI", self.koodit())


class JohdannainenTestit(Pohja):
    """Johdannaisvaiheen lähde-, muunnos- ja tulosketjun hyväksymistestit."""

    def rakenna(self):
        import hashlib
        csv_data = "aika_utc,lampotila_c\n2024-01-01T00:00:00Z,1.0\n"
        raw_data = "aika_utc,lampotila_c\n2024-01-01T00:00:00Z,0.5\n"
        report_data = json.dumps({"menetelma": "lineaarinen interpolointi", "interpoloituja": 1, "interpolaatiot": [{}], "raaka_aineisto": {"rivit": 1, "csv_sha256": hashlib.sha256(raw_data.encode("utf-8")).hexdigest()}, "taydennetty_aineisto": {"rivit": 2, "csv_sha256": hashlib.sha256(csv_data.encode("utf-8")).hexdigest()}})
        self.kirjoita("fmi-diagnostiikka/raw.csv", raw_data)
        self.kirjoita("fmi-diagnostiikka/report.json", report_data)
        self.kirjoita("tieto/syotteet/derived.csv", csv_data)
        sha = lambda x: hashlib.sha256(x.encode("utf-8")).hexdigest()
        manifest = {
            "skeema": "tn025-syote/1", "aineisto_id": "derived", "haku_id": "johdannainen:derived:v1",
            "data": "derived.csv", "sha256": sha(csv_data), "suure": "ulkolampotila", "yksikko": "°C",
            "aikaleima": "UTC", "vali_sekuntia": 3600, "alku_utc": "2024-01-01T00:00:00Z",
            "loppu_utc": "2024-01-01T01:00:00Z", "rivit": 1, "kattavuus": "jatkuva-vali",
            "provenienssi": {"luokka": "A", "aineistolaji": "laskettu", "kuvaus": "Synteettinen johdannainen",
                "lahde_url": "https://example.invalid/source", "paikannin": "synteettinen lähde",
                "epavarmuus": "Synteettinen testi", "korvaa_paikallisen_havainnon": False},
            "rekisteri_viite": "synteettinen", "julkaisu": {"luokka": "julkinen",
                "lahdeviite": "synteettinen", "lisenssi": "synteettinen"}
        }
        manifest_text = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
        self.kirjoita("tieto/syotteet/derived.json", manifest_text)
        event = {
            "skeema": "tn025-haku/1", "haku_id": "johdannainen:derived:v1",
            "alku_utc": "2026-12-03T10:00:00Z", "loppu_utc": "2026-12-03T10:00:10Z",
            "ymparisto": "actions", "tekija": "synteettinen-johdannainen", "laji": "johdannainen",
            "ihmistarkastus": {"tarkistaja": "testaaja", "aika_utc": "2026-12-03T10:00:11Z",
                "runko_ja_ansat": True, "julkaisu_ja_salaisuus": True},
            "lahde_haku_id": "actions:123:1",
            "lahde_ajo": {"actions_run_id": "123", "actions_run_attempt": 1, "artifact_id": "456",
                "artifact_sha256": "a"*64, "ehdokas_sha256": "b"*64, "lahde_tila": "tyhja", "lahde_tulos_tyyppi": "ei-julkaistu", "arkisto_polku": None, "arkisto_gzip_sha256": None, "alkuperainen_rivi_sha256": None},
            "muunnos": {"menetelma": "lineaarinen interpolointi", "raportti_polku": "fmi-diagnostiikka/report.json", "raportti_sha256": sha(report_data),
                "raaka_polku": "fmi-diagnostiikka/raw.csv", "raaka_sha256": sha(raw_data),
                "havaintoja": 1, "interpoloituja": 1},
            "tuonti": {"actions_run_id": "789", "actions_run_attempt": 1},
            "tulos": {"data_polku": "tieto/syotteet/derived.csv", "data_sha256": sha(csv_data),
                "manifesti_polku": "tieto/syotteet/derived.json", "manifesti_sha256": sha(manifest_text)}
        }
        self.loki([event])

    def test_johdannainen_hyvaksytaan_ja_linkittyy_manifestiin(self):
        self.rakenna()
        self.hyvaksytty()

    def test_johdannaisen_arkistorivin_tiivisteet_tarkistetaan(self):
        import gzip
        self.rakenna()
        alkuperainen = {
            "haku_id": "actions:123:1",
            "tila": "tyhja",
            "tulos": {"tyyppi": "ei-julkaistu"},
            "ajotodiste": {"ehdokas_sha256": "b" * 64}
        }
        rivi = json.dumps(alkuperainen, separators=(",", ":")) + "\n"
        pakattu = gzip.compress(rivi.encode("utf-8"), mtime=0)
        self.kirjoita("tieto/todisteet/source.jsonl.gz", pakattu, binaari=True)
        with open(os.path.join(self.juuri, "tieto/loki/haut.jsonl"), encoding="utf-8") as f:
            tapahtuma = json.loads(f.read())
        tapahtuma["lahde_ajo"].update({
            "arkisto_polku": "tieto/todisteet/source.jsonl.gz",
            "arkisto_gzip_sha256": hashlib.sha256(pakattu).hexdigest(),
            "alkuperainen_rivi_sha256": hashlib.sha256(rivi.encode("utf-8")).hexdigest()
        })
        self.loki([tapahtuma])
        self.hyvaksytty()
        self.kirjoita("tieto/todisteet/source.jsonl.gz", pakattu[:-1] + b"x", binaari=True)
        self.hylatty("E-JOHDANNAINEN-SHA256")

    def test_johdannaisen_raaka_sha256_tarkistetaan(self):
        self.rakenna()
        self.kirjoita("fmi-diagnostiikka/raw.csv", "muutettu")
        self.hylatty("E-JOHDANNAINEN-SHA256")

    def test_johdannainen_ei_salli_virheellista_lahdehakua(self):
        self.rakenna()
        p = os.path.join(self.juuri, "tieto/loki/haut.jsonl")
        with open(p, encoding="utf-8") as f:
            event = json.loads(f.read())
        event["lahde_haku_id"] = "ei-alkuperainen"
        self.loki([event])
        self.hylatty("E-JOHDANNAINEN")

    def test_johdannaisen_tulostiedosto_tarkistetaan(self):
        self.rakenna()
        self.kirjoita("tieto/syotteet/derived.csv", "muutettu")
        self.hylatty("E-JOHDANNAINEN-SHA256")

    def test_johdannaisraportin_tiiviste_tarkistetaan(self):
        self.rakenna()
        self.kirjoita("fmi-diagnostiikka/report.json", "{}")
        self.hylatty("E-JOHDANNAINEN-SHA256")
