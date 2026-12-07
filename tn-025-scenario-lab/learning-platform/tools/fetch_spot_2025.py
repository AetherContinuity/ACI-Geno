"""Acquire FI 2025 hourly prices via existing ENTSO-E proxy. UTC, no client interpolation."""
import argparse
import csv
import hashlib
import json
import math
import time
import urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path
from entsoe_proxy_smoke_test import fetch, save_response, parse_utc

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    out = Path(args.out)
    raw = out / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    start = datetime(2025, 1, 1, tzinfo=timezone.utc)
    end = datetime(2026, 1, 1, tzinfo=timezone.utc)
    manifest = {}
    prices = {}
    day = start
    while day < end:
        name = day.date().isoformat()
        stop = min(end, day + timedelta(days=31))
        if stop.month != day.month and stop != end:
            stop = stop.replace(day=1, hour=0)
        url = "https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev/day-ahead-price?" + urllib.parse.urlencode({"bzn":"FI","periodStart":day.isoformat(),"periodEnd":stop.isoformat()})
        saved = save_response(name, fetch(url, 45), raw)
        payload = saved.pop("json")
        manifest[name] = dict(saved, url=url)
        (out / "manifest.json").write_text(json.dumps(manifest, indent=2))
        if saved["http_status"] != 200 or not isinstance(payload, dict):
            raise ValueError(f"Acquisition failed: {name}; HTTP={saved['http_status']}; transport={saved['transport_error']}; response={str(payload)[:500]}")
        if payload.get("bzn") != "FI" or not payload.get("series"):
            raise ValueError(f"Unexpected FI response: {name}")
        rows = []
        for series in payload["series"]:
            if series.get("currency") != "EUR" or series.get("measureUnit") != "MWH":
                raise ValueError(f"Unexpected price unit: {series.get('currency')}/{series.get('measureUnit')}")
            rows.extend(series["points"])
        for row in rows:
            if row.get("resolution") not in ("PT60M","PT1H","PT15M"):
                raise ValueError("Unexpected resolution")
            ts = parse_utc(row["timestamp"])
            price = row["quantity"]
            if isinstance(price, bool) or not isinstance(price, (float, int)) or not math.isfinite(price):
                raise ValueError(f"Invalid price: {ts}")
            if not day <= ts < stop:
                continue
            if ts in prices:
                raise ValueError(f"Duplicate: {ts}")
            prices[ts] = (price, 15 if row["resolution"]=="PT15M" else 60)
        day = stop
        time.sleep(0.25)
    native = out / "spot-fi-2025-native.csv"
    with native.open("w", newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(["timestamp_utc","price_eur_mwh","minutes"])
        writer.writerows((ts.isoformat(),*prices[ts]) for ts in sorted(prices))
    hourly={}
    cursor=start
    while cursor<end:
        total=0.
        for minute in (0,15,30,45):
            t=cursor+timedelta(minutes=minute)
            if t not in prices:
                raise ValueError(f"Missing interval {t}")
            value, duration=prices.pop(t)
            total+=value*duration/60
            if duration==60:
                if minute!=0: raise ValueError("Misaligned hourly interval")
                break
        hourly[cursor]=total
        cursor+=timedelta(hours=1)
    if prices: raise ValueError("Overlapping or extra intervals")
    target=out / "spot-fi-2025.csv"
    with target.open("w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(["timestamp_utc","price_eur_mwh"])
        writer.writerows((ts.isoformat(),v) for ts,v in hourly.items())
    values=list(hourly.values())
    report = dict(count=len(values), mean=sum(values)/len(values), minimum=min(values),
                  maximum=max(values), negative_hours=sum(v<0 for v in values),
                  sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
                  period="2025 UTC", source="ENTSO-E via aci-entsoe-proxy", limitation="Proxy carry-forward cannot be distinguished from original points")
    (out / "validation.json").write_text(json.dumps(report, indent=2))
    print(report)

if __name__ == "__main__":
    main()
