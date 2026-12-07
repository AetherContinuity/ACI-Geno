"""K-TALVI: FI day-ahead (A44) ja ≥100 MW tuotantokeskeytykset (A80), 1.10.2025–1.5.2026.

ENTSO-E aci-entsoe-proxyn kautta, kuukausi kerrallaan. Varttihinnat
keskiarvoistetaan tunneiksi UTC:ssä. Puuttuvat vartit (A03-pakkaus) täytetään
edellisellä arvolla ja niiden lukumäärä kirjataan. Vain standardikirjasto.

Käyttö: python3 fetch_winter_2025_26.py --out tn-025-scenario-lab/tieto/syotteet
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE = "https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev"
START = datetime(2025, 10, 1, tzinfo=timezone.utc)
END = datetime(2026, 5, 1, tzinfo=timezone.utc)
Q = timedelta(minutes=15)


def _get(route: str, params: dict) -> dict:
    url = f"{BASE}/{route}?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "curl/8.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except Exception:
            if attempt == 2:
                raise
            time.sleep(5 * (attempt + 1))


def _months():
    a = START
    while a < END:
        b = datetime(a.year + (a.month == 12), a.month % 12 + 1, 1, tzinfo=timezone.utc)
        yield a, min(b, END)
        a = b


def _iso(t: datetime) -> str:
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def prices(raw_dir: Path) -> tuple[list, dict]:
    q: dict[datetime, float] = {}
    for a, b in _months():
        d = _get("day-ahead-price", {"bzn": "FI", "periodStart": _iso(a), "periodEnd": _iso(b)})
        (raw_dir / f"a44-fi-{a:%Y-%m}.json").write_text(json.dumps(d), encoding="utf-8")
        for s in next(v for v in d.values() if isinstance(v, list)):
            for p in s["points"]:
                if p.get("resolution") != "PT15M":
                    raise ValueError(f"odottamaton resoluutio {p.get('resolution')}")
                t = datetime.fromisoformat(p["timestamp"].replace("Z", "+00:00"))
                if START <= t < END:
                    q[t] = float(p["quantity"])
        time.sleep(2)
    filled, last, t, series = 0, None, START, {}
    while t < END:
        if t in q:
            last = q[t]
        elif last is None:
            raise ValueError(f"jakson alussa ei hintaa {t}")
        else:
            filled += 1
        series[t] = q.get(t, last)
        t += Q
    rows, h = [], START
    while h < END:
        vals = [series[h + i * Q] for i in range(4)]
        rows.append((_iso(h), round(sum(vals) / 4, 4)))
        h += timedelta(hours=1)
    return rows, {"quarter_points_observed": len(q), "quarter_points_carried_forward": filled, "hours": len(rows)}


def outages(raw_dir: Path) -> dict:
    d = _get("generation-unavailability", {"bzn": "FI", "periodStart": _iso(START), "periodEnd": _iso(END)})
    (raw_dir / "a80-fi-2025-10_2026-04.json").write_text(json.dumps(d), encoding="utf-8")
    return d


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    out = Path(a.out)
    raw = out / "raaka" / "entsoe-talvi-2025-26"
    raw.mkdir(parents=True, exist_ok=True)
    rows, pmeta = prices(raw)
    csv_path = out / "spot-fi-talvi-2025-26.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["timestamp_utc", "price_eur_mwh"])
        w.writerows(rows)
    a80 = outages(raw)
    meta = {
        "aineisto": "K-TALVI ENTSO-E FI 2025-10-01..2026-05-01 UTC",
        "source": "ENTSO-E Transparency via aci-entsoe-proxy (A44, A80)",
        "fetched_utc": _iso(datetime.now(timezone.utc)),
        "prices": pmeta | {"method": "PT15M -> tunnin aritmeettinen keskiarvo; puuttuvat vartit edellisellä arvolla",
                            "sha256": hashlib.sha256(csv_path.read_bytes()).hexdigest()},
        "a80_keys": [k for k in a80 if not isinstance(a80[k], list)],
        "raw_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(raw.iterdir())},
    }
    (out / "spot-fi-talvi-2025-26.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(meta["prices"], ensure_ascii=False))


if __name__ == "__main__":
    main()
