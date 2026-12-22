"""TN-025 säädösrekisterin lukija (saantely-v0.1.json).

Rekisteri kattaa vain säädökset, joita WEM-seuranta ei kata. Malli saa
säädöksistä kustannustermit tämän moduulin kautta:

- sahkokattila_lisa(): sähkökattilan sähkön lisäkustannus spotin päälle
  (sähkövero + jakeluverkon energiamaksu) jokaiselle tunnille.
- chp_polttoaine(): CHP:n polttoaineen hinta nollaluokituksen kanssa tai ilman.
- tila(): ajon säädöstila ja rekisterin SHA256 tallennettavaksi tulosten mukaan.

Kytkimet ovat ajon valintoja, eivät ennusteita:
  sahkokattila_luokka_i  sähkökattila menettää veroluokan II
  nollaluokitus_pois     puun päästöt lasketaan päästökaupassa
"""
from __future__ import annotations

import hashlib
import json
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

SCHEMA = "aci/tn025-saantely/v0.1"
DEFAULT_PATH = Path(__file__).with_name("saantely-v0.1.json")
KUOPIO_TZ = ZoneInfo("Europe/Helsinki")
KYTKIMET = ("sahkokattila_luokka_i", "nollaluokitus_pois")


class SaantelyError(Exception):
    """Rekisteri on virheellinen tai pyydettyä arvoa ei ole."""


def _pvm(s: str | None) -> date | None:
    return None if s is None else date.fromisoformat(s)


def _validate(raw: dict) -> dict[str, dict]:
    if raw.get("schema") != SCHEMA:
        raise SaantelyError(f"tuntematon skeema {raw.get('schema')!r}")
    tilat = set(raw["tilat"])
    out: dict[str, dict] = {}
    for s in raw["saadokset"]:
        sid = s.get("id")
        if not sid or sid in out:
            raise SaantelyError(f"puuttuva tai toistuva tunnus: {sid!r}")
        if s.get("tila") not in tilat:
            raise SaantelyError(f"{sid}: tuntematon tila {s.get('tila')!r}")
        if not s.get("lahde") or not s.get("tarkistettu"):
            raise SaantelyError(f"{sid}: lähde tai tarkistuspäivä puuttuu")
        if s.get("mallivaikutus") is None and not s.get("mallivaikutus_peruste"):
            raise SaantelyError(f"{sid}: ilman mallivaikutusta tarvitaan peruste")
        jaksot = sorted(s.get("arvot", []), key=lambda a: a["alku"])
        for a, b in zip(jaksot, jaksot[1:]):
            if a["loppu"] is None or _pvm(a["loppu"]) >= _pvm(b["alku"]):
                raise SaantelyError(f"{sid}: arvojaksot menevät päällekkäin")
        for a in jaksot:
            if a["loppu"] is not None and _pvm(a["loppu"]) < _pvm(a["alku"]):
                raise SaantelyError(f"{sid}: jakson loppu ennen alkua")
            if not a.get("yksikko"):
                raise SaantelyError(f"{sid}: yksikkö puuttuu")
        out[sid] = s
    return out


class Saantely:
    def __init__(self, path: Path | str = DEFAULT_PATH):
        data = Path(path).read_bytes()
        self.sha256 = hashlib.sha256(data).hexdigest()
        self._s = _validate(json.loads(data.decode("utf-8")))

    def __contains__(self, sid: str) -> bool:
        return sid in self._s

    def saados(self, sid: str) -> dict:
        try:
            return self._s[sid]
        except KeyError:
            raise SaantelyError(f"rekisteröimätön säädös {sid!r}") from None

    def arvo(self, sid: str, pvm: date):
        """Pvm:nä voimassa oleva arvo. Puuttuva jakso on virhe, ei nolla."""
        for a in self.saados(sid).get("arvot", []):
            if _pvm(a["alku"]) <= pvm and (a["loppu"] is None or pvm <= _pvm(a["loppu"])):
                return a["arvo"]
        raise SaantelyError(f"{sid}: ei arvoa päivälle {pvm.isoformat()}")

    def sahkovero(self, pvm: date, *, luokka_i: bool = False) -> float:
        return float(self.arvo("sahkovero_luokka_i" if luokka_i else "sahkovero_luokka_ii", pvm))

    def sahkokattila_lisa(
        self,
        aikaleimat_utc: list[datetime],
        *,
        verkko_talviarkipaiva_eur_mwh: float,
        verkko_muu_eur_mwh: float,
        luokka_i: bool = False,
    ) -> list[float]:
        """Sähkövero + jakeluverkon energiamaksu €/MWhe kullekin tunnille.

        Talviarkipäivä 1.12.–28.2. ma–pe klo 7–21 paikallista aikaa
        (Fingridin määritelmä; jakeluverkolle oletettu sama [H]).
        """
        out = []
        for t in aikaleimat_utc:
            if t.tzinfo is None:
                raise SaantelyError("aikaleiman on oltava aikavyöhykkeellinen")
            loc = t.astimezone(KUOPIO_TZ)
            talvi = loc.month in (12, 1, 2) and loc.weekday() < 5 and 7 <= loc.hour < 21
            verkko = verkko_talviarkipaiva_eur_mwh if talvi else verkko_muu_eur_mwh
            out.append(self.sahkovero(loc.date(), luokka_i=luokka_i) + verkko)
        return out

    @staticmethod
    def chp_polttoaine(
        hake_eur_mwh: float,
        *,
        nollaluokitus_pois: bool = False,
        eua_eur_t: float | None = None,
        puu_co2_t_per_mwh: float | None = None,
    ) -> float:
        """CHP:n polttoaine €/MWh. Nollaluokitus päällä: pelkkä hake."""
        if not nollaluokitus_pois:
            return float(hake_eur_mwh)
        if eua_eur_t is None or puu_co2_t_per_mwh is None:
            raise SaantelyError("nollaluokitus_pois vaatii EUA-hinnan ja puun päästökertoimen")
        return float(hake_eur_mwh) + float(eua_eur_t) * float(puu_co2_t_per_mwh)

    def tila(self, pvm: date, **kytkimet: bool) -> dict:
        """Ajon säädöstila tuloksiin: voimassa olevat säädökset, kytkimet, SHA256."""
        tuntematon = set(kytkimet) - set(KYTKIMET)
        if tuntematon:
            raise SaantelyError(f"tuntemattomat kytkimet: {sorted(tuntematon)}")
        return {
            "rekisteri": DEFAULT_PATH.name,
            "sha256": self.sha256,
            "pvm": pvm.isoformat(),
            "kytkimet": {k: bool(kytkimet.get(k, False)) for k in KYTKIMET},
            "saadokset": {sid: s["tila"] for sid, s in sorted(self._s.items())},
        }
