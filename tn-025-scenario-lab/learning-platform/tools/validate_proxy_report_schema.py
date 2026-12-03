"""Validate proxy test reports against the shared v0.1 JSON Schema."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from proxy_test_report import build_report, make_check


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", help="Validate an existing report.json instead of generating a fixture.")
    parser.add_argument(
        "--output",
        default="artifacts/proxy-test-report.synthetic.json",
        help="Path for the generated synthetic report (fixture mode only).",
    )
    args = parser.parse_args()

    learning_platform = Path(__file__).resolve().parents[1]
    schema_path = learning_platform / "schemas" / "aci-proxy-test-report-0.1.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())

    if args.input:
        report_path = Path(args.input)
        report = json.loads(report_path.read_text(encoding="utf-8"))
        errors = sorted(validator.iter_errors(report), key=lambda error: list(error.path))
        if errors:
            for error in errors:
                location = ".".join(str(part) for part in error.path) or "<root>"
                print(f"SCHEMA ERROR at {location}: {error.message}")
            return 1
        print(f"Schema valid: {schema_path}")
        print(f"Report valid: {report_path}")
        return 0

    report = build_report(
        test_id="proxy-report-schema-selftest",
        proxy_id="aci-entsoe-proxy",
        test_level="synthetic",
        started_at="2026-12-03T00:00:00Z",
        requests=[],
        checks=[
            make_check(
                "synthetic_contract_shape",
                "schema",
                "pass",
                observed={"fixture": "generated"},
                expected={"contract_version": "aci-proxy-test-report/0.1"},
                message="Synthetic fixture for schema validation.",
            )
        ],
        run_id="schema-validation-fixture",
        environment="github-actions",
    )
    errors = sorted(validator.iter_errors(report), key=lambda error: list(error.path))
    if errors:
        for error in errors:
            location = ".".join(str(part) for part in error.path) or "<root>"
            print(f"SCHEMA ERROR at {location}: {error.message}")
        return 1

    # Guard the conditional rule: a synthetic test must never claim live_pass.
    invalid_report = dict(report)
    invalid_report["result_state"] = "live_pass"
    if not list(validator.iter_errors(invalid_report)):
        raise AssertionError("Schema accepted live_pass for a synthetic test level.")

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Schema valid: {schema_path}")
    print(f"Synthetic report valid: {output}")
    print("Conditional negative test: rejected live_pass for synthetic test level.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
