import unittest

from proxy_test_report import build_report, derive_result_state, make_check, summarize_checks
from entsoe_report_adapter import adapt_entsoe_report


class ProxyReportTests(unittest.TestCase):
    def setUp(self):
        self.passing = [make_check("payload_valid", "schema", "pass", ["r1"])]
        self.request = [{
            "request_id": "r1",
            "http_status": 200,
            "transport_error": None,
        }]

    def test_all_live_checks_pass(self):
        self.assertEqual(
            derive_result_state("live_smoke", self.passing, self.request),
            "live_pass",
        )

    def test_synthetic_pass_is_not_live_pass(self):
        self.assertEqual(
            derive_result_state("synthetic", self.passing, []),
            "synthetic_pass",
        )

    def test_skipped_check_prevents_pass(self):
        checks = self.passing + [make_check("optional", "source", "skipped")]
        self.assertEqual(derive_result_state("live_smoke", checks, self.request), "partial")

    def test_indeterminate_check_prevents_pass(self):
        checks = self.passing + [make_check("unknown", "source", "indeterminate")]
        self.assertEqual(derive_result_state("live_smoke", checks, self.request), "partial")

    def test_transport_error_is_environment_error(self):
        request = [{"request_id": "r1", "http_status": None, "transport_error": "TimeoutError"}]
        self.assertEqual(derive_result_state("live_smoke", [], request), "test_environment_error")

    def test_fault_domain_must_be_explicit(self):
        self.assertEqual(
            derive_result_state("live_smoke", self.passing, self.request, "source_error"),
            "source_error",
        )
        self.assertEqual(
            derive_result_state("live_smoke", self.passing, self.request, "worker_error"),
            "worker_error",
        )
        self.assertEqual(
            derive_result_state("live_smoke", self.passing, self.request, "rate_limited"),
            "rate_limited",
        )

    def test_no_evidence_is_not_tested(self):
        self.assertEqual(derive_result_state("live_smoke", [], []), "not_tested")

    def test_summary_counts_all_statuses(self):
        checks = [
            make_check("a", "schema", "pass"),
            make_check("b", "schema", "fail"),
            make_check("c", "source", "skipped"),
            make_check("d", "source", "indeterminate"),
        ]
        self.assertEqual(
            summarize_checks(checks),
            {"passed": 1, "failed": 1, "skipped": 1, "indeterminate": 1},
        )

    def test_report_uses_contract_shape(self):
        report = build_report(
            test_id="synthetic-report-test",
            proxy_id="aci-entsoe-proxy",
            test_level="synthetic",
            started_at="2026-12-03T00:00:00Z",
            requests=[],
            checks=[make_check("report_shape", "schema", "pass")],
            run_id="fixed-test-run",
        )
        self.assertEqual(report["contract_version"], "aci-proxy-test-report/0.1")
        self.assertEqual(report["result_state"], "synthetic_pass")
        self.assertEqual(report["run_id"], "fixed-test-run")
        self.assertEqual(report["summary"]["passed"], 1)


class EntsoeAdapterTests(unittest.TestCase):
    def setUp(self):
        self.manifest = {
            "requests": {
                "status": {
                    "http_status": 200, "transport_error": None, "json_parsed": True,
                    "retrieved_at": "2026-12-03T20:00:00Z", "body_bytes": 2,
                    "body_sha256": "a" * 64, "body_file": "raw/status.body",
                    "headers_file": "raw/status.headers.json", "response_content_type": "application/json",
                },
                "cross_border_flow": {
                    "http_status": 200, "transport_error": None, "json_parsed": True,
                    "retrieved_at": "2026-12-03T20:00:01Z", "body_bytes": 2,
                    "body_sha256": "b" * 64, "body_file": "raw/flow.body",
                    "headers_file": "raw/flow.headers.json", "response_content_type": "application/json",
                },
                "generation_by_type": {
                    "http_status": 200, "transport_error": None, "json_parsed": True,
                    "retrieved_at": "2026-12-03T20:00:02Z", "body_bytes": 2,
                    "body_sha256": "c" * 64, "body_file": "raw/generation.body",
                    "headers_file": "raw/generation.headers.json", "response_content_type": "application/json",
                },
            }
        }
        self.detail = {
            "limitations": ["carry-forward provenance unavailable"],
            "checks": {
                "a11_directions": {
                    "directions": {
                        "FI_to_SE1": {"pass": True, "point_count": 96},
                        "SE1_to_FI": {"pass": True, "point_count": 96},
                    }
                },
                "a75_generation_by_type": {
                    "series": [{"index": 0, "pass": True, "point_count": 24}]
                },
            },
        }

    def make(self, flow_payload=None, generation_payload=None):
        parsed = {
            "status": {"name": "aci-entsoe-proxy", "version": "0.2.0"},
            "cross_border_flow": flow_payload or {
                "FI_to_SE1": {"series": []}, "SE1_to_FI": {"series": []}
            },
            "generation_by_type": generation_payload or {"series": [{"psrType": "B19", "points": []}]},
        }
        return adapt_entsoe_report(
            manifest=self.manifest, detail_report=self.detail, parsed=parsed,
            started_at="2026-12-03T20:00:00Z",
            requested_period={"periodStart": "2024-01-15T00:00:00Z", "periodEnd": "2024-01-16T00:00:00Z"},
        )

    def test_entsoe_no_matching_data_is_partial_not_source_outage(self):
        report = self.make(flow_payload={
            "FI_to_SE1": {"series": []},
            "SE1_to_FI": {"error": "ENTSO-E ilmoitus: No matching data found (koodi 999)"},
        })
        self.assertEqual(report["result_state"], "partial")

    def test_http_200_with_unknown_inner_error_is_not_guessed_as_source_error(self):
        report = self.make(flow_payload={
            "FI_to_SE1": {"series": []},
            "SE1_to_FI": {"error": "Unexpected internal failure"},
        })
        self.assertEqual(report["result_state"], "worker_error")

    def test_a75_top_level_error_is_classified(self):
        report = self.make(generation_payload={"error": "ENTSO-E HTTP 429: Too Many Requests"})
        self.assertEqual(report["result_state"], "rate_limited")

    def test_request_evidence_fields_are_mapped(self):
        report = self.make()
        request = report["requests"][0]
        self.assertEqual(request["request_id"], "status")
        self.assertEqual(request["route"], "/status")
        self.assertEqual(request["raw_response_sha256"], "a" * 64)
        self.assertEqual(request["response_content_type"], "application/json")



class ResolutionTests(unittest.TestCase):
    def test_resolution_grid(self):
        from datetime import datetime, timedelta, timezone
        from entsoe_proxy_smoke_test import point_summary
        start = datetime(2024, 1, 15, tzinfo=timezone.utc)
        end = start + timedelta(days=1)
        for minutes in (15, 60):
            with self.subTest(minutes=minutes):
                points = [{"timestamp": (start + timedelta(minutes=i*minutes)).isoformat(),
                           "resolution": f"PT{minutes}M", "quantity": 1}
                          for i in range(1440//minutes)]
                self.assertTrue(point_summary(points, start, end, None)["grid_ok"])
                self.assertEqual(point_summary(points, start, end, None)["expected_point_count"], len(points))
                self.assertFalse(point_summary(points, start, end, 30)["grid_ok"])
                points[0]["resolution"] = "PT30M"
                self.assertFalse(point_summary(points, start, end, None)["grid_ok"])
                del points[0]["resolution"]
                self.assertFalse(point_summary(points, start, end, None)["grid_ok"])


if __name__ == "__main__":
    unittest.main()
