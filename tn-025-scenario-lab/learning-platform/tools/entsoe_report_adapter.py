"""ENTSO-E-specific mapping into the common TN-025 proxy report contract."""
from __future__ import annotations

from typing import Any
from proxy_test_report import build_report, make_check


def _error(payload: Any) -> str | None:
    return payload.get("error") if isinstance(payload, dict) and isinstance(payload.get("error"), str) else None


def _fault(message: str | None) -> str | None:
    if not message:
        return None
    m = message.lower()
    if "429" in m or "rate limit" in m or "too many requests" in m:
        return "rate_limited"
    # ENTSO-E code 999 / "No matching data found" is an empty-result condition,
    # not proof that the upstream service is unavailable.
    if "no matching data" in m or "koodi 999" in m:
        return None
    if "entso-e http" in m or "entso-e ilmoitus" in m:
        return "source_error"
    if "tuntematon vastausrakenne" in m or "odotettiin " in m:
        return "schema_changed"
    return "worker_error"


def adapt_entsoe_report(
    *,
    manifest: dict[str, Any],
    detail_report: dict[str, Any],
    parsed: dict[str, Any],
    started_at: str,
    requested_period: dict[str, str],
    from_zone: str = "FI",
    to_zone: str = "SE1",
    bzn: str = "FI",
    workflow_run_url: str | None = None,
    environment: str = "local",
    git_commit: str | None = None,
) -> dict[str, Any]:
    """Convert legacy smoke-test checks to contract v0.1 without re-fetching data."""
    checks: list[dict[str, Any]] = []
    faults: list[str] = []
    requests: list[dict[str, Any]] = []

    route_map = {
        "status": "/status",
        "cross_border_flow": "/cross-border-flow",
        "generation_by_type": "/generation-by-type",
    }
    params_map = {
        "status": {},
        "cross_border_flow": {"from": from_zone, "to": to_zone, **requested_period},
        "generation_by_type": {"bzn": bzn, **requested_period},
    }

    for name, meta in manifest.get("requests", {}).items():
        payload = parsed.get(name)
        err = _error(payload)
        fault = _fault(err)
        if fault:
            faults.append(fault)
        if meta.get("transport_error"):
            status, scope, message = "fail", "transport", meta["transport_error"]
        elif meta.get("http_status") != 200:
            status, scope, message = "fail", "transport", f"HTTP {meta.get('http_status')}"
        elif not meta.get("json_parsed") or not isinstance(payload, dict):
            status, scope, message = "fail", "schema", "Vastaus ei ole kelvollinen JSON-olio."
            faults.append("schema_changed")
        elif err:
            status = "fail"
            scope = "source" if fault in {"source_error", "rate_limited"} else "proxy"
            message = err
        else:
            status, scope = "pass", "transport"
            message = "HTTP 200 ja JSON-olio; lähdedatan kelvollisuus tarkistetaan erikseen."
        checks.append(make_check(
            f"{name}_http_json", scope, status, [name],
            observed={"http_status": meta.get("http_status"), "json_parsed": meta.get("json_parsed"), "inner_error": err},
            expected={"http_status": 200, "json_object": True, "inner_error": None},
            message=message,
        ))

        content_type = meta.get("response_content_type")
        requests.append({
            "request_id": name,
            "method": "GET",
            "route": route_map.get(name, "unknown"),
            "request_parameters_redacted": params_map.get(name, {}),
            "requested_at": meta.get("requested_at"),
            "retrieved_at": meta.get("retrieved_at"),
            "http_status": meta.get("http_status"),
            "transport_error": meta.get("transport_error"),
            "source_status_or_inner_error": err,
            "response_content_type": content_type,
            "response_bytes": meta.get("body_bytes", 0),
            "raw_response_sha256": meta.get("body_sha256"),
            "body_file": meta.get("body_file"),
            "headers_file": meta.get("headers_file"),
        })

    status_payload = parsed.get("status")
    identity_ok = isinstance(status_payload, dict) and status_payload.get("name") == "aci-entsoe-proxy"
    checks.append(make_check(
        "status_identity", "proxy", "pass" if identity_ok else "fail", ["status"],
        observed={"name": status_payload.get("name") if isinstance(status_payload, dict) else None,
                  "version": status_payload.get("version") if isinstance(status_payload, dict) else None},
        expected={"name": "aci-entsoe-proxy"},
        message="Worker-identiteetti täsmää." if identity_ok else "Worker-identiteetti puuttuu tai ei täsmää.",
    ))

    flow = parsed.get("cross_border_flow")
    if isinstance(flow, dict):
        for direction in (f"{from_zone}_to_{to_zone}", f"{to_zone}_to_{from_zone}"):
            payload = flow.get(direction)
            err = _error(payload)
            fault = _fault(err)
            if fault:
                faults.append(fault)
            if err:
                checks.append(make_check(
                    f"a11_{direction}", "source" if fault in {"source_error", "rate_limited"} or "no matching data" in err.lower() else "proxy",
                    "fail", ["cross_border_flow"], observed={"error": err},
                    expected={"error": None}, message=err,
                ))
            elif isinstance(payload, dict) and isinstance(payload.get("series"), list):
                # The existing detailed check already contains the grid result.
                old = detail_report.get("checks", {}).get("a11_directions", {}).get("directions", {}).get(direction, {})
                passed = old.get("pass") is True
                checks.append(make_check(
                    f"a11_{direction}", "coverage", "pass" if passed else "fail",
                    ["cross_border_flow"], observed=old,
                    expected={"pass": True}, message="A11-suunnan aikaruudukko tarkistettu.",
                ))
            else:
                checks.append(make_check(
                    f"a11_{direction}", "schema", "indeterminate", ["cross_border_flow"],
                    observed={"payload_type": type(payload).__name__},
                    expected={"series": "array"}, message="Suunta puuttuu tai sarjarakenne ei ole tunnistettavissa.",
                ))
    else:
        checks.append(make_check(
            "a11_response", "schema", "indeterminate", ["cross_border_flow"],
            observed=None, expected={"directions": 2}, message="A11-vastaus puuttuu tai ei ole JSON-olio.",
        ))

    generation = parsed.get("generation_by_type")
    gen_error = _error(generation)
    fault = _fault(gen_error)
    if fault:
        faults.append(fault)
    if gen_error:
        checks.append(make_check(
            "a75_generation_by_type", "source" if fault in {"source_error", "rate_limited"} or "no matching data" in gen_error.lower() else "proxy",
            "fail", ["generation_by_type"], observed={"error": gen_error},
            expected={"error": None}, message=gen_error,
        ))
    elif isinstance(generation, dict) and isinstance(generation.get("series"), list):
        old_series = detail_report.get("checks", {}).get("a75_generation_by_type", {}).get("series", [])
        if not old_series:
            checks.append(make_check(
                "a75_nonempty_series", "coverage", "fail", ["generation_by_type"],
                observed={"raw_series_count": generation.get("raw_series_count"), "series_count": 0},
                expected={"series_count": "at least 1"}, message="A75 ei sisältänyt tarkistettavia sarjoja.",
            ))
        for item in old_series:
            passed = item.get("pass") is True
            checks.append(make_check(
                f"a75_series_{item.get('index')}", "coverage", "pass" if passed else "fail",
                ["generation_by_type"], observed=item, expected={"pass": True},
                message="A75-sarjan aikaruudukko tarkistettu.",
            ))
    else:
        checks.append(make_check(
            "a75_schema", "schema", "indeterminate", ["generation_by_type"],
            observed=None, expected={"series": "array"}, message="A75-sarjarakenne puuttuu.",
        ))

    fault_domain = next((x for x in ("rate_limited", "source_error", "schema_changed", "worker_error") if x in faults), None)
    status = status_payload if isinstance(status_payload, dict) else {}
    return build_report(
        test_id="entsoe-a11-a75-smoke",
        proxy_id="aci-entsoe-proxy",
        test_level="live_smoke",
        started_at=started_at,
        requests=requests,
        checks=checks,
        limitations=detail_report.get("limitations", []),
        known_transformations=[
            "ENTSO-E proxy flattens sparse Point elements using carry-forward; original Point positions/count are not retained.",
            "Client performs no interpolation or data normalization.",
            "A11 represents physical cross-border flow, not commercial scheduled exchange.",
        ],
        workflow_run_url=workflow_run_url,
        fault_domain=fault_domain,
        requested_period=requested_period,
        adapter_version="0.2",
        worker_version=status.get("version"),
        environment=environment,
        git_commit=git_commit,
    )
