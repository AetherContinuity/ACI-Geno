import unittest

from proxy_test_report import build_report, derive_result_state, make_check, summarize_checks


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


if __name__ == "__main__":
    unittest.main()
