#!/usr/bin/env python3
"""Tietomoduulin validointityökalu (tieto/CONTRACT.md §8).

Tarkistaa hakulokin (tieto/loki/haut.jsonl), proxykatalogin (tieto/proxyt.json),
proxyoppaan korttirakenteen (tieto/PROXYOPAS.md) ja syötemanifestit (tieto/syotteet/).

Ei verkkopyyntöjä, ei tiedostomuutoksia, ei validoitavan datan tulostusta.
Virherivi: ERROR <koodi> <tiedosto>:<rivi> <viesti ilman syötearvoja>.
Paluuarvo 0 = hyväksytty, 1 = validointivirhe, 2 = käynnistys-, argumentti- tai I/O-virhe.

Vain Pythonin vakiokirjasto.
"""
from __future__ import annotations

import argparse
import copy
import csv
import gzip
import hashlib
import io
import json
import math
import os
import re
import sys
from datetime import datetime, timedelta, timezone

LOKI_SKEEMA = "tn025-haku/1"
SYOTE_SKEEMA = "tn025-syote/1"
KATALOGI_SKEEMA = "tn025-proxyt/1"

# Lähtöaineiston §2:n 12 proxya (sopimus §2). Muita ei hyväksytä.
PROXYT = (
    "aci-fingrid-proxy", "aci-entsoe-proxy", "aci-pxweb-proxy", "aci-policy-proxy",
    "aci-ecb-proxy", "aci-yva-proxy", "aci-avoimuus-proxy", "aci-nve-proxy",
    "aci-corine-proxy", "aci-metsa-proxy", "aci-baltic-proxy", "aci-transmission-proxy",
)

# Sopimus §7.1: kortin kentät tässä järjestyksessä.
KORTIN_KENTAT = (
    "Tila ja todennettu ajankohta",
    "Lähteet ja käyttöympäristö",
    "Omat lähdemateriaalit",
    "Reitit, parametrit ja metodit",
    "Vastauksen tarkistus ja hiljaiset ansat",
    "Säästeliäs käyttö",
    "Käyttöehdot ja julkaisu",
    "Olemassa olevat työkalut ja valmiit tulokset",
    "Provenienssi ja syötekerros",
    "Tuntemattomat ja muutoshistoria",
)

YHTEISET = ("skeema", "haku_id", "alku_utc", "loppu_utc", "ymparisto", "tekija", "laji",
            "ihmistarkastus")
JULKINEN_LISA = ("tarkoitus", "kohde", "pyynto", "yritykset", "tila", "raskas", "valmis_haku",
                 "uudelleenhaku", "tulos", "opas_viite", "kuivaharjoitus", "ajotodiste")
UMM_KENTAT = frozenset(YHTEISET)
JOHDANNAIS_KENTAT = ("lahde_haku_id", "lahde_ajo", "muunnos", "tuonti", "tulos")
TARKASTUS_KENTAT = ("tarkistaja", "aika_utc", "runko_ja_ansat", "julkaisu_ja_salaisuus")
YRITYS_KENTAT = ("jarjestys", "alku_utc", "loppu_utc", "http_tila", "runko", "virhe_luokka")

MANIFESTI_KENTAT = ("skeema", "aineisto_id", "haku_id", "data", "sha256", "suure", "yksikko",
                    "aikaleima", "vali_sekuntia", "alku_utc", "loppu_utc", "rivit", "kattavuus",
                    "provenienssi", "rekisteri_viite", "julkaisu")
PROVENIENSSI_KENTAT = ("luokka", "aineistolaji", "kuvaus", "lahde_url", "paikannin", "epavarmuus",
                       "korvaa_paikallisen_havainnon")
JULKAISU_KENTAT = ("luokka", "lahdeviite", "lisenssi")  # [A] rakentajan tarkennus §3.3:n kuvaukseen
JULKAISULUOKAT = ("julkinen", "kooste", "ei-julkaistu")

LUOKAT = ("O", "P", "S", "A", "H", "?")
AINEISTOLAJIT = ("havainto", "reanalyysi", "laskettu", "ennuste")

SALAISUUS = re.compile(r"authorization|token|secret|password|passwd|api[_-]?key|access[_-]?key|"
                       r"private[_-]?key|credential|cookie|session[_-]?id", re.I)
OFFRECORD = re.compile(r"off.?record|offrecord|luottamuksel", re.I)
AIKA = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d{1,6})?Z$")
PVM = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
OPAS_VIITE = re.compile(r"^PROXYOPAS\.md#([A-Za-z0-9_-]+)@(\S+)$")
KENTTANIMI = re.compile(r"^[a-z_]{1,40}$")
LUKU = re.compile(r"^-?\d+(\.\d+)?$")
AINEISTO_ID = re.compile(r"[a-z0-9][a-z0-9_-]{0,63}")  # käytetään fullmatchilla (sopimus §3.3)

FINGRID = "aci-fingrid-proxy"
NVE = "aci-nve-proxy"
VTV = "aci-avoimuus-proxy"
FINGRID_KIELLETYT = ("startTime", "endTime", "page", "pageSize", "limit", "perPage", "count", "rows")


class Virheet:
    def __init__(self):
        self.lista: list[tuple[str, int, str, str]] = []

    def lisaa(self, koodi: str, tiedosto: str, rivi: int, viesti: str) -> None:
        self.lista.append((tiedosto, rivi, koodi, viesti))

    def tulosta(self, ulos) -> None:
        for tiedosto, rivi, koodi, viesti in sorted(set(self.lista)):
            print(f"ERROR {koodi} {tiedosto}:{rivi} {viesti}", file=ulos)


class KaksoisAvain(ValueError):
    pass


class EiAarellinen(ValueError):
    pass


def _parit(parit):
    d = {}
    for k, v in parit:
        if k in d:
            raise KaksoisAvain()
        d[k] = v
    return d


def _vakio(_nimi):
    raise EiAarellinen()


def lue_json(teksti: str):
    return json.loads(teksti, object_pairs_hook=_parit, parse_constant=_vakio)


def kentta(nimi) -> str:
    """Kenttänimi virheviestiin vain, jos se on tavallinen tunniste."""
    return nimi if isinstance(nimi, str) and KENTTANIMI.match(nimi) else "<kenttä>"


def aika(arvo):
    if not isinstance(arvo, str) or not AIKA.match(arvo):
        return None
    try:
        return datetime.fromisoformat(arvo.replace("Z", "+00:00"))
    except ValueError:
        return None


def on_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def kanoninen(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def ehdokas_tiiviste(rivi: dict) -> str:
    """Sopimus §4.3: rivin kanoninen tiiviste ilman ihmisen täydennettäviä kenttiä."""
    c = copy.deepcopy(rivi)
    c.pop("ihmistarkastus", None)
    a = c.get("ajotodiste")
    if isinstance(a, dict):
        a.pop("pr", None)
        a.pop("ehdokas_sha256", None)
    return hashlib.sha256(kanoninen(c).encode("utf-8")).hexdigest()


def sha256_tiedosto(polku: str) -> str:
    h = hashlib.sha256()
    with open(polku, "rb") as f:
        for pala in iter(lambda: f.read(1 << 16), b""):
            h.update(pala)
    return h.hexdigest()


def turvallinen_polku(juuri: str, suhteellinen) -> str | None:
    """Palauttaa absoluuttisen polun vain, jos se on juuren sisällä ilman '..'-osia."""
    if not isinstance(suhteellinen, str) or not suhteellinen or os.path.isabs(suhteellinen):
        return None
    osat = suhteellinen.replace("\\", "/").split("/")
    if any(o in ("..", "") for o in osat):
        return None
    tulos = os.path.realpath(os.path.join(juuri, *osat))
    if os.path.commonpath([tulos, os.path.realpath(juuri)]) != os.path.realpath(juuri):
        return None
    return tulos


def etsi_avaimet(obj, ehto) -> bool:
    if isinstance(obj, dict):
        return any(ehto(k) or etsi_avaimet(v, ehto) for k, v in obj.items())
    if isinstance(obj, list):
        return any(etsi_avaimet(v, ehto) for v in obj)
    return False


# ---------------------------------------------------------------- katalogi ja opas

def lue_katalogi(juuri: str, v: Virheet) -> dict[str, dict]:
    tiedosto = "tieto/proxyt.json"
    with open(os.path.join(juuri, tiedosto), encoding="utf-8") as f:
        teksti = f.read()
    try:
        data = lue_json(teksti)
    except KaksoisAvain:
        v.lisaa("E-KAKSOISAVAIN", tiedosto, 0, "kaksoisavain")
        return {}
    except (ValueError, EiAarellinen):
        v.lisaa("E-JSON", tiedosto, 0, "rikkinäinen JSON")
        return {}
    if not isinstance(data, dict) or set(data) != {"skeema", "proxyt"} \
            or data.get("skeema") != KATALOGI_SKEEMA or not isinstance(data.get("proxyt"), list):
        v.lisaa("E-KATALOGI", tiedosto, 0, "katalogin rakenne")
        return {}
    katalogi: dict[str, dict] = {}
    for i, p in enumerate(data["proxyt"]):
        avaimet = {"nimi", "dokumentaatio", "ymparisto", "repo"}
        if not isinstance(p, dict) or set(p) != avaimet:
            v.lisaa("E-KATALOGI", tiedosto, 0, f"alkio {i}: kentät")
            continue
        nimi = p["nimi"]
        if not isinstance(nimi, str) or nimi not in PROXYT:
            v.lisaa("E-KATALOGI", tiedosto, 0, f"alkio {i}: tuntematon proxy")
            continue
        if nimi in katalogi:
            v.lisaa("E-KATALOGI", tiedosto, 0, f"alkio {i}: kaksoiskappale")
            continue
        ymp = p["ymparisto"]
        if p["dokumentaatio"] not in ("kuvattu", "puutteellinen") or not isinstance(ymp, list) \
                or not all(isinstance(x, str) for x in ymp) or len(set(ymp)) != len(ymp) or not set(ymp) <= {"tyotila", "actions"} \
                or p["repo"] != f"AetherContinuity/{nimi}":
            v.lisaa("E-KATALOGI", tiedosto, 0, f"alkio {i}: arvot")
            continue
        katalogi[nimi] = p
    if set(katalogi) != set(PROXYT):
        v.lisaa("E-KATALOGI", tiedosto, 0, "katalogista puuttuu proxy")
    return katalogi


def lue_opas(juuri: str, katalogi: dict, v: Virheet) -> set[str]:
    tiedosto = "tieto/PROXYOPAS.md"
    with open(os.path.join(juuri, tiedosto), encoding="utf-8") as f:
        rivit = f.read().split("\n")
    osiot: dict[str, list[tuple[int, str]]] = {}
    nykyinen = None
    for n, r in enumerate(rivit, 1):
        if r.startswith("## "):
            nykyinen = r[3:].strip()
            if nykyinen in osiot:
                v.lisaa("E-OPAS-KORTTI", tiedosto, n, "kaksoisosio")
            osiot.setdefault(nykyinen, [])
        elif r.startswith("### ") and nykyinen is not None:
            otsikko = re.sub(r"^\d+\.\s*", "", r[4:].strip())
            osiot[nykyinen].append((n, otsikko))
    for nimi in katalogi:
        if nimi not in osiot:
            v.lisaa("E-OPAS-KORTTI", tiedosto, 0, "katalogin proxylta puuttuu kortti")
            continue
        otsikot = [o for _, o in osiot[nimi]]
        if otsikot != list(KORTIN_KENTAT):
            rivi = osiot[nimi][0][0] if osiot[nimi] else 0
            v.lisaa("E-OPAS-KORTTI", tiedosto, rivi, "kortin kentät puuttuvat tai väärässä järjestyksessä")
    return set(osiot)


# ---------------------------------------------------------------- hakuloki

def lue_loki(polku: str, nimi: str, v: Virheet) -> list[tuple[int, dict]]:
    with open(polku, "rb") as f:
        raaka = f.read()
    if not raaka:
        return []
    try:
        teksti = raaka.decode("utf-8")
    except UnicodeDecodeError:
        v.lisaa("E-JSON", nimi, 0, "ei UTF-8")
        return []
    if not teksti.endswith("\n"):
        v.lisaa("E-JSON", nimi, teksti.count("\n") + 1, "lopun rivinvaihto puuttuu")
        teksti += "\n"
    rivit = []
    for n, r in enumerate(teksti[:-1].split("\n"), 1):
        if not r.strip():
            v.lisaa("E-JSON", nimi, n, "tyhjä rivi")
            continue
        try:
            obj = lue_json(r)
        except KaksoisAvain:
            v.lisaa("E-KAKSOISAVAIN", nimi, n, "kaksoisavain")
            continue
        except EiAarellinen:
            v.lisaa("E-JSON", nimi, n, "NaN tai ääretön luku")
            continue
        except ValueError:
            v.lisaa("E-JSON", nimi, n, "rikkinäinen JSON")
            continue
        if not isinstance(obj, dict):
            v.lisaa("E-JSON", nimi, n, "rivi ei ole JSON-objekti")
            continue
        rivit.append((n, obj))
    return rivit


def tarkista_objekti(obj, sallitut, nimi, n, v, polku) -> bool:
    if not isinstance(obj, dict):
        v.lisaa("E-TYYPPI", nimi, n, f"{polku}: ei objekti")
        return False
    ok = True
    for k in obj:
        if k not in sallitut:
            koodi = "E-OFFRECORD" if isinstance(k, str) and OFFRECORD.search(k) else "E-LISAKENTTA"
            v.lisaa(koodi, nimi, n, f"{polku}: tuntematon kenttä {kentta(k)}")
            ok = False
    for k in sallitut:
        if k not in obj:
            v.lisaa("E-PAKOLLINEN", nimi, n, f"{polku}: puuttuu {k}")
            ok = False
    return ok


def tarkista_tarkastus(it, laji, ymp, loppu, tila, vaihe, nimi, n, v):
    if not tarkista_objekti(it, TARKASTUS_KENTAT, nimi, n, v, "ihmistarkastus"):
        return
    tyhjat = [k for k in TARKASTUS_KENTAT if it[k] is None]
    if laji == "umm-tapahtuma":
        tyhjat = [k for k in tyhjat if k != "runko_ja_ansat"]
        if len(tyhjat) == 3:
            v.lisaa("E-IHMISTARKASTUS-ODOTTAA", nimi, n, "UMM-rivillä ei ole odottavaa tilaa")
            return
    elif len(tyhjat) == len(TARKASTUS_KENTAT):
        if not (vaihe == "actions-ehdokas" and ymp == "actions"):
            v.lisaa("E-IHMISTARKASTUS-ODOTTAA", nimi, n, "ihmistarkastus odottaa")
        return
    if tyhjat:
        v.lisaa("E-IHMISTARKASTUS", nimi, n, "ihmistarkastus osittain täytetty")
        return
    if not isinstance(it["tarkistaja"], str) or not it["tarkistaja"].strip():
        v.lisaa("E-IHMISTARKASTUS", nimi, n, "ihmistarkastus.tarkistaja")
    t = aika(it["aika_utc"])
    if t is None:
        v.lisaa("E-AIKA", nimi, n, "ihmistarkastus.aika_utc")
    elif loppu is not None and t < loppu:
        v.lisaa("E-IHMISTARKASTUS-AIKA", nimi, n, "ihmistarkastus ennen haun loppua")
    if it["julkaisu_ja_salaisuus"] is not True:
        v.lisaa("E-IHMISTARKASTUS", nimi, n, "julkaisu_ja_salaisuus ei true")
    rja = it["runko_ja_ansat"]
    if laji == "umm-tapahtuma":
        if rja is not None:
            v.lisaa("E-RAJOITUS", nimi, n, "UMM: runko_ja_ansat ei null")
    else:
        if not isinstance(rja, bool):
            v.lisaa("E-TYYPPI", nimi, n, "runko_ja_ansat ei totuusarvo")
        elif tila == "ok" and rja is not True:
            v.lisaa("E-IHMISTARKASTUS", nimi, n, "onnistunut haku: runko_ja_ansat ei true")


def era5_paivat(par) -> float | None:
    a, b = par.get("start"), par.get("end")
    if isinstance(a, str) and isinstance(b, str) and PVM.match(a) and PVM.match(b):
        try:
            da = datetime.strptime(a, "%Y-%m-%d")
            db = datetime.strptime(b, "%Y-%m-%d")
        except ValueError:
            return None
        return (db - da).days + 1  # proxyn `end` on sisältyvä päivä
    ta, tb = aika(a), aika(b)
    if ta is None or tb is None:
        return None
    return (tb - ta).total_seconds() / 86400.0


def kaappausikkunassa(alku: datetime, loppu: datetime) -> bool:
    kk = datetime(alku.year, alku.month, 1, tzinfo=timezone.utc)
    while kk < loppu:
        if alku < kk + timedelta(days=1) and loppu > kk:
            return True
        kk = datetime(kk.year + (kk.month == 12), kk.month % 12 + 1, 1, tzinfo=timezone.utc)
    return False


def yritys_onnistui(y) -> bool:
    return on_int(y.get("http_tila")) and 200 <= y["http_tila"] < 300 and y.get("runko") == "ok"


def tarkista_julkinen(r, n, nimi, juuri, katalogi, osiot, vaihe, v) -> dict | None:
    """Rivikohtaiset tarkistukset. Palauttaa ristiintarkistusten tiedot tai None."""
    for k in ("tarkoitus",):
        if not isinstance(r[k], str) or not r[k].strip():
            v.lisaa("E-TYYPPI", nimi, n, "tarkoitus")
    ymp = r["ymparisto"]
    alku, loppu = aika(r["alku_utc"]), aika(r["loppu_utc"])

    proxy = None
    kohde = r["kohde"]
    if tarkista_objekti(kohde, ("lahde", "proxy"), nimi, n, v, "kohde"):
        if not isinstance(kohde["lahde"], str) or not kohde["lahde"].strip():
            v.lisaa("E-TYYPPI", nimi, n, "kohde.lahde")
        proxy = kohde["proxy"]
        if proxy is not None and not isinstance(proxy, str):
            v.lisaa("E-TYYPPI", nimi, n, "kohde.proxy")
            proxy = None
        elif proxy is None:
            if ymp == "tyotila":
                v.lisaa("E-YMPARISTO", nimi, n, "työtilasta suora haku ilman proxya")
        elif proxy not in katalogi:
            v.lisaa("E-PROXY", nimi, n, "proxy ei ole katalogissa")
            proxy = None
        else:
            p = katalogi[proxy]
            if ymp not in p["ymparisto"]:
                v.lisaa("E-YMPARISTO", nimi, n, "proxy ei ole käytössä tässä ympäristössä")
            if p["dokumentaatio"] == "puutteellinen":
                v.lisaa("E-PROXY-PUUTTEELLINEN", nimi, n, "puutteellisesti dokumentoitu proxy")

    par = {}
    pyynto = r["pyynto"]
    if tarkista_objekti(pyynto, ("menetelma", "reitti", "parametrit", "post_runko"), nimi, n, v, "pyynto"):
        if pyynto["menetelma"] not in ("GET", "POST", None):
            v.lisaa("E-ENUM", nimi, n, "pyynto.menetelma")
        if pyynto["reitti"] is not None and not isinstance(pyynto["reitti"], str):
            v.lisaa("E-TYYPPI", nimi, n, "pyynto.reitti")
        if not isinstance(pyynto["parametrit"], dict):
            v.lisaa("E-TYYPPI", nimi, n, "pyynto.parametrit")
        else:
            par = pyynto["parametrit"]
        if etsi_avaimet(pyynto, lambda k: isinstance(k, str) and bool(SALAISUUS.search(k))) or \
                (isinstance(pyynto["reitti"], str) and SALAISUUS.search(pyynto["reitti"])):
            v.lisaa("E-SALAISUUS", nimi, n, "pyynnössä salaisuuden niminen kenttä")

    yritykset = r["yritykset"]
    yok = isinstance(yritykset, list) and len(yritykset) >= 1
    if not yok:
        v.lisaa("E-YRITYS", nimi, n, "yritykset: vähintään yksi")
        yritykset = []
    edellinen_loppu = None
    for i, y in enumerate(yritykset, 1):
        if not tarkista_objekti(y, YRITYS_KENTAT, nimi, n, v, f"yritykset[{i}]"):
            yok = False
            continue
        if y["jarjestys"] != i or not on_int(y["jarjestys"]):
            v.lisaa("E-YRITYS", nimi, n, f"yritykset[{i}]: järjestys")
        ya, yl = aika(y["alku_utc"]), aika(y["loppu_utc"])
        if ya is None or yl is None or yl < ya:
            v.lisaa("E-AIKA", nimi, n, f"yritykset[{i}]: aikaleimat")
            yok = False
            continue
        if alku is not None and loppu is not None and (ya < alku or yl > loppu):
            v.lisaa("E-YRITYS", nimi, n, f"yritykset[{i}]: rivin välin ulkopuolella")
        if edellinen_loppu is not None and ya < edellinen_loppu:
            v.lisaa("E-YRITYS", nimi, n, f"yritykset[{i}]: päällekkäinen")
        edellinen_loppu = yl
        h = y["http_tila"]
        if h is not None and (not on_int(h) or not 100 <= h <= 599):
            v.lisaa("E-TYYPPI", nimi, n, f"yritykset[{i}].http_tila")
        if y["runko"] not in ("ok", "lahde_virhe", "tyhja", "epailyttava"):
            v.lisaa("E-ENUM", nimi, n, f"yritykset[{i}].runko")
        if y["virhe_luokka"] not in (None, "fingrid-429", "muu"):
            v.lisaa("E-ENUM", nimi, n, f"yritykset[{i}].virhe_luokka")
        if y["virhe_luokka"] == "fingrid-429" and y["runko"] == "ok":
            v.lisaa("E-RUNKO-200", nimi, n, f"yritykset[{i}]: 429-viesti merkitty onnistuneeksi")

    tila = r["tila"]
    if tila not in ("ok", "virhe", "tyhja"):
        v.lisaa("E-ENUM", nimi, n, "tila")
    elif tila == "ok" and yritykset and all(isinstance(y, dict) for y in yritykset):
        viim = yritykset[-1]
        if not yritys_onnistui(viim):
            h = viim.get("http_tila")
            koodi = "E-RUNKO-200" if on_int(h) and 200 <= h < 300 else "E-TILA"
            v.lisaa(koodi, nimi, n, "tila ok ilman onnistunutta viimeistä yritystä")

    if not isinstance(r["raskas"], bool):
        v.lisaa("E-TYYPPI", nimi, n, "raskas")
    if not isinstance(r["kuivaharjoitus"], bool):
        v.lisaa("E-TYYPPI", nimi, n, "kuivaharjoitus")

    vh = r["valmis_haku"]
    if tarkista_objekti(vh, ("tarkistettu", "viitteet", "perustelu"), nimi, n, v, "valmis_haku"):
        if vh["tarkistettu"] is not True or not isinstance(vh["perustelu"], str) \
                or not vh["perustelu"].strip() or not isinstance(vh["viitteet"], list) \
                or not all(isinstance(x, str) and x.strip() for x in vh["viitteet"]):
            v.lisaa("E-VALMIS-HAKU", nimi, n, "valmis_haku")

    uh = r["uudelleenhaku"]
    if uh is not None and tarkista_objekti(uh, ("edellinen_haku_id", "syy"), nimi, n, v, "uudelleenhaku"):
        if not isinstance(uh["edellinen_haku_id"], str) or not isinstance(uh["syy"], str) \
                or not uh["syy"].strip():
            v.lisaa("E-UUDELLEENHAKU", nimi, n, "uudelleenhaku")

    tulos = r["tulos"]
    if tarkista_objekti(tulos, ("tyyppi", "paikannin", "sha256", "manifesti_sha256"), nimi, n, v, "tulos"):
        t = tulos["tyyppi"]
        ms = tulos["manifesti_sha256"]
        if ms is not None and not (isinstance(ms, str) and HEX64.match(ms)):
            v.lisaa("E-TULOS", nimi, n, "manifesti_sha256 muoto")
        if t == "repo-polku":
            if not isinstance(tulos["sha256"], str) or not HEX64.match(tulos["sha256"]):
                v.lisaa("E-TULOS", nimi, n, "repo-polku vaatii sha256:n")
            polku = turvallinen_polku(juuri, tulos["paikannin"])
            if polku is None or not os.path.isfile(polku):
                v.lisaa("E-TULOS-POLKU", nimi, n, "tulospolku puuttuu tai on repon ulkopuolella")
            elif isinstance(tulos["sha256"], str) and sha256_tiedosto(polku) != tulos["sha256"]:
                v.lisaa("E-TULOS-SHA256", nimi, n, "tulostiedoston tiiviste ei täsmää")
        elif t == "ei-julkaistu":
            if tulos["paikannin"] is not None or tulos["sha256"] is not None:
                v.lisaa("E-TULOS", nimi, n, "ei-julkaistu: paikannin ja sha256 null")
        elif t == "actions-ajo":
            if ymp != "actions" or not isinstance(tulos["paikannin"], str) or not tulos["paikannin"]:
                v.lisaa("E-TULOS", nimi, n, "actions-ajo vaatii Actions-ympäristön ja paikantimen")
            if tulos["sha256"] is not None and not (isinstance(tulos["sha256"], str)
                                                     and HEX64.match(tulos["sha256"])):
                v.lisaa("E-TULOS", nimi, n, "sha256 muoto")
        else:
            v.lisaa("E-ENUM", nimi, n, "tulos.tyyppi")

    ov = r["opas_viite"]
    m = OPAS_VIITE.match(ov) if isinstance(ov, str) else None
    if m is None or m.group(1) not in osiot:
        v.lisaa("E-OPAS-VIITE", nimi, n, "opas_viite")

    at = r["ajotodiste"]
    if tarkista_objekti(at, ("actions_run_id", "actions_run_attempt", "pr", "ehdokas_sha256"),
                        nimi, n, v, "ajotodiste"):
        rid, att, pr, eh = at["actions_run_id"], at["actions_run_attempt"], at["pr"], at["ehdokas_sha256"]
        if ymp == "actions":
            if not (isinstance(eh, str) and HEX64.match(eh)) or eh != ehdokas_tiiviste(r):
                v.lisaa("E-EHDOKAS-TIIVISTE", nimi, n, "ehdokasrivin tiiviste puuttuu tai ei täsmää")
            if vaihe == "lopullinen" and not (isinstance(pr, str) and pr.strip()):
                v.lisaa("E-TODISTE", nimi, n, "lopullinen Actions-rivi vaatii PR-viitteen")
        elif eh is not None:
            v.lisaa("E-TODISTE", nimi, n, "työtila: ehdokas_sha256 null")
        if ymp == "actions":
            if not (isinstance(rid, str) and rid.isdigit()) or not (on_int(att) and att >= 1):
                v.lisaa("E-TODISTE", nimi, n, "Actions: run id ja attempt pakollisia")
            elif r["haku_id"] != f"actions:{rid}:{att}":
                v.lisaa("E-HAKU-ID", nimi, n, "Actions-haun haku_id muoto actions:<run_id>:<attempt>")
        elif rid is not None or att is not None:
            v.lisaa("E-TODISTE", nimi, n, "työtila: run id ja attempt null")
        if pr is not None and (not isinstance(pr, str) or not pr.strip()):
            v.lisaa("E-TYYPPI", nimi, n, "ajotodiste.pr")
        if r["kuivaharjoitus"] is True and not (isinstance(pr, str) and pr.strip()):
            v.lisaa("E-TODISTE", nimi, n, "kuivaharjoitus vaatii PR-viitteen")

    # Proxykohtaiset rivisäännöt (§5).
    if proxy == FINGRID and isinstance(par, dict):
        if any(k in par for k in FINGRID_KIELLETYT) or not isinstance(par.get("start"), str) \
                or aika(par.get("start")) is None or aika(par.get("end")) is None \
                or not on_int(par.get("size")) or not 1 <= par["size"] <= 380:
            v.lisaa("E-FINGRID-PARAMETRI", nimi, n, "Fingrid-parametrit (start, end, size 1–380)")
        if len(yritykset) > 3:
            v.lisaa("E-FINGRID-YRITYKSET", nimi, n, "yli kolme yritystä")
        for i in range(1, len(yritykset)):
            e, s = yritykset[i - 1], yritykset[i]
            if not (isinstance(e, dict) and isinstance(s, dict)):
                continue
            el, sa = aika(e.get("loppu_utc")), aika(s.get("alku_utc"))
            if el and sa and not yritys_onnistui(e) and (sa - el).total_seconds() < 6:
                v.lisaa("E-FINGRID-BACKOFF", nimi, n, f"yritykset[{i + 1}]: alle 6 s virheen jälkeen")
        if str(par.get("ds")) == "105" and tila == "ok":
            v.lisaa("E-FINGRID-DS105", nimi, n, "DS 105 ei kelpaa hintalähteeksi")
    if proxy == NVE and isinstance(pyynto, dict) and isinstance(pyynto.get("reitti"), str) \
            and pyynto["reitti"].startswith("/era5"):
        paivat = era5_paivat(par)
        if paivat is None or paivat < 1 or paivat > 400:
            v.lisaa("E-ERA5-IKKUNA", nimi, n, "ERA5-ikkuna puuttuu tai yli 400 vrk")
    if proxy == VTV:
        if r["raskas"] is True:
            v.lisaa("E-VTV-RASKAS", nimi, n, "VTV-haku ei saa olla raskas")
        for i, y in enumerate(yritykset[:-1], 1):
            if isinstance(y, dict) and y.get("http_tila") in (403, 429):
                v.lisaa("E-VTV-LOPETA", nimi, n, f"yritys {i + 1} 403/429-vastauksen jälkeen")
                break

    if r["raskas"] is True and alku and loppu and kaappausikkunassa(alku, loppu):
        v.lisaa("E-KAAPPAUSIKKUNA", nimi, n, "raskas haku kuun ensimmäisenä UTC-vuorokautena")

    return {
        "n": n, "proxy": proxy, "alku": alku, "loppu": loppu, "tila": tila,
        "avain": kanoninen({"kohde": kohde, "pyynto": pyynto}),
        "tulos": tulos if isinstance(tulos, dict) else {},
        "era5": proxy == NVE and isinstance(pyynto, dict) and isinstance(pyynto.get("reitti"), str)
                and pyynto["reitti"].startswith("/era5"),
        "uudelleenhaku": uh if isinstance(uh, dict) else None,
    }



def tarkista_johdannainen(r, n, nimi, juuri, v) -> dict | None:
    """Johdannaisvaiheen provenienssi ja tiedostotiivisteet."""
    if r.get("ymparisto") != "actions":
        v.lisaa("E-JOHDANNAINEN", nimi, n, "johdannainen vain Actions-ympäristöstä")
    lahde_id = r.get("lahde_haku_id")
    la = r.get("lahde_ajo")
    if not isinstance(lahde_id, str) or not re.fullmatch(r"actions:\d+:\d+", lahde_id):
        v.lisaa("E-JOHDANNAINEN", nimi, n, "lahde_haku_id")
    if not tarkista_objekti(la, ("actions_run_id", "actions_run_attempt", "artifact_id",
                                 "artifact_sha256", "ehdokas_sha256", "lahde_tila", "lahde_tulos_tyyppi",
                                 "arkisto_polku", "arkisto_gzip_sha256", "alkuperainen_rivi_sha256"),
                            nimi, n, v, "lahde_ajo"):
        la = {}
    if la:
        rid, att = la.get("actions_run_id"), la.get("actions_run_attempt")
        if not (isinstance(rid, str) and rid.isdigit() and on_int(att) and att >= 1
                and lahde_id == f"actions:{rid}:{att}"):
            v.lisaa("E-JOHDANNAINEN", nimi, n, "lähdeajon tunnisteet eivät täsmää")
        if not (isinstance(la.get("artifact_id"), str) and la["artifact_id"].isdigit()
                and isinstance(la.get("artifact_sha256"), str) and HEX64.fullmatch(la["artifact_sha256"])
                and isinstance(la.get("ehdokas_sha256"), str) and HEX64.fullmatch(la["ehdokas_sha256"])
                and la.get("lahde_tila") == "tyhja" and la.get("lahde_tulos_tyyppi") == "ei-julkaistu"):
            v.lisaa("E-JOHDANNAINEN", nimi, n, "lähdeartefaktin tunniste, tila tai tiiviste")
        arkisto_kentat = ("arkisto_polku", "arkisto_gzip_sha256", "alkuperainen_rivi_sha256")
        arkisto_arvot = [la.get(k) for k in arkisto_kentat]
        if any(x is not None for x in arkisto_arvot):
            if not (isinstance(arkisto_arvot[0], str) and arkisto_arvot[0].strip()
                    and all(isinstance(x, str) and HEX64.fullmatch(x) for x in arkisto_arvot[1:])):
                v.lisaa("E-JOHDANNAINEN-ARKISTO", nimi, n, "arkistoviitteiden kentät")
            else:
                arkisto = turvallinen_polku(juuri, arkisto_arvot[0])
                if arkisto is None or not os.path.isfile(arkisto):
                    v.lisaa("E-JOHDANNAINEN-POLKU", nimi, n, "alkuperäisen hakurivin arkisto puuttuu")
                elif sha256_tiedosto(arkisto) != arkisto_arvot[1]:
                    v.lisaa("E-JOHDANNAINEN-SHA256", nimi, n, "arkiston gzip-tiiviste ei täsmää")
                else:
                    try:
                        with gzip.open(arkisto, "rb") as f:
                            alkuperainen = f.read()
                        alkuperainen_rivi = lue_json(alkuperainen.decode("utf-8").rstrip("\\n"))
                        if hashlib.sha256(alkuperainen).hexdigest() != arkisto_arvot[2] \\
                                or not alkuperainen.endswith(b"\\n") \\
                                or alkuperainen_rivi.get("haku_id") != lahde_id \\
                                or alkuperainen_rivi.get("tila") != "tyhja" \\
                                or alkuperainen_rivi.get("tulos", {}).get("tyyppi") != "ei-julkaistu" \\
                                or alkuperainen_rivi.get("ajotodiste", {}).get("ehdokas_sha256") != la.get("ehdokas_sha256"):
                            v.lisaa("E-JOHDANNAINEN-ARKISTO", nimi, n, "alkuperäisen hakurivin sisältö tai tiiviste ei täsmää")
                    except (OSError, EOFError, UnicodeDecodeError, ValueError, AttributeError):
                        v.lisaa("E-JOHDANNAINEN-ARKISTO", nimi, n, "alkuperäistä hakuriviä ei voi purkaa tai lukea")
    mu = r.get("muunnos")
    if not tarkista_objekti(mu, ("menetelma", "raportti_polku", "raportti_sha256", "raaka_polku", "raaka_sha256",
                                 "havaintoja", "interpoloituja"), nimi, n, v, "muunnos"):
        mu = {}
    if mu:
        if not isinstance(mu["menetelma"], str) or not mu["menetelma"].strip() \
                or not on_int(mu["havaintoja"]) or mu["havaintoja"] < 0 \
                or not on_int(mu["interpoloituja"]) or mu["interpoloituja"] < 0:
            v.lisaa("E-JOHDANNAINEN", nimi, n, "muunnoksen menetelmä tai rivimäärät")
        for kentta, tiiviste in (("raportti_polku", "raportti_sha256"), ("raaka_polku", "raaka_sha256")):
            polku = turvallinen_polku(juuri, mu[kentta])
            if polku is None or not os.path.isfile(polku):
                v.lisaa("E-JOHDANNAINEN-POLKU", nimi, n, f"{kentta} puuttuu")
            elif not isinstance(mu[tiiviste], str) or not HEX64.fullmatch(mu[tiiviste]) \
                    or sha256_tiedosto(polku) != mu[tiiviste]:
                v.lisaa("E-JOHDANNAINEN-SHA256", nimi, n, f"{tiiviste} ei täsmää")
            elif kentta == "raportti_polku":
                try:
                    with open(polku, encoding="utf-8") as f:
                        raportti = lue_json(f.read())
                    taydennetty = raportti.get("taydennetty_aineisto", {})
                    with open(turvallinen_polku(juuri, mu["raaka_polku"]), encoding="utf-8", newline="") as raw_f:
                        raaka_rivit = sum(1 for _ in csv.DictReader(raw_f))
                    if raportti.get("interpoloituja") != mu["interpoloituja"] \
                            or len(raportti.get("interpolaatiot", [])) != mu["interpoloituja"] \
                            or raportti.get("raaka_aineisto", {}).get("rivit") != mu["havaintoja"] \
                            or raaka_rivit != mu["havaintoja"] \
                            or raportti.get("raaka_aineisto", {}).get("csv_sha256") != mu["raaka_sha256"] \
                            or taydennetty.get("rivit") != mu["havaintoja"] + mu["interpoloituja"] \
                            or taydennetty.get("csv_sha256") != r.get("tulos", {}).get("data_sha256"):
                        v.lisaa("E-JOHDANNAINEN-RAPORTTI", nimi, n, "raportin rivimäärät tai aineistotiivisteet")
                except (OSError, ValueError, AttributeError):
                    v.lisaa("E-JOHDANNAINEN-RAPORTTI", nimi, n, "raporttia ei voi tarkistaa")
    tu = r.get("tuonti")
    if not tarkista_objekti(tu, ("actions_run_id", "actions_run_attempt"), nimi, n, v, "tuonti"):
        tu = {}
    if tu and (not isinstance(tu["actions_run_id"], str) or not tu["actions_run_id"].isdigit()
               or not on_int(tu["actions_run_attempt"]) or tu["actions_run_attempt"] < 1):
        v.lisaa("E-JOHDANNAINEN", nimi, n, "tuontiajon tunnisteet")
    tul = r.get("tulos")
    if not tarkista_objekti(tul, ("data_polku", "data_sha256", "manifesti_polku", "manifesti_sha256"),
                            nimi, n, v, "tulos"):
        tul = {}
    if tul:
        for kentta, tiiviste in (("data_polku", "data_sha256"), ("manifesti_polku", "manifesti_sha256")):
            polku = turvallinen_polku(juuri, tul[kentta])
            if polku is None or not os.path.isfile(polku):
                v.lisaa("E-JOHDANNAINEN-POLKU", nimi, n, f"{kentta} puuttuu")
            elif not isinstance(tul[tiiviste], str) or not HEX64.fullmatch(tul[tiiviste]) \
                    or sha256_tiedosto(polku) != tul[tiiviste]:
                v.lisaa("E-JOHDANNAINEN-SHA256", nimi, n, f"{tiiviste} ei täsmää")
    return {"johdannainen": True, "tulos": tul if isinstance(tul, dict) else {},
            "lahde_haku_id": lahde_id}


def tarkista_loki(juuri, lokipolku, lokinimi, katalogi, osiot, vaihe, v) -> dict[str, dict]:
    rivit = lue_loki(lokipolku, lokinimi, v)
    idt: dict[str, int] = {}
    julkiset = []
    for n, r in rivit:
        if etsi_avaimet(r, lambda k: isinstance(k, str) and bool(OFFRECORD.search(k))):
            v.lisaa("E-OFFRECORD", lokinimi, n, "off-record-merkintä")
        laji = r.get("laji")
        if laji not in ("julkinen-haku", "umm-tapahtuma", "johdannainen"):
            koodi = "E-OFFRECORD" if isinstance(laji, str) and OFFRECORD.search(laji) else "E-ENUM"
            v.lisaa(koodi, lokinimi, n, "laji")
            continue
        if laji == "umm-tapahtuma":
            ylim = [k for k in r if k not in UMM_KENTAT]
            if ylim:
                v.lisaa("E-RAJOITUS", lokinimi, n, "UMM-rivillä kiellettyjä kenttiä")
                continue
            if r.get("ymparisto") != "actions":
                v.lisaa("E-RAJOITUS-YMPARISTO", lokinimi, n, "UMM-tapahtuma vain Actionsista")
        sallitut = YHTEISET + (JULKINEN_LISA if laji == "julkinen-haku" else JOHDANNAIS_KENTAT if laji == "johdannainen" else ())
        if not tarkista_objekti(r, sallitut, lokinimi, n, v, "rivi"):
            continue
        if r["skeema"] != LOKI_SKEEMA:
            v.lisaa("E-ENUM", lokinimi, n, "skeema")
        hid = r["haku_id"]
        if not isinstance(hid, str) or not hid.strip():
            v.lisaa("E-HAKU-ID", lokinimi, n, "haku_id")
        elif hid in idt:
            v.lisaa("E-HAKU-ID", lokinimi, n, "haku_id ei ole yksikäsitteinen")
        else:
            idt[hid] = n
        alku, loppu = aika(r["alku_utc"]), aika(r["loppu_utc"])
        if alku is None or loppu is None:
            v.lisaa("E-AIKA", lokinimi, n, "alku_utc/loppu_utc")
        elif loppu < alku:
            v.lisaa("E-AIKA", lokinimi, n, "loppu ennen alkua")
        if r["ymparisto"] not in ("tyotila", "actions"):
            v.lisaa("E-ENUM", lokinimi, n, "ymparisto")
        if not isinstance(r["tekija"], str) or not r["tekija"].strip():
            v.lisaa("E-TYYPPI", lokinimi, n, "tekija")
        tarkista_tarkastus(r["ihmistarkastus"], laji, r["ymparisto"], loppu, r.get("tila"), vaihe,
                           lokinimi, n, v)
        if laji == "julkinen-haku":
            try:
                tieto = tarkista_julkinen(r, n, lokinimi, juuri, katalogi, osiot, vaihe, v)
            except (TypeError, AttributeError, KeyError, ValueError):
                v.lisaa("E-TYYPPI", lokinimi, n, "odottamaton arvon tyyppi")
                tieto = None
            if tieto:
                tieto["haku_id"] = hid
                julkiset.append(tieto)
        elif laji == "johdannainen":
            try:
                tieto = tarkista_johdannainen(r, n, lokinimi, juuri, v)
            except (TypeError, AttributeError, KeyError, ValueError):
                v.lisaa("E-JOHDANNAINEN", lokinimi, n, "johdannaisrivin arvot")
                tieto = None
            if tieto:
                idt[hid] = tieto

    # Ristiintarkistukset (§5), deterministisessä järjestyksessä.
    aikajarj = sorted((t for t in julkiset if t["alku"] and t["loppu"]),
                      key=lambda t: (t["alku"], t["n"]))
    nahdyt: dict[str, list[dict]] = {}
    for t in aikajarj:
        aiemmat = nahdyt.setdefault(t["avain"], [])
        uh = t["uudelleenhaku"]
        if aiemmat:
            if not uh or uh.get("edellinen_haku_id") not in [a["haku_id"] for a in aiemmat]:
                v.lisaa("E-UUDELLEENHAKU", lokinimi, t["n"], "sama pyyntö ilman uudelleenhaun viitettä")
            if t["proxy"] == VTV and t["tila"] == "ok":
                for a in aiemmat:
                    if a["tila"] == "ok" and t["alku"] - a["loppu"] < timedelta(days=30):
                        v.lisaa("E-VTV-30VRK", lokinimi, t["n"], "sama VTV-haku alle 30 vrk:n sisällä")
                        break
        elif uh and uh.get("edellinen_haku_id") not in idt:
            v.lisaa("E-UUDELLEENHAKU", lokinimi, t["n"], "viitattua edellistä hakua ei ole lokissa")
        aiemmat.append(t)
    proxyittain: dict[str, list[dict]] = {}
    for t in aikajarj:
        if t["proxy"]:
            proxyittain.setdefault(t["proxy"], []).append(t)
    for proxy, lista in sorted(proxyittain.items()):
        for e, s in zip(lista, lista[1:]):
            if s["alku"] < e["loppu"]:
                v.lisaa("E-PARALLELLI", lokinimi, s["n"], "saman proxyn haut päällekkäin")
            if proxy == FINGRID and (s["alku"] - e["loppu"]).total_seconds() < 1.8:
                v.lisaa("E-FINGRID-VALI", lokinimi, s["n"], "alle 1,8 s edellisestä Fingrid-hausta")
    tiedot = {hid: (dict(info) if isinstance(info, dict) else {}) for hid, info in idt.items()}
    for t in julkiset:
        if isinstance(t.get("haku_id"), str):
            tiedot[t["haku_id"]] = t
    return tiedot


# ---------------------------------------------------------------- syötemanifestit

def tarkista_csv(polku, nimi, m, v):
    with open(polku, "rb") as f:
        raaka = f.read()
    try:
        teksti = raaka.decode("utf-8")
    except UnicodeDecodeError:
        v.lisaa("E-SYOTE-CSV", nimi, 0, "ei UTF-8")
        return
    rivit = list(csv.reader(io.StringIO(teksti, newline="")))
    if not rivit or rivit[0] != ["aika_utc", "lampotila_c"]:
        v.lisaa("E-SYOTE-CSV", nimi, 1, "otsikkorivi")
        return
    data = rivit[1:]
    ajat = []
    for i, r in enumerate(data, 2):
        if len(r) != 2:
            v.lisaa("E-SYOTE-CSV", nimi, i, "sarakemäärä")
            continue
        t = aika(r[0])
        if t is None or not r[0].endswith("Z"):
            v.lisaa("E-SYOTE-AIKA", nimi, i, "aikaleima")
            continue
        if not LUKU.match(r[1]) or not math.isfinite(float(r[1])):
            v.lisaa("E-SYOTE-ARVO", nimi, i, "lämpötila puuttuu tai ei ole äärellinen luku")
        ajat.append((i, t))
    vali = m["vali_sekuntia"]
    for (_, e), (i, s) in zip(ajat, ajat[1:]):
        ero = (s - e).total_seconds()
        if ero <= 0:
            v.lisaa("E-SYOTE-AIKA", nimi, i, "aikaleima ei kasva")
        elif ero > vali and ero % vali == 0:
            v.lisaa("E-SYOTE-AUKKO", nimi, i, "aukko sarjassa")
        elif ero != vali:
            v.lisaa("E-SYOTE-AIKA", nimi, i, "väli ei vastaa manifestia")
    if m["rivit"] != len(data):
        v.lisaa("E-SYOTE-RIVIT", nimi, 0, "rivimäärä ei vastaa manifestia")
    a, l = aika(m["alku_utc"]), aika(m["loppu_utc"])
    if ajat and a and l:
        if ajat[0][1] != a or ajat[-1][1] + timedelta(seconds=vali) != l:
            v.lisaa("E-SYOTE-VALI", nimi, 0, "CSV ei kata manifestin väliä")
    elif not ajat and a and l and a != l:
        v.lisaa("E-SYOTE-VALI", nimi, 0, "tyhjä CSV, väli ei tyhjä")


def tarkista_manifesti(juuri, syotedir, tiedosto, idt, v):
    nimi = os.path.relpath(os.path.join(syotedir, tiedosto), juuri).replace(os.sep, "/")
    with open(os.path.join(syotedir, tiedosto), encoding="utf-8") as f:
        teksti = f.read()
    try:
        m = lue_json(teksti)
    except KaksoisAvain:
        v.lisaa("E-KAKSOISAVAIN", nimi, 0, "kaksoisavain")
        return
    except (ValueError, EiAarellinen):
        v.lisaa("E-JSON", nimi, 0, "rikkinäinen JSON")
        return
    if etsi_avaimet(m, lambda k: isinstance(k, str) and bool(OFFRECORD.search(k))):
        v.lisaa("E-OFFRECORD", nimi, 0, "off-record-merkintä")
    if not isinstance(m, dict):
        v.lisaa("E-SYOTE-SKEEMA", nimi, 0, "ei objekti")
        return
    ok = True
    for k in m:
        if k not in MANIFESTI_KENTAT:
            v.lisaa("E-LISAKENTTA", nimi, 0, f"tuntematon kenttä {kentta(k)}")
            ok = False
    for k in MANIFESTI_KENTAT:
        if k not in m:
            v.lisaa("E-PAKOLLINEN", nimi, 0, f"puuttuu {k}")
            ok = False
    if not ok:
        return
    if not isinstance(m["aineisto_id"], str) or not AINEISTO_ID.fullmatch(m["aineisto_id"]) \
            or m["aineisto_id"] != tiedosto[:-5]:
        v.lisaa("E-SYOTE-ID", nimi, 0, "aineisto_id muoto tai tiedostonimi")
        return
    if m["skeema"] != SYOTE_SKEEMA or m["aikaleima"] != "UTC" \
            or not on_int(m["vali_sekuntia"]) or m["vali_sekuntia"] <= 0 \
            or not on_int(m["rivit"]) or m["rivit"] < 0 \
            or m["kattavuus"] not in ("jatkuva-vali", "kalibrointivuosi") \
            or not all(isinstance(m[k], str) and m[k].strip() for k in ("suure", "yksikko", "rekisteri_viite")):
        v.lisaa("E-SYOTE-SKEEMA", nimi, 0, "kenttien arvot")
        return
    a, l = aika(m["alku_utc"]), aika(m["loppu_utc"])
    if a is None or l is None or l < a:
        v.lisaa("E-AIKA", nimi, 0, "alku_utc/loppu_utc")
        return
    rivi = idt.get(m["haku_id"]) if isinstance(m["haku_id"], str) else None
    if rivi is None:
        v.lisaa("E-SYOTE-HAKULINKKI", nimi, 0, "haku_id ei löydy hakulokista")
        rivi = {}
    if rivi.get("era5") and (l - a) > timedelta(days=400):
        v.lisaa("E-ERA5-IKKUNA", nimi, 0, "ERA5-manifestin väli yli 400 vrk")

    pr = m["provenienssi"]
    if not isinstance(pr, dict) or set(pr) != set(PROVENIENSSI_KENTAT):
        v.lisaa("E-PROVENIENSSI", nimi, 0, "provenienssin kentät")
    elif pr["luokka"] not in LUOKAT or pr["aineistolaji"] not in AINEISTOLAJIT \
            or not isinstance(pr["korvaa_paikallisen_havainnon"], bool) \
            or not all(isinstance(pr[k], str) and pr[k].strip()
                       for k in ("kuvaus", "lahde_url", "paikannin", "epavarmuus")) \
            or not pr["lahde_url"].startswith("https://"):
        v.lisaa("E-PROVENIENSSI", nimi, 0, "provenienssin arvot")
    elif pr["aineistolaji"] != "havainto" and pr["luokka"] == "O":
        v.lisaa("E-PROVENIENSSI", nimi, 0, "vain havainto voi olla luokkaa O")
    elif pr["aineistolaji"] == "reanalyysi" and pr["korvaa_paikallisen_havainnon"] \
            and pr["luokka"] != "A":
        v.lisaa("E-PROVENIENSSI", nimi, 0, "reanalyysi paikallisen havainnon sijaisena on luokkaa A")

    ju = m["julkaisu"]
    if not isinstance(ju, dict) or set(ju) != set(JULKAISU_KENTAT) or ju["luokka"] not in JULKAISULUOKAT \
            or not all(isinstance(ju[k], str) and ju[k].strip() for k in ("lahdeviite", "lisenssi")) \
            or (m["data"] is not None and ju["luokka"] == "ei-julkaistu"):
        v.lisaa("E-SYOTE-JULKAISU", nimi, 0, "julkaisu")

    if m["kattavuus"] == "kalibrointivuosi":
        vuosi_ok = (a.month, a.day, a.hour, a.minute, a.second, a.microsecond) == (1, 1, 0, 0, 0, 0) \
            and l == a.replace(year=a.year + 1)
        odotettu = int((l - a).total_seconds() // m["vali_sekuntia"]) if vuosi_ok else -1
        if not vuosi_ok or m["vali_sekuntia"] != 3600 or odotettu not in (8760, 8784) \
                or m["rivit"] != odotettu:
            v.lisaa("E-SYOTE-VUOSI", nimi, 0, "ei täysi UTC-kalenterivuosi tai väärä tuntimäärä")

    if m["data"] is None:
        if m["sha256"] is not None:
            v.lisaa("E-SYOTE-SKEEMA", nimi, 0, "data null, sha256 ei null")
        return
    polku = turvallinen_polku(syotedir, m["data"])
    if polku is None or "/" in m["data"] or not os.path.isfile(polku):
        v.lisaa("E-SYOTE-POLKU", nimi, 0, "data-polku puuttuu tai ei ole syötehakemistossa")
        return
    if not isinstance(m["sha256"], str) or not HEX64.match(m["sha256"]) or sha256_tiedosto(polku) != m["sha256"]:
        v.lisaa("E-SYOTE-SHA256", nimi, 0, "tiiviste puuttuu tai ei täsmää")
    if rivi:
        odotettu = os.path.relpath(polku, juuri).replace(os.sep, "/")
        if rivi.get("johdannainen"):
            tulos = rivi.get("tulos", {})
            manifesti_polku = os.path.relpath(os.path.join(syotedir, tiedosto), juuri).replace(os.sep, "/")
            if tulos.get("data_polku") != odotettu or tulos.get("data_sha256") != m["sha256"] \
                    or tulos.get("manifesti_polku") != manifesti_polku:
                v.lisaa("E-SYOTE-HAKULINKKI", nimi, 0, "johdannaislokin tulos ei vastaa manifestia")
            elif tulos.get("manifesti_sha256") != sha256_tiedosto(os.path.join(syotedir, tiedosto)):
                v.lisaa("E-TULOS-SHA256", nimi, 0, "manifestin tiiviste ei vastaa johdannaislokiriviä")
        else:
            tulos = rivi.get("tulos", {})
            if tulos.get("tyyppi") == "actions-ajo":
                v.lisaa("E-TULOS-TYYPPI", nimi, 0, "manifestin repo-data ja actions-ajo-tyyppi")
            elif tulos.get("tyyppi") != "repo-polku" or tulos.get("paikannin") != odotettu \
                    or tulos.get("sha256") != m["sha256"] or not tulos.get("manifesti_sha256"):
                v.lisaa("E-SYOTE-HAKULINKKI", nimi, 0, "lokirivin tulos ei vastaa manifestia")
            elif tulos["manifesti_sha256"] != sha256_tiedosto(os.path.join(syotedir, tiedosto)):
                v.lisaa("E-TULOS-SHA256", nimi, 0, "manifestin tiiviste ei vastaa lokiriviä")
    tarkista_csv(polku, os.path.relpath(polku, juuri).replace(os.sep, "/"), m, v)


def tarkista_syotteet(juuri, syotedir, idt, v):
    for tiedosto in sorted(os.listdir(syotedir)):
        if tiedosto.endswith(".json"):
            try:
                tarkista_manifesti(juuri, syotedir, tiedosto, idt, v)
            except (TypeError, AttributeError, KeyError, ValueError):
                v.lisaa("E-TYYPPI", f"tieto/syotteet/{tiedosto}", 0, "odottamaton arvon tyyppi")


# ---------------------------------------------------------------- pääohjelma

def aja(argv=None, ulos=None) -> int:
    ulos = ulos or sys.stdout
    ap = argparse.ArgumentParser(description="Tietomoduulin validointi (tieto/CONTRACT.md §8)")
    ap.add_argument("--repo-juuri", required=True)
    ap.add_argument("--loki")
    ap.add_argument("--syotteet")
    ap.add_argument("--vaihe", choices=("lopullinen", "actions-ehdokas"), default="lopullinen")
    try:
        a = ap.parse_args(argv)
    except SystemExit:
        return 2
    juuri = os.path.abspath(a.repo_juuri)
    lokipolku = os.path.abspath(a.loki) if a.loki else os.path.join(juuri, "tieto", "loki", "haut.jsonl")
    syotedir = os.path.abspath(a.syotteet) if a.syotteet else os.path.join(juuri, "tieto", "syotteet")
    lokinimi = os.path.relpath(lokipolku, juuri).replace(os.sep, "/")
    v = Virheet()
    try:
        for p in (os.path.join(juuri, "tieto", "proxyt.json"), os.path.join(juuri, "tieto", "PROXYOPAS.md"),
                  lokipolku):
            if not os.path.isfile(p):
                print(f"KÄYTTÖVIRHE tiedostoa ei voi avata: {os.path.relpath(p, juuri)}", file=sys.stderr)
                return 2
        if not os.path.isdir(syotedir):
            print("KÄYTTÖVIRHE syötehakemistoa ei ole", file=sys.stderr)
            return 2
        katalogi = lue_katalogi(juuri, v)
        osiot = lue_opas(juuri, katalogi, v)
        idt = tarkista_loki(juuri, lokipolku, lokinimi, katalogi, osiot, a.vaihe, v)
        tarkista_syotteet(juuri, syotedir, idt, v)
    except OSError:
        print("KÄYTTÖVIRHE tiedoston luku epäonnistui", file=sys.stderr)
        return 2
    if v.lista:
        v.tulosta(ulos)
        return 1
    print("OK", file=ulos)
    return 0


if __name__ == "__main__":
    sys.exit(aja())
