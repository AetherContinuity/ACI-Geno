"""Säädösrekisterin Finlex-tarkistus.

Hakee jokaisesta saantely-v0.1.json:n Finlex-säädöksestä (tunniste "finlex:VVVV/N")
ajantasaistetun version aci-policy-proxyn kautta ja vertaa muutossäädösten
luetteloa (finlex:amendedBy) tallennettuun tilaan finlex-tila.json.

Uusi muutossäädös ei päivitä rekisterin arvoja: se on merkki tarkistaa säädös
käsin ja kirjata uusi arvojakso. Tarkistus koskee vain rekisterin omia säädöksiä;
sähkömarkkinan säännöt seurataan WEM-seurannassa.

Käyttö:
  python3 finlex_tarkistus.py                  raportti stdoutiin, tilaa ei muuteta
  python3 finlex_tarkistus.py --paivita        kirjoittaa finlex-tila.json:n
Vain vakiokirjasto.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REKISTERI = HERE / "saantely-v0.1.json"
TILA = HERE / "finlex-tila.json"
PROXY = os.environ.get("ACI_POLICY_PROXY", "https://aci-policy-proxy.ruotsalainen-marko.workers.dev/")
SCHEMA = "aci/tn025-finlex-tila/v0.1"


def finlex_saadokset(rekisteri: dict) -> list[str]:
    out = []
    for s in rekisteri["saadokset"]:
        for t in str(s.get("tunniste", "")).split(";"):
            t = t.strip()
            if t.startswith("finlex:"):
                tunnus = t[len("finlex:"):]
                if not re.fullmatch(r"\d{4}/\d+", tunnus):
                    raise ValueError(f"{s['id']}: Finlex-tunniste ei ole muotoa VVVV/N: {t}")
                if tunnus not in out:
                    out.append(tunnus)
    return out


def _avain(viite: str) -> tuple[int, int]:
    n, v = viite.split("/")
    return int(v), int(n)


def jasenna(xml: str) -> dict:
    """Muutossäädökset, voimassaolo ja ajantasaistuspäivä ajantasaistetusta XML:stä.

    Finlex palauttaa useita versioita; amendedBy-luettelo on kaikissa sama.
    Kaikkien versioiden luettelot yhdistetään varmuuden vuoksi.
    """
    muutokset: set[str] = set()
    for lohko in re.findall(r"<finlex:amendedBy>(.*?)</finlex:amendedBy>", xml, re.S):
        muutokset.update(re.findall(r">(\d+/\d{4})<", lohko))
    if not muutokset:
        raise ValueError("XML:stä ei löytynyt finlex:amendedBy-luetteloa")
    voimassa = set(re.findall(r'<finlex:isInForce value="(true|false)"', xml))
    paivat = re.findall(r'<FRBRdate date="(\d{4}-\d{2}-\d{2})" name="dateConsolidated"', xml)
    return {
        "muutettu_saadoksilla": sorted(muutokset, key=_avain),
        "voimassa": voimassa == {"true"},
        "ajantasaistettu": max(paivat) if paivat else None,
    }


def vertaa(vanha: dict | None, uusi: dict) -> dict:
    if vanha is None:
        return {"uudet": [], "poistuneet": [], "voimassa_muuttui": False, "ensimmainen": True}
    a, b = set(vanha["muutettu_saadoksilla"]), set(uusi["muutettu_saadoksilla"])
    return {
        "uudet": sorted(b - a, key=_avain),
        "poistuneet": sorted(a - b, key=_avain),
        "voimassa_muuttui": vanha["voimassa"] != uusi["voimassa"],
        "ensimmainen": False,
    }


def hae(polku: str) -> str:
    url = PROXY + "?" + urllib.parse.urlencode({"fx": polku}, safe="/@")
    req = urllib.request.Request(url, headers={"User-Agent": "aci-geno-saantely/0.1"})
    with urllib.request.urlopen(req, timeout=120) as r:
        if r.status != 200:
            raise RuntimeError(f"{polku}: HTTP {r.status}")
        return r.read().decode("utf-8")


def nimeke(tunnus: str) -> str | None:
    v, n = tunnus.split("/")[1], tunnus.split("/")[0]
    try:
        xml = hae(f"akn/fi/act/statute/{v}/{n}/fin@")
    except Exception as e:  # nimeke on lisätieto; puuttuminen ei kaada tarkistusta
        return f"(nimeke ei saatavilla: {e})"
    m = re.search(r"<docTitle>([^<]+)", xml)
    return " ".join(m.group(1).split()) if m else None


def main() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--paivita", action="store_true")
    args = a.parse_args()
    rekisteri = json.loads(REKISTERI.read_text(encoding="utf-8"))
    vanha_tila = json.loads(TILA.read_text(encoding="utf-8")) if TILA.exists() else None
    if vanha_tila is not None and vanha_tila.get("schema") != SCHEMA:
        raise SystemExit(f"tuntematon tilaskeema {vanha_tila.get('schema')!r}")
    nyt = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    uusi_tila = {"schema": SCHEMA, "haettu_utc": nyt, "saadokset": {}}
    raportti = {"haettu_utc": nyt, "muutos": False, "saadokset": {}}
    for tunnus in finlex_saadokset(rekisteri):
        v, n = tunnus.split("/")
        tila = jasenna(hae(f"akn/fi/act/statute-consolidated/{v}/{n}"))
        uusi_tila["saadokset"][tunnus] = tila
        ero = vertaa((vanha_tila or {}).get("saadokset", {}).get(tunnus), tila)
        ero["uudet"] = [{"tunnus": u, "nimeke": nimeke(u)} for u in ero["uudet"]]
        if ero["uudet"] or ero["poistuneet"] or ero["voimassa_muuttui"]:
            raportti["muutos"] = True
        raportti["saadokset"][tunnus] = {**ero, "ajantasaistettu": tila["ajantasaistettu"],
                                         "viimeisin_muutos": tila["muutettu_saadoksilla"][-1]}
    print(json.dumps(raportti, ensure_ascii=False, indent=1))
    if args.paivita:
        TILA.write_text(json.dumps(uusi_tila, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
