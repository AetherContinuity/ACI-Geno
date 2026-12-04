"""Validate a TN-025 experiment manifest and its pinned Git blob references.

This validator uses only the Python standard library. Git blob IDs are computed
as SHA-1("blob " + byte_length + NUL + file_bytes), matching Git object IDs.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any


_HASH_RE = re.compile(r"^[0-9a-f]{40}$")
_EVIDENCE_CLASSES = {"O", "S", "A", "?", "C"}
_REQUIRED_TOP_LEVEL = {
    "schema_version",
    "experiment_id",
    "title",
    "status",
    "question",
    "hypothesis",
    "falsifier",
    "repository",
    "data",
    "model",
    "scenario",
    "reference_result",
    "limitations",
}


def git_blob_sha1(content: bytes) -> str:
    """Return the SHA-1 object ID Git assigns to a blob."""
    header = f"blob {len(content)}".encode("ascii") + b"\0"
    return hashlib.sha1(header + content).hexdigest()


def _repo_file(repo_root: Path, relative_path: str) -> Path:
    candidate = Path(relative_path)
    if candidate.is_absolute() or ".." in candidate.parts:
        raise ValueError(f"Unsafe repository-relative path: {relative_path!r}")
    resolved_root = repo_root.resolve()
    resolved = (resolved_root / candidate).resolve()
    if resolved_root not in resolved.parents and resolved != resolved_root:
        raise ValueError(f"Path escapes repository root: {relative_path!r}")
    return resolved


def validate_manifest(
    repo_root: Path,
    manifest_path: Path,
) -> dict[str, Any]:
    """Validate manifest structure and verify every pinned input/model blob."""
    repo_root = Path(repo_root).resolve()
    manifest_path = Path(manifest_path)
    if not manifest_path.is_absolute():
        manifest_path = repo_root / manifest_path
    manifest_path = manifest_path.resolve()

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read manifest: {exc}") from exc

    if not isinstance(manifest, dict):
        raise ValueError("Manifest root must be a JSON object")
    missing = sorted(_REQUIRED_TOP_LEVEL - manifest.keys())
    if missing:
        raise ValueError(f"Missing top-level fields: {', '.join(missing)}")
    if manifest["schema_version"] != "0.1":
        raise ValueError("Unsupported manifest schema_version")
    if manifest["status"] not in {
        "planned",
        "executed",
        "historical_reference_not_reexecuted",
        "validated",
    }:
        raise ValueError("Unsupported experiment status")

    repository = manifest["repository"]
    if not isinstance(repository, dict) or not _HASH_RE.fullmatch(
        str(repository.get("code_commit", ""))
    ):
        raise ValueError("repository.code_commit must be a 40-character Git SHA")

    data = manifest["data"]
    model = manifest["model"]
    if not isinstance(data, list) or not data:
        raise ValueError("data must be a non-empty list")
    if not isinstance(model, dict) or not isinstance(model.get("files"), list) or not model["files"]:
        raise ValueError("model.files must be a non-empty list")

    pinned_files: list[tuple[str, str]] = []
    for item in data:
        if not isinstance(item, dict):
            raise ValueError("Each data entry must be an object")
        pinned_files.append((item.get("path", ""), item.get("git_blob_sha", "")))
        if not isinstance(item.get("record_count"), int) or item["record_count"] <= 0:
            raise ValueError(f"Invalid record_count for {item.get('path')!r}")

    for item in model["files"]:
        if not isinstance(item, dict):
            raise ValueError("Each model file entry must be an object")
        pinned_files.append((item.get("path", ""), item.get("git_blob_sha", "")))

    seen: set[str] = set()
    for relative_path, expected_sha in pinned_files:
        if not relative_path or relative_path in seen:
            raise ValueError(f"Missing or duplicate pinned path: {relative_path!r}")
        seen.add(relative_path)
        if not _HASH_RE.fullmatch(str(expected_sha)):
            raise ValueError(f"Invalid Git blob SHA for {relative_path!r}")
        path = _repo_file(repo_root, relative_path)
        if not path.is_file():
            raise ValueError(f"Pinned file does not exist: {relative_path}")
        actual_sha = git_blob_sha1(path.read_bytes())
        if actual_sha != expected_sha:
            raise ValueError(
                f"Git blob mismatch for {relative_path}: "
                f"expected {expected_sha}, got {actual_sha}"
            )

    scenario = manifest["scenario"]
    if not isinstance(scenario, dict):
        raise ValueError("scenario must be an object")
    opening_soc = scenario.get("opening_storage_mwhth")
    if isinstance(opening_soc, bool) or not isinstance(opening_soc, (int, float)) or opening_soc < 0:
        raise ValueError("scenario.opening_storage_mwhth must be non-negative")
    assumptions = scenario.get("assumptions")
    if not isinstance(assumptions, list):
        raise ValueError("scenario.assumptions must be a list")
    for assumption in assumptions:
        if not isinstance(assumption, dict):
            raise ValueError("Each assumption must be an object")
        if assumption.get("evidence_class") not in _EVIDENCE_CLASSES:
            raise ValueError(f"Invalid evidence class in assumption {assumption.get('id')!r}")

    return {
        "experiment_id": manifest["experiment_id"],
        "status": manifest["status"],
        "pinned_file_count": len(pinned_files),
        "data_record_count": sum(item["record_count"] for item in data),
        "verified_git_blob_ids": True,
    }


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    manifest = root / "tn-025-scenario-lab/experiments/S1-2024-baseline.json"
    result = validate_manifest(root, manifest)
    print(json.dumps(result, indent=2))
