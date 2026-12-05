"""S2 baseline adapter; deliberately delegates to unchanged S1."""
from pathlib import Path
import sys

def run_reference(repo_root: Path, manifest: Path) -> dict:
    root = Path(repo_root).resolve()
    model = root / "tn-025-scenario-lab" / "malli"
    if not (model / "run_s1_manifest.py").is_file():
        raise ValueError("Expected ACI-Geno repository root")
    sys.path.insert(0, str(model))
    try:
        from run_s1_manifest import execute_manifest
        result = execute_manifest(root, manifest)
    finally:
        sys.path.remove(str(model))
    return {"engine": "S2-reference-adapter", "independent_dispatch": False,
            "reference": result}
