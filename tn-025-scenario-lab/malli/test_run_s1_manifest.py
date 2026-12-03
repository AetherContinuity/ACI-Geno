"""Manifest-driven S1 baseline replay tests."""
from __future__ import annotations

import unittest
from pathlib import Path

from run_s1_manifest import execute_manifest


REPO_ROOT = Path(__file__).resolve().parents[2]
BASELINE_MANIFEST = REPO_ROOT / "tn-025-scenario-lab/experiments/S1-2024-baseline.json"
STORAGE_MANIFEST = REPO_ROOT / "tn-025-scenario-lab/experiments/S1-2024-heat-centres-50mw-storage.json"


class ManifestDrivenS1Tests(unittest.TestCase):
    def test_manifest_drives_full_year_baseline_and_matches_reference(self) -> None:
        result = execute_manifest(REPO_ROOT, BASELINE_MANIFEST)
        self.assertEqual(result["status"], "reproduced")
        self.assertEqual(result["input_rows"], 8784)
        self.assertTrue(result["manifest_integrity"]["verified_git_blob_ids"])
        self.assertTrue(result["reference_comparison"]["matched"])
        self.assertEqual(result["metrics"]["unmet_heat_mwhth"], 0.0)
        self.assertEqual(result["metrics"]["storage_charge_mwhth"], 0.0)

    def test_manifest_drives_50mw_storage_sensitivity(self) -> None:
        result = execute_manifest(REPO_ROOT, STORAGE_MANIFEST)
        self.assertEqual(result["status"], "reproduced")
        self.assertTrue(result["reference_comparison"]["matched"])
        self.assertAlmostEqual(result["metrics"]["unmet_heat_mwhth"], 341.362, places=3)
        self.assertEqual(result["metrics"]["unmet_heat_hours"], 19)
        self.assertAlmostEqual(result["metrics"]["storage_charge_mwhth"], 1103.189, places=3)
        self.assertAlmostEqual(result["metrics"]["storage_discharge_mwhth"], 303.189, places=3)
        self.assertAlmostEqual(result["metrics"]["storage_final_soc_mwhth"], 800.0, places=6)


if __name__ == "__main__":
    unittest.main()
