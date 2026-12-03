#!/usr/bin/env python3
"""Kuopion tuntilämpötila aci-nve-proxyn /era5/hourly-reitiltä (tieto/CONTRACT.md §3.2).

Ajetaan GitHub Actionsista (workflow tieto-lampotila). Tuottaa saman kokonaisuuden:
  tieto/syotteet/<aineisto_id>.csv   aika_utc,lampotila_c
  tieto/syotteet/<aineisto_id>.json  syötemanifesti tn025-syote/1
  tieto/loki/haut.jsonl              yksi lisätty julkinen-haku-rivi
Ei tulosta vastausrunkoa eikä data-arvoja. Ei täytä aukkoja. Vain vakiokirjasto.

Jakso annetaan puoliavoimena [alku, loppu) päivinä; proxyn `end` on sisältyvä päivä,
joten pyynnön end = loppu − 1 vrk.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta, timezone

PROXY = "aci-nve-proxy"
OSOITE = "https://aci-nve-proxy.ruotsalainen-marko.workers.dev/era5/hourly"
REITTI = "/era5/hourly"
UA = "curl/8.5.0 (ACI tieto/era5_tuntisarja)"
AINEISTO_ID = re.compile(r"[a-z0-9][a-z0-9_-]{0,63}")  # fullmatch (sopimus §3.3)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validoi_tieto import ehdokas_tiiviste  # noqa: E402


def nyt() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def hae(url: str) -> tuple[int, bytes]:
    """Verkkokutsu; testit korvaavat tämän testikaksoisella."""
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
        return r.status, r.read()


def jasenna(runko: bytes, alku: date, loppu: date) -> list[tuple[str, float]]:
    """Palauttaa [(aika_utc Z, lämpötila)] tai nostaa ValueErrorin ilman runkoa viestissä."""
    d = json.loads(runko)
    if not isinstance(d, dict) or "error" in d:
        raise ValueError("lähteen virhevastaus")
    ajat, arvot = d.get("time"), d.get("temperature_2m")
    if not isinstance(ajat, list) or not isinstance(arvot, list) or len(ajat) != len(arvot):
        raise ValueError("tuntematon vastausrakenne")
    if d.get("n") != len(ajat):
        raise ValueError("n ei vastaa rivimäärää")
    odotettu = (loppu - alku).days * 24
    if len(ajat) != odotettu:
        raise ValueError(f"tuntimäärä {len(ajat)} ≠ odotettu {odotettu}")
    tulos = []
    seuraava = datetime(alku.year, alku.month, alku.day, tzinfo=timezone.utc)
    for t, v in zip(ajat, arvot):
        try:
            tt = datetime.strptime(t, "%Y-%m-%dT%H:%M").replace(tzinfo=timezone.utc)
        except (TypeError, ValueError):
            raise ValueError("tuntematon aikaleimamuoto") from None
        if tt != seuraava:
            raise ValueError("aukko tai järjestysvirhe aikaleimoissa")
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
            raise ValueError("puuttuva tai ei-äärellinen lämpötila")
        tulos.append((tt.strftime("%Y-%m-%dT%H:%M:%SZ"), float(v)))
        seuraava += timedelta(hours=1)
    return tulos


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--alku", required=True, help="YYYY-MM-DD, sisältyy")
    ap.add_argument("--loppu", required=True, help="YYYY-MM-DD, ei sisälly")
    ap.add_argument("--lat", type=float, default=62.89)
    ap.add_argument("--lng", type=float, default=27.68)
    ap.add_argument("--aineisto-id", required=True)
    ap.add_argument("--kattavuus", choices=("jatkuva-vali", "kalibrointivuosi"), required=True)
    ap.add_argument("--pr", default=None)
    ap.add_argument("--repo-juuri", default=".")
    a = ap.parse_args(argv)

    if not AINEISTO_ID.fullmatch(a.aineisto_id):
        print("VIRHE: aineisto_id sallii vain a–z, 0–9, _ ja - (1–64 merkkiä), hakua ei tehty", file=sys.stderr)
        return 2
    juuri = os.path.abspath(a.repo_juuri)
    syotteet = os.path.join(juuri, "tieto", "syotteet")
    for paate in (".csv", ".json"):
        if os.path.exists(os.path.join(syotteet, a.aineisto_id + paate)):
            print("VIRHE: aineisto on jo olemassa, ei ylikirjoiteta; hakua ei tehty", file=sys.stderr)
            return 2
    try:
        alku, loppu = date.fromisoformat(a.alku), date.fromisoformat(a.loppu)
    except ValueError:
        print("VIRHE: alku/loppu muodossa YYYY-MM-DD", file=sys.stderr)
        return 2
    paivat = (loppu - alku).days
    if paivat < 1 or paivat > 400:
        print("VIRHE: jakso 1–400 vrk (S-11), hakua ei tehty", file=sys.stderr)
        return 2
    run_id, attempt = os.environ.get("GITHUB_RUN_ID"), os.environ.get("GITHUB_RUN_ATTEMPT")
    if not run_id or not attempt:
        print("VIRHE: ajetaan vain GitHub Actionsissa (GITHUB_RUN_ID puuttuu)", file=sys.stderr)
        return 2

    parametrit = {"lat": a.lat, "lng": a.lng, "start": alku.isoformat(),
                  "end": (loppu - timedelta(days=1)).isoformat()}
    url = OSOITE + "?" + "&".join(f"{k}={v}" for k, v in parametrit.items())
    haku_alku = nyt()
    y_alku = nyt()
    http, runko_luokka, sarja = None, "epailyttava", None
    try:
        http, runko = hae(url)
        sarja = jasenna(runko, alku, loppu)
        runko_luokka = "ok"
    except urllib.error.HTTPError as e:
        http, runko_luokka = e.code, "lahde_virhe"
    except urllib.error.URLError:
        http, runko_luokka = None, "lahde_virhe"
    except ValueError as e:
        print(f"VIRHE: {e}", file=sys.stderr)
    y_loppu = nyt()
    time.sleep(0.01)
    haku_loppu = nyt()
    ok = sarja is not None and http is not None and 200 <= http < 300

    tulos = {"tyyppi": "ei-julkaistu", "paikannin": None, "sha256": None, "manifesti_sha256": None}
    if ok:
        csv_teksti = "aika_utc,lampotila_c\n" + "".join(f"{t},{v}\n" for t, v in sarja)
        csv_tavut = csv_teksti.encode("utf-8")
        sha = hashlib.sha256(csv_tavut).hexdigest()
        with open(os.path.join(syotteet, f"{a.aineisto_id}.csv"), "wb") as f:
            f.write(csv_tavut)
        manifesti = {
            "skeema": "tn025-syote/1", "aineisto_id": a.aineisto_id,
            "haku_id": f"actions:{run_id}:{attempt}",
            "data": f"{a.aineisto_id}.csv", "sha256": sha,
            "suure": "ulkolampotila", "yksikko": "°C", "aikaleima": "UTC", "vali_sekuntia": 3600,
            "alku_utc": f"{alku.isoformat()}T00:00:00Z", "loppu_utc": f"{loppu.isoformat()}T00:00:00Z",
            "rivit": len(sarja), "kattavuus": a.kattavuus,
            "provenienssi": {
                "luokka": "A", "aineistolaji": "reanalyysi",
                "kuvaus": ("Open-Meteon historiallinen arkisto aci-nve-proxyn kautta, 2 m lämpötila, "
                           f"hilapiste {a.lat} N / {a.lng} E. Kuopion paikallisen lämpötilan sijainen."),
                "lahde_url": "https://open-meteo.com/en/docs/historical-weather-api",
                "paikannin": f"aci-nve-proxy {REITTI}, lat={a.lat}, lng={a.lng}, models=oletus",
                "epavarmuus": ("Ei asemahavainto. Proxy ei anna models-parametria, joten sarja on Open-Meteon "
                               "oletusyhdistelmä (ERA5, ERA5-Land, ECMWF IFS 9 km vuodesta 2017), ei puhdas ERA5. "
                               "Hilapisteen ja Kuopion kaukolämpöalueen ero arvioimatta."),
                "korvaa_paikallisen_havainnon": True,
            },
            "rekisteri_viite": "tn-025-scenario-lab/S0-S1-aineistorekisteri.md#3",
            "julkaisu": {
                "luokka": "julkinen",
                "lahdeviite": ("Weather data by Open-Meteo.com (Zippenfenig 2023, doi:10.5281/zenodo.7970649); "
                               "Generated using Copernicus Climate Change Service data"),
                "lisenssi": "CC BY 4.0 (open-meteo.com/en/licence; Copernicus C3S)",
            },
        }
        manifesti_tavut = (json.dumps(manifesti, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
        with open(os.path.join(syotteet, f"{a.aineisto_id}.json"), "wb") as f:
            f.write(manifesti_tavut)
        tulos = {"tyyppi": "repo-polku", "paikannin": f"tieto/syotteet/{a.aineisto_id}.csv", "sha256": sha,
                 "manifesti_sha256": hashlib.sha256(manifesti_tavut).hexdigest()}

    rivi = {
        "skeema": "tn025-haku/1", "haku_id": f"actions:{run_id}:{attempt}",
        "alku_utc": haku_alku, "loppu_utc": haku_loppu, "ymparisto": "actions",
        "tekija": "tieto-lampotila-workflow", "laji": "julkinen-haku",
        "tarkoitus": "Kuopion tuntilämpötila kysyntämoduulin kalibrointiin (TN-025, tietomoduulin ensimmäinen haku)",
        "kohde": {"lahde": "Open-Meteo historiallinen arkisto", "proxy": PROXY},
        "pyynto": {"menetelma": "GET", "reitti": REITTI, "parametrit": parametrit, "post_runko": None},
        "yritykset": [{"jarjestys": 1, "alku_utc": y_alku, "loppu_utc": y_loppu, "http_tila": http,
                       "runko": runko_luokka, "virhe_luokka": None if runko_luokka == "ok" else "muu"}],
        "tila": "ok" if ok else "virhe",
        "raskas": False,
        "valmis_haku": {"tarkistettu": True, "viitteet": ["ogas3:data/itameri/lampotila-2025-2027.json"],
                        "perustelu": ("ogas3:n sarja alkaa 10/2025 eikä kata kalibrointivuotta; "
                                      "tietomodulin hakulokissa ei aiempaa hakua")},
        "uudelleenhaku": None,
        "tulos": tulos,
        "opas_viite": f"PROXYOPAS.md#{PROXY}@{os.environ.get('GITHUB_SHA', 'tuntematon')[:12]}",
        "kuivaharjoitus": False,
        "ajotodiste": {"actions_run_id": run_id, "actions_run_attempt": int(attempt), "pr": a.pr,
                       "ehdokas_sha256": None},
        # Ehdokas (sopimus §4.2): ihminen täyttää PR:ssä. Tyhjä ei tarkoita hyväksyntää.
        "ihmistarkastus": {"tarkistaja": None, "aika_utc": None,
                           "runko_ja_ansat": None, "julkaisu_ja_salaisuus": None},
    }
    rivi["ajotodiste"]["ehdokas_sha256"] = ehdokas_tiiviste(rivi)
    with open(os.path.join(juuri, "tieto", "loki", "haut.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(rivi, ensure_ascii=False) + "\n")
    print(f"haku {'ok' if ok else 'virhe'}: http={http}, rivit={len(sarja) if sarja else 0}")
    print(f"haku_id {rivi['haku_id']}")
    print(f"ehdokas_sha256 {rivi['ajotodiste']['ehdokas_sha256']}")
    print(f"csv_sha256 {tulos['sha256']}")
    print(f"manifesti_sha256 {tulos['manifesti_sha256']}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
