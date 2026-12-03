"""Tests for the TN-025 experiment-manifest validator."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from experiment_manifest import git_blob_sha1, validate_manifest


REPO_ROOT = Path(__file__).resolve().parents[2]
MANIFEST = REPO_ROOT / "tn-025-scenario-lab/experiments/S1-2024-baseline.json"


class ExperimentManifestTests(unittest.TestCase):
    def test_s1_baseline_manifest_and_pinned_blobs_validate(self) -> None:
        result = validate_manifest(REPO_ROOT, MANIFEST)
        self.assertEqual(
            result["experiment_id"],
            "TN025-S1-KUOPIO-2024-BASELINE-NO-CHARGE",
        )
        self.assertEqual(result["pinned_file_count"], 6)
        self.assertEqual(result["data_record_count"], 8784)
        self.assertTrue(result["verified_git_blob_ids"])

    def test_git_blob_sha1_matches_git_object_format(self) -> None:
        self.assertEqual(
            git_blob_sha1(b"hello\n"),
            "ce013625030ba8dba906f756967f9e9ca394464a",
        )

    def test_manifest_rejects_modified_pinned_file(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            data_file = root / "input.csv"
            data_file.write_text("changed\n", encoding="utf-8")
            model_file = root / "model.py"
            model_file.write_text("model\\n", encoding="utf-8")
            manifest = {
                "schema_version": "0.1",
                "experiment_id": "TEST",
                "title": "test",
                "status": "planned",
                "question": "q",
                "hypothesis": "h",
                "falsifier": "f",
                "repository": {"name": "test/repo", "code_commit": "a" * 40},
                "data": [{
                    "id": "D1",
                    "path": "input.csv",
                    "git_blob_sha": git_blob_sha1(b"original\n"),
                    "format": "text",
                    "coverage": "test",
                    "record_count": 1,
                    "role": "test input",
                }],
                "model": {
                    "entrypoint": "test",
                    "files": [{
                        "path": "input.csv",
                        "git_blob_sha": git_blob_sha1(b"original\n"),
                    }],
                },
                "scenario": {
                    "id": "test",
                    "time_step": "1h",
                    "opening_storage_mwhth": 0,
                    "haapaniemi_offer_mwth": 1,
                    "heat_centres_offer_mwth": 1,
                    "charge_surplus_from_haapaniemi": False,
                    "assumptions": [],
                },
                "reference_result": {
                    "source_report": "test",
                    "historical_ci_run": "test",
                    "reproduction_status": "not run",
                    "metrics": {},
                },
                "limitations": [],
            }
            manifest_path = root / "manifest.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Git blob mismatch"):
                validate_manifest(root, manifest_path)

    def test_manifest_rejects_path_traversal(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            with self.assertRaisesRegex(ValueError, "Unsafe repository-relative path"):
                from experiment_manifest import _repo_file
                _repo_file(root, "../outside.txt")


if __name__ == "__main__":
    unittest.main()
