"""TN-025 parametrien resolveri.

Ajo hakee jokaisen luvun rekisteristä. Rekisteröimätön tunnus, tuntematon
variantti tai puuttuva arvo nostaa virheen; hiljaista oletusarvoa ei ole.
Luokan '?' parametri palautuu vain kutsulla optional(), joka palauttaa None,
jotta kutsuja raportoi tuloksen osasummana eikä korvaa puutetta nollalla.

Ajon lopuksi snapshot() palauttaa käytetyt parametrit ja niiden SHA256:n.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

SCHEMA = "aci/tn025-param/v0.1"
CLASSES = ("O", "P", "S", "A", "H", "?")
VARIANTS = ("base", "low", "high")
DEFAULT_PATH = Path(__file__).with_name("rekisteri-v0.1.json")


class ParameterError(Exception):
    """Rekisteri on virheellinen tai ajo pyysi lukua, jota ei voi antaa."""


def _validate(p: dict) -> None:
    pid = p.get("id")
    if not isinstance(pid, str) or not pid:
        raise ParameterError(f"tunnus puuttuu: {p}")
    if p.get("class") not in CLASSES:
        raise ParameterError(f"{pid}: tuntematon luokka {p.get('class')!r}")
    if not p.get("unit"):
        raise ParameterError(f"{pid}: yksikkö puuttuu")
    has_value = p.get("value") is not None
    low, high = p.get("low"), p.get("high")
    has_range = low is not None or high is not None
    if p["class"] == "?":
        if has_value or has_range:
            raise ParameterError(f"{pid}: luokan '?' parametrilla ei saa olla arvoa")
        return
    if not p.get("source"):
        raise ParameterError(f"{pid}: lähde puuttuu (luokka {p['class']})")
    if not has_value and not has_range:
        raise ParameterError(f"{pid}: arvo puuttuu; käytä luokkaa '?'")
    if has_range:
        if low is None or high is None:
            raise ParameterError(f"{pid}: vaihteluvälistä puuttuu toinen pää")
        if low > high:
            raise ParameterError(f"{pid}: low > high")
        if has_value and not (low <= p["value"] <= high):
            raise ParameterError(f"{pid}: arvo vaihteluvälin ulkopuolella")


class Registry:
    def __init__(self, path: Path | str = DEFAULT_PATH):
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
        if raw.get("schema") != SCHEMA:
            raise ParameterError(f"tuntematon skeema {raw.get('schema')!r}")
        self._params: dict[str, dict] = {}
        for p in raw["parameters"]:
            _validate(p)
            if p["id"] in self._params:
                raise ParameterError(f"{p['id']}: tunnus kahdesti")
            self._params[p["id"]] = p
        self._used: dict[str, dict] = {}

    def __contains__(self, pid: str) -> bool:
        return pid in self._params

    def entry(self, pid: str) -> dict:
        if pid not in self._params:
            raise ParameterError(f"{pid}: ei rekisterissä")
        return self._params[pid]

    def _record(self, pid: str, variant: str, value) -> None:
        p = self._params[pid]
        self._used[f"{pid}@{variant}"] = {
            "id": pid, "variant": variant, "value": value,
            "unit": p["unit"], "class": p["class"], "source": p["source"],
        }

    def get(self, pid: str, variant: str = "base"):
        """Pakollinen luku. Luokan '?' parametri on virhe."""
        if variant not in VARIANTS:
            raise ParameterError(f"tuntematon variantti {variant!r}")
        p = self.entry(pid)
        if p["class"] == "?":
            raise ParameterError(f"{pid}: arvo puuttuu (luokka '?'); käytä optional()")
        if variant == "base":
            value = p.get("value")
            if value is None:
                raise ParameterError(f"{pid}: ei perusarvoa, vain vaihteluväli; pyydä low tai high")
        else:
            value = p.get(variant)
            if value is None:
                raise ParameterError(f"{pid}: ei varianttia {variant}")
        self._record(pid, variant, value)
        return value

    def optional(self, pid: str, variant: str = "base"):
        """Luku, joka voi puuttua. Palauttaa None, jos luokka on '?'."""
        p = self.entry(pid)
        if p["class"] == "?":
            self._record(pid, variant, None)
            return None
        return self.get(pid, variant)

    def snapshot(self) -> dict:
        used = [self._used[k] for k in sorted(self._used)]
        blob = json.dumps(used, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        return {"schema": SCHEMA, "parameters": used,
                "sha256": hashlib.sha256(blob.encode("utf-8")).hexdigest()}
