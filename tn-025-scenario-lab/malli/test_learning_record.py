"""Tests for the versioned TN-025 learning record."""
from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
LEARNING = ROOT / "tn-025-scenario-lab" / "learning"
RECORD_PATH = LEARNING / "TN025-S1-LEARN-001.json"
SCHEMA_PATH = LEARNING / "learning-record-schema-v0.1.json"


class LearningRecordTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.record = json.loads(RECORD_PATH.read_text(encoding="utf-8"))
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))

    def test_record_has_schema_version_and_required_fields(self) -> None:
        self.assertEqual(self.record["schema_version"], self.schema["properties"]["schema_version"]["const"])
        self.assertTrue(set(self.schema["required"]).issubset(self.record))

    def test_experiment_references_are_pinned(self) -> None:
        refs = self.record["experiment_refs"]
        self.assertEqual(len(refs), 2)
        for ref in refs:
            self.assertRegex(ref["manifest_git_blob_sha"], r"^[0-9a-f]{40}$")
            self.assertTrue(ref["workflow_run_url"].startswith("https://github.com/"))
            self.assertGreater(ref["result_artifact_id"], 0)

    def test_evidence_classes_are_explicit(self) -> None:
        allowed = {"O", "S", "A", "?", "C"}
        self.assertTrue(self.record["evidence"])
        for item in self.record["evidence"]:
            self.assertIn(item["kind"], allowed)
            self.assertTrue(item["statement"].strip())
            self.assertTrue(item["source"].strip())

    def test_observations_reference_known_experiments(self) -> None:
        known = {item["experiment_id"] for item in self.record["experiment_refs"]}
        self.assertTrue(self.record["observations"])
        for item in self.record["observations"]:
            self.assertIn(item["experiment_id"], known)
            self.assertIsInstance(item["value"], (int, float))
            self.assertTrue(item["unit"])

    def test_retained_model_is_not_reported_as_changed(self) -> None:
        decision = self.record["decision"]
        self.assertEqual(decision["type"], "retain_model")
        self.assertFalse(decision["model_changed"])

    def test_next_test_has_question_hypothesis_and_falsifier(self) -> None:
        next_test = self.record["next_test"]
        for key in ("question", "hypothesis", "falsifier"):
            self.assertTrue(next_test[key].strip())


if __name__ == "__main__":
    unittest.main()
