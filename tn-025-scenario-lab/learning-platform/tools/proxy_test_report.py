"""Shared, source-neutral report helpers for TN-025 proxy tests.

This module deliberately does not interpret source-specific payloads. Adapters
must classify known worker/source/rate-limit/schema failures explicitly.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
from typing import Any, Iterable
from uuid import uuid4

CONTRACT_VERSION = "aci-proxy-test-report/0.1"
CHECK_STATUSES = {"pass", "fail", "skipped", "indeterminate"}
RESULT_STATES = {
    "synthetic_pass", "live_pass", "partial", "source_error",
    "worker_error", "test_environment_error", "rate_limited",
    "schema_changed", "not_tested",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def make_check(
    check_id: str,
    scope: str,
    status: str,
    request_ids: Iterable[str] = (),
    observed: Any = None,
    expected: Any = None,
    message: str = "",
) -> dict[str, Any]:
    if status not in CHECK_STATUSES:
        raise ValueError(f"Unknown check status: {status}")
    return {
        "check_id": check_id,
        "scope": scope,
        "status": status,
        "request_ids": list(request_ids),
        "observed": observed,
        "expected": expected,
        "message": message,
    }


def summarize_checks(checks: Iterable[dict[str, Any]]) -> dict[str, int]:
    counts = Counter(check.get("status") for check in checks)
    return {
        "passed": counts["pass"],
        "failed": counts["fail"],
        "skipped": counts["skipped"],
        "indeterminate": counts["indeterminate"],
    }


def derive_result_state(
    test_level: str,
    checks: list[dict[str, Any]],
    requests: list[dict[str, Any]],
    fault_domain: str | None = None,
) -> str:
    """Derive a run state without guessing source-specific error semantics.

    fault_domain is supplied by the adapter only when it has positive evidence.
    Transport errors are classified separately from HTTP/application errors.
    """
    if not checks and not requests:
        return "not_tested"

    if any(request.get("transport_error") for request in requests):
        return "test_environment_error"

    if fault_domain in {"source_error", "worker_error", "rate_limited", "schema_changed"}:
        return fault_domain

    statuses = [check.get("status") for check in checks]
    if not statuses:
        return "partial"
    if all(status == "pass" for status in statuses):
        return "synthetic_pass" if test_level == "synthetic" else "live_pass"
    return "partial"


def build_report(
    *,
    test_id: str,
    proxy_id: str,
    test_level: str,
    started_at: str,
    requests: list[dict[str, Any]],
    checks: list[dict[str, Any]],
    limitations: list[str] | None = None,
    known_transformations: list[str] | None = None,
    workflow_run_url: str | None = None,
    fault_domain: str | None = None,
    run_id: str | None = None,
    **optional: Any,
) -> dict[str, Any]:
    if test_level not in {"synthetic", "live_smoke", "live_data", "provenance", "cross_source"}:
        raise ValueError(f"Unknown test level: {test_level}")
    if fault_domain is not None and fault_domain not in {
        "source_error", "worker_error", "rate_limited", "schema_changed"
    }:
        raise ValueError(f"Unknown fault domain: {fault_domain}")
    finished_at = utc_now()
    report = {
        "contract_version": CONTRACT_VERSION,
        "test_id": test_id,
        "run_id": run_id or str(uuid4()),
        "proxy_id": proxy_id,
        "test_level": test_level,
        "started_at": started_at,
        "finished_at": finished_at,
        "result_state": derive_result_state(test_level, checks, requests, fault_domain),
        "requests": requests,
        "checks": checks,
        "limitations": limitations or [],
        "known_transformations": known_transformations or [],
        "summary": summarize_checks(checks),
        "workflow_run_url": workflow_run_url,
    }
    report.update(optional)
    return report
