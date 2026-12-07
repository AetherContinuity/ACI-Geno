"""K-TALVI v0.3 L4: Suomen tunneittainen nettotuonti ENTSO-E A11 -rajavirroista.

Rajat FI–SE1, FI–SE3, FI–EE, FI–NO4. Nettotuonti = sum(X->FI) - sum(FI->X),
tunnin keskiarvo vartti- tai tuntipisteistä. Puuttuva piste = 0 ja lasketaan.
Käyttö: python3 fetch_flows.py OUT_CSV OUT_META
"""
import csv, hashlib, json, sys, time, urllib.parse, urllib.request
from collections import defaultdict
from datetime import datetime, timedelta, timezone

BASE = "https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev/cross-border-flow"
START = datetime(2025, 4, 26, tzinfo=timezone.utc)  # 72 h esijakso ennen sarjan alkua 30.4.
END = datetime(2026, 5, 1, tzinfo=timezone.utc)
BORDERS = ("SE1", "SE3", "EE", "NO4")


def get(params):
    req = urllib.request.Request(BASE + "?" + urllib.parse.urlencode(params), headers={"User-Agent": "curl/8.0"})
    for k in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except Exception:
            if k == 3: raise
            time.sleep(6 * (k + 1))


def main():
    out_csv, out_meta = sys.argv[1:3]
    sums = defaultdict(lambda: defaultdict(float)); counts = defaultdict(lambda: defaultdict(int))
    a = START; calls = 0
    while a < END:
        b = min(END, a + timedelta(days=31))
        for x in BORDERS:
            d = get({"from": "FI", "to": x, "periodStart": a.strftime("%Y-%m-%dT%H:%M:%SZ"), "periodEnd": b.strftime("%Y-%m-%dT%H:%M:%SZ")})
            calls += 1
            for key, sign in ((f"FI_to_{x}", -1), (f"{x}_to_FI", 1)):
                for s in d.get(key, {}).get("series", []):
                    for p in s["points"]:
                        t = datetime.fromisoformat(p["timestamp"].replace("Z", "+00:00"))
                        h = t.replace(minute=0)
                        if START <= h < END:
                            sums[h][key] += sign * float(p["quantity"]); counts[h][key] += 1
            time.sleep(1.5)
        a = b
    keys = [f"FI_to_{x}" for x in BORDERS] + [f"{x}_to_FI" for x in BORDERS]
    rows, gaps = [], 0
    h = START
    while h < END:
        net = 0.0
        for k in keys:
            n = counts[h][k]
            if n:
                net += sums[h][k] / n
            else:
                gaps += 1
        rows.append((h, net)); h += timedelta(hours=1)
    with open(out_csv, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["timestamp_utc", "net_import_mw"])
        w.writerows((t.strftime("%Y-%m-%dT%H:%M:%SZ"), round(v, 2)) for t, v in rows)
    meta = dict(source="ENTSO-E A11 via aci-entsoe-proxy", borders=BORDERS, hours=len(rows), missing_border_direction_hours=gaps,
                calls=calls, sha256=hashlib.sha256(open(out_csv, "rb").read()).hexdigest())
    json.dump(meta, open(out_meta, "w"), indent=1); print(meta)


if __name__ == "__main__":
    main()
