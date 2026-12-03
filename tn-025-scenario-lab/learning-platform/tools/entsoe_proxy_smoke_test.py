#!/usr/bin/env python3
"""
ENTSO-E proxy smoke test for the TN-025 learning platform.

Uses the existing aci-entsoe-proxy Worker. It does not call ENTSO-E directly,
does not interpolate, and does not alter proxy responses.

Default test window: 2024-01-15 00:00–24:00 UTC.
Endpoints: /status, /cross-border-flow (both directions), /generation-by-type.

Usage:
  python entsoe_proxy_smoke_test.py
  python entsoe_proxy_smoke_test.py --start 2024-01-15T00:00:00Z --end 2024-01-16T00:00:00Z
  python entsoe_proxy_smoke_test.py --base-url https://your-worker.workers.dev --out ./entsoe-test

Outputs:
  raw/*.body       Exact response bytes, including non-JSON error bodies
  raw/*.headers.json
  manifest.json    Request/response metadata and SHA-256 hashes
  report.json      Validation results

Important limitation:
  The current proxy flattens ENTSO-E sparse Point elements using carry-forward,
  but its JSON response does not retain the original Point positions/count.
  Therefore this client can validate the flattened time grid and null values,
  but CANNOT distinguish original observations from carry-forward values.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from entsoe_report_adapter import adapt_entsoe_report


DEFAULT_BASE_URL = "https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev"
DEFAULT_START = "2024-01-15T00:00:00Z"
DEFAULT_END = "2024-01-16T00:00:00Z"


def parse_utc(value: str) -> datetime:
    normalized = value[:-1] + "+00:00" if value.endswith("Z") else value
    dt = datetime.fromisoformat(normalized)
    if dt.tzinfo is None:
        raise argparse.ArgumentTypeError("Aikaleimassa pitää olla aikavyöhyke (suositus: Z).")
    return dt.astimezone(timezone.utc)


def iso_z(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def safe_json(data: bytes) -> Any:
    try:
        return json.loads(data.decode("utf-8-sig"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None


def fetch(url: str, timeout: int) -> dict[str, Any]:
    requested_at = datetime.now(timezone.utc)
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "TN025-ENTSOE-proxy-smoke-test/0.1",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read()
            retrieved_at = datetime.now(timezone.utc)
            return {
                "requested_at": iso_z(requested_at),
                "retrieved_at": iso_z(retrieved_at),
                "http_status": response.status,
                "headers": dict(response.headers.items()),
                "body": body,
                "transport_error": None,
            }
    except urllib.error.HTTPError as exc:
        body = exc.read()
        retrieved_at = datetime.now(timezone.utc)
        return {
            "requested_at": iso_z(requested_at),
            "retrieved_at": iso_z(retrieved_at),
            "http_status": exc.code,
            "headers": dict(exc.headers.items()) if exc.headers else {},
            "body": body,
            "transport_error": None,
        }
    except Exception as exc:  # network/DNS/TLS/timeout errors are recorded, not hidden
        retrieved_at = datetime.now(timezone.utc)
        return {
            "requested_at": iso_z(requested_at),
            "retrieved_at": iso_z(retrieved_at),
            "http_status": None,
            "headers": {},
            "body": b"",
            "transport_error": f"{type(exc).__name__}: {exc}",
        }


def point_summary(points: list[dict[str, Any]], start: datetime, end: datetime,
                  interval_minutes: int | None) -> dict[str, Any]:
    # Both A11 and A75 use the resolution declared by every point.
    resolutions = set()
    for point in points:
        match = re.fullmatch(r"PT(\d+)([MH])", str(point.get("resolution") or "")) if isinstance(point, dict) else None
        resolutions.add(int(match.group(1)) * (60 if match.group(2) == "H" else 1) if match else None)
    used_interval = next(iter(resolutions)) if len(resolutions) == 1 else None
    if (not used_interval or used_interval <= 0
            or (interval_minutes is not None and interval_minutes != used_interval)
            or (end - start).total_seconds() % (used_interval * 60)):
        return {
            "point_count": len(points),
            "expected_point_count": None,
            "interval_minutes_used": None,
            "grid_ok": False,
            "error": "Puuttuva, ristiriitainen tai aikaväliin sopimaton resoluutio.",
        }
    expected = int((end - start).total_seconds() // (used_interval * 60))
    timestamps: list[datetime] = []
    invalid_timestamps = 0
    null_values = 0
    for point in points:
        if not isinstance(point, dict):
            invalid_timestamps += 1
            continue
        raw_ts = point.get("timestamp")
        try:
            timestamps.append(parse_utc(str(raw_ts)))
        except Exception:
            invalid_timestamps += 1
        if point.get("quantity") is None:
            null_values += 1

    unique = set(timestamps)
    duplicates = len(timestamps) - len(unique)
    expected_times = {
        start + timedelta(minutes=used_interval * i) for i in range(expected)
    }
    actual_times = set(timestamps)
    missing_times = sorted(expected_times - actual_times)
    unexpected_times = sorted(actual_times - expected_times)

    return {
        "point_count": len(points),
        "expected_point_count": expected,
        "interval_minutes_used": used_interval,
        "unique_timestamp_count": len(unique),
        "duplicate_timestamp_count": duplicates,
        "invalid_timestamp_count": invalid_timestamps,
        "null_quantity_count": null_values,
        "missing_timestamp_count": len(missing_times),
        "unexpected_timestamp_count": len(unexpected_times),
        "first_timestamp": iso_z(min(timestamps)) if timestamps else None,
        "last_timestamp": iso_z(max(timestamps)) if timestamps else None,
        "grid_ok": (
            len(points) == expected
            and len(unique) == expected
            and duplicates == 0
            and invalid_timestamps == 0
            and not missing_times
            and not unexpected_times
        ),
    }


def save_response(name: str, response: dict[str, Any], raw_dir: Path) -> dict[str, Any]:
    body_path = raw_dir / f"{name}.body"
    headers_path = raw_dir / f"{name}.headers.json"
    body = response["body"]
    body_path.write_bytes(body)
    headers_path.write_text(
        json.dumps(response["headers"], ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    parsed = safe_json(body)
    return {
        "requested_at": response["requested_at"],
        "retrieved_at": response["retrieved_at"],
        "http_status": response["http_status"],
        "response_content_type": next((v for k, v in response["headers"].items() if k.lower() == "content-type"), None),
        "transport_error": response["transport_error"],
        "headers_file": str(headers_path.relative_to(raw_dir.parent)),
        "body_file": str(body_path.relative_to(raw_dir.parent)),
        "body_bytes": len(body),
        "body_sha256": hashlib.sha256(body).hexdigest(),
        "json_parsed": parsed is not None,
        "json": parsed,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Testaa olemassa olevaa ENTSO-E-proxya.")
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL)
    parser.add_argument("--start", default=DEFAULT_START)
    parser.add_argument("--end", default=DEFAULT_END)
    parser.add_argument("--from-zone", default="FI")
    parser.add_argument("--to-zone", default="SE1")
    parser.add_argument("--bzn", default="FI")
    parser.add_argument("--interval-minutes", type=int, default=None,
                        help="Valinnainen A11-resoluution tarkistus; oletuksena käytetään aineiston resolution-kenttää.")
    parser.add_argument("--timeout", type=int, default=45)
    parser.add_argument("--out", default="entsoe-proxy-test")
    args = parser.parse_args()

    try:
        start, end = parse_utc(args.start), parse_utc(args.end)
    except Exception as exc:
        parser.error(str(exc))
    if end <= start:
        parser.error("--end pitää olla --start-arvoa myöhempi.")
    if args.interval_minutes is not None and args.interval_minutes <= 0:
        parser.error("--interval-minutes pitää olla positiivinen.")
    if args.interval_minutes is not None and (end - start).total_seconds() % (args.interval_minutes * 60):
        parser.error("Aikavälin pituuden pitää olla jaollinen mittausvälillä.")

    base = args.base_url.rstrip("/")
    out_dir = Path(args.out)
    raw_dir = out_dir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    common = {
        "periodStart": iso_z(start),
        "periodEnd": iso_z(end),
    }
    requests = {
        "status": f"{base}/status",
        "cross_border_flow": (
            f"{base}/cross-border-flow?"
            + urllib.parse.urlencode({
                "from": args.from_zone,
                "to": args.to_zone,
                **common,
            })
        ),
        "generation_by_type": (
            f"{base}/generation-by-type?"
            + urllib.parse.urlencode({"bzn": args.bzn, **common})
        ),
    }

    manifest: dict[str, Any] = {
        "test_name": "TN-025 ENTSO-E proxy smoke test",
        "test_version": "0.1",
        "created_at": iso_z(datetime.now(timezone.utc)),
        "base_url": base,
        "requested_period": common,
        "interval_minutes": args.interval_minutes,
        "expected_points_per_series": int(
            (end - start).total_seconds() // (args.interval_minutes * 60)
        ) if args.interval_minutes is not None else None,
        "requests": {},
        "provenance_note": (
            "Proxy response only. No interpolation by this client. The proxy's "
            "carry-forward normalization is not separable from source observations "
            "in the current response schema."
        ),
    }
    parsed: dict[str, Any] = {}

    for name, url in requests.items():
        print(f"GET {name}: {url}")
        response = fetch(url, args.timeout)
        saved = save_response(name, response, raw_dir)
        parsed[name] = saved.pop("json")
        manifest["requests"][name] = {
            key: value for key, value in saved.items()
        }

    report: dict[str, Any] = {
        "created_at": iso_z(datetime.now(timezone.utc)),
        "requested_period": common,
        "checks": {},
        "limitations": [
            "Proxy käyttää carry-forward-täydennystä harvoihin ENTSO-E Point-elementteihin.",
            "Nykyinen JSON-vastaus ei paljasta alkuperäisten Point-elementtien määriä/positioita.",
            "Siksi observed vs. carried_forward -luokittelua ei voi todentaa tällä asiakasohjelmalla.",
            "Tämä testi ei interpoloi eikä muuta lähdevastauksia.",
            "A11 kuvaa fyysisiä rajavirtoja, ei kaupallista suunniteltua vaihtoa.",
        ],
    }

    # Transport and JSON checks
    for name, meta in manifest["requests"].items():
        ok = (
            meta["http_status"] == 200
            and meta["transport_error"] is None
            and meta["json_parsed"]
            and isinstance(parsed.get(name), dict)
        )
        report["checks"][f"{name}_http_json"] = {
            "pass": ok,
            "http_status": meta["http_status"],
            "transport_error": meta["transport_error"],
            "json_parsed": meta["json_parsed"],
        }

    # /status sanity check
    status = parsed.get("status")
    report["checks"]["status_identity"] = {
        "pass": isinstance(status, dict) and status.get("name") == "aci-entsoe-proxy",
        "reported_name": status.get("name") if isinstance(status, dict) else None,
        "reported_version": status.get("version") if isinstance(status, dict) else None,
        "reported_status": status.get("status") if isinstance(status, dict) else None,
    }

    # A11: both directions must independently be present and valid.
    flow = parsed.get("cross_border_flow")
    flow_checks: dict[str, Any] = {}
    if isinstance(flow, dict):
        for direction in (f"{args.from_zone}_to_{args.to_zone}",
                          f"{args.to_zone}_to_{args.from_zone}"):
            payload = flow.get(direction)
            if not isinstance(payload, dict) or payload.get("error"):
                flow_checks[direction] = {
                    "pass": False,
                    "error": payload.get("error") if isinstance(payload, dict) else "direction missing",
                }
                continue
            series = payload.get("series")
            points = [
                point
                for item in (series if isinstance(series, list) else [])
                for point in (item.get("points", []) if isinstance(item, dict) else [])
            ]
            summary = point_summary(points, start, end, args.interval_minutes)
            flow_checks[direction] = {"pass": summary["grid_ok"], **summary}
    else:
        flow_checks["error"] = "A11 response missing or not a JSON object"

    report["checks"]["a11_directions"] = {
        "pass": len(flow_checks) == 2 and all(
            item.get("pass") is True for item in flow_checks.values()
            if isinstance(item, dict)
        ),
        "directions": flow_checks,
    }

    # A75: report each generation series separately; no aggregation is performed.
    generation = parsed.get("generation_by_type")
    generation_checks: list[dict[str, Any]] = []
    if isinstance(generation, dict) and isinstance(generation.get("series"), list):
        for index, series in enumerate(generation["series"]):
            if not isinstance(series, dict):
                continue
            points = series.get("points", [])
            summary = point_summary(
                points if isinstance(points, list) else [],
                start, end, None,
            )
            generation_checks.append({
                "index": index,
                "psrType": series.get("psrType"),
                "direction": series.get("direction"),
                "pass": summary["grid_ok"],
                **summary,
            })
    gen_ok = bool(generation_checks) and all(x["pass"] for x in generation_checks)
    report["checks"]["a75_generation_by_type"] = {
        "pass": gen_ok,
        "series_count": len(generation_checks),
        "raw_series_count": (
            generation.get("raw_series_count") if isinstance(generation, dict) else None
        ),
        "series": generation_checks,
        "error": generation.get("error") if isinstance(generation, dict) else "response missing",
    }

    overall = all(
        item.get("pass") is True
        for item in report["checks"].values()
        if isinstance(item, dict) and "pass" in item
    )
    report["overall_pass"] = overall
    report["result"] = "PASS" if overall else "FAIL_OR_INCOMPLETE"

    # Preserve detailed legacy diagnostics; report.json uses the common contract.
    # No requests are repeated and raw evidence is untouched.
    detail_report = report
    report = adapt_entsoe_report(
        manifest=manifest,
        detail_report=detail_report,
        parsed=parsed,
        started_at=manifest["created_at"],
        requested_period=common,
        from_zone=args.from_zone,
        to_zone=args.to_zone,
        bzn=args.bzn,
        workflow_run_url=(
            f"{os.environ['GITHUB_SERVER_URL']}/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
            if all(os.environ.get(key) for key in ("GITHUB_SERVER_URL", "GITHUB_REPOSITORY", "GITHUB_RUN_ID"))
            else None
        ),
        environment="github-actions" if os.environ.get("GITHUB_ACTIONS") == "true" else "local",
        git_commit=os.environ.get("GITHUB_SHA"),
    )

    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (out_dir / "report-detail.json").write_text(
        json.dumps(detail_report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (out_dir / "report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"\n{report['result_state']}")
    print(f"Manifest: {out_dir / 'manifest.json'}")
    print(f"Report:   {out_dir / 'report.json'}")
    print(f"Raw:      {raw_dir}")
    return 0 if overall else 2


if __name__ == "__main__":
    sys.exit(main())
