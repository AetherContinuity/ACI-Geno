"""FI day-ahead (ENTSO-E A44) tunneittain kalenterivuosille, aci-entsoe-proxyn kautta.

PT15M keskiarvoistetaan tunneiksi; PT60M sellaisenaan. Puuttuvat positiot
(A03) täytetään edellisellä arvolla ja lasketaan. Vain standardikirjasto.
Käyttö: python3 fetch_spot_years.py --years 2024 2025 --out DIR
"""
import argparse, csv, hashlib, json, time, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE = "https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev"


def get(params):
    url = f"{BASE}/day-ahead-price?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "curl/8.0"})
    for k in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except Exception:
            if k == 2: raise
            time.sleep(5 * (k + 1))


def year(y, raw):
    start, end = datetime(y, 1, 1, tzinfo=timezone.utc), datetime(y + 1, 1, 1, tzinfo=timezone.utc)
    pts = {}  # (t, res_minutes) -> value
    a = start
    while a < end:
        b = datetime(a.year + (a.month == 12), a.month % 12 + 1, 1, tzinfo=timezone.utc)
        d = get({"bzn": "FI", "periodStart": a.strftime("%Y-%m-%dT%H:%M:%SZ"), "periodEnd": b.strftime("%Y-%m-%dT%H:%M:%SZ")})
        (raw / f"a44-fi-{a:%Y-%m}.json").write_text(json.dumps(d))
        for s in next(v for v in d.values() if isinstance(v, list)):
            for p in s["points"]:
                res = {"PT15M": 15, "PT60M": 60}[p["resolution"]]
                t = datetime.fromisoformat(p["timestamp"].replace("Z", "+00:00"))
                if start <= t < end:
                    pts[t] = (res, float(p["quantity"]))
        a = b
        time.sleep(2)
    rows, filled, last, h = [], 0, None, start
    while h < end:
        if h in pts and pts[h][0] == 60:
            last = pts[h][1]; rows.append((h, last)); h += timedelta(hours=1); continue
        vals = []
        for i in range(4):
            t = h + timedelta(minutes=15 * i)
            if t in pts and pts[t][0] == 15:
                last = pts[t][1]
            elif last is None:
                raise ValueError(f"alussa ei hintaa {t}")
            else:
                filled += 1
            vals.append(last)
        rows.append((h, sum(vals) / 4)); h += timedelta(hours=1)
    return rows, filled


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--years", type=int, nargs="+", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args(); out = Path(a.out)
    for y in a.years:
        raw = out / "raaka" / f"entsoe-spot-{y}"; raw.mkdir(parents=True, exist_ok=True)
        rows, filled = year(y, raw)
        p = out / f"spot-fi-{y}.csv"
        with p.open("w", newline="") as f:
            w = csv.writer(f); w.writerow(["timestamp_utc", "price_eur_mwh"])
            w.writerows((t.strftime("%Y-%m-%dT%H:%M:%SZ"), round(v, 4)) for t, v in rows)
        meta = dict(source="ENTSO-E A44 FI via aci-entsoe-proxy", hours=len(rows), carried_forward_positions=filled,
                    mean=round(sum(v for _, v in rows) / len(rows), 2), sha256=hashlib.sha256(p.read_bytes()).hexdigest())
        (out / f"spot-fi-{y}.json").write_text(json.dumps(meta, indent=1)); print(y, meta)


if __name__ == "__main__":
    main()
