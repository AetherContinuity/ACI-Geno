"""Execute an S1 annual experiment from its versioned JSON manifest."""
from __future__ import annotations

import argparse
import csv
import json
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from core.types import HourlyInput, TimeStep
from demand.temperature_demand import calibrate_demand, calculate_demand
from experiment_manifest import validate_manifest
from s1_annual import run_annual_s1


def _read_hourly_inputs(path: Path, year: int = 2024) -> list[HourlyInput]:
    rows: list[HourlyInput] = []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != ["aika_utc", "lampotila_c"]:
            raise ValueError(f"Unexpected FMI CSV columns: {reader.fieldnames!r}")
        for line_number, row in enumerate(reader, start=2):
            stamp = datetime.fromisoformat(row["aika_utc"].replace("Z", "+00:00"))
            if stamp.tzinfo is None or stamp.utcoffset() != timezone.utc.utcoffset(stamp):
                raise ValueError(f"FMI timestamp must be UTC at CSV line {line_number}")
            rows.append(HourlyInput(
                step=TimeStep(start_utc=stamp, duration_h=1.0),
                temperature_c=float(row["lampotila_c"]),
                electricity_price_eur_mwh=None,
            ))
    expected = datetime(year, 1, 1, tzinfo=timezone.utc)
    end = datetime(year+1, 1, 1, tzinfo=timezone.utc)
    count = int((end-expected).total_seconds()/3600)
    if len(rows) != count:
        raise ValueError(f"Expected {count} hourly inputs, got {len(rows)}")
    for index, row in enumerate(rows):
        if row.step.start_utc != expected:
            raise ValueError(f"Non-contiguous or unexpected timestamp at row {index}: {row.step.start_utc}")
        expected = expected + timedelta(hours=1)
    if expected != end:
        raise ValueError(f"FMI data does not cover the full {year} UTC calendar year")
    return rows


def execute_manifest(repo_root: Path, manifest_path: Path) -> dict[str, Any]:
    repo_root = Path(repo_root).resolve()
    manifest_path = Path(manifest_path)
    if not manifest_path.is_absolute():
        manifest_path = repo_root / manifest_path
    manifest_path = manifest_path.resolve()

    integrity = validate_manifest(repo_root, manifest_path)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    scenario = manifest["scenario"]
    calibration_spec = manifest["demand_calibration"]

    if scenario["opening_storage_mwhth"] != 0:
        raise ValueError("Current S1 annual adapter only supports an explicit zero opening storage state")
    charge_surplus = scenario.get("charge_surplus_from_haapaniemi", False)
    if not isinstance(charge_surplus, bool):
        raise ValueError("scenario.charge_surplus_from_haapaniemi must be boolean")

    data_entry = manifest["data"][0]
    inputs = _read_hourly_inputs(repo_root / data_entry["path"])
    calibration = calibrate_demand(
        inputs,
        heat_annual_mwh=calibration_spec["heat_annual_mwh"],
        heat_base_mw=calibration_spec["heat_base_mw"],
        electricity_annual_mwh=calibration_spec["electricity_annual_mwh"],
        electricity_temperature_share=calibration_spec["electricity_temperature_share"],
        balance_temperature_c=calibration_spec["balance_temperature_c"],
    )
    points = calculate_demand(inputs, calibration)
    summary = run_annual_s1(
        points,
        charge_surplus_from_haapaniemi=charge_surplus,
        haapaniemi_offer_mwth=scenario["haapaniemi_offer_mwth"],
        heat_centres_offer_mwth=scenario["heat_centres_offer_mwth"],
        storage_charge_power_mwth=scenario.get("storage_charge_power_mwth"),
        storage_charge_energy_limit_mwhth=scenario.get("storage_charge_energy_limit_mwhth"),
        storage_charge_allowed_hours_local=scenario.get("storage_charge_allowed_hours_local"),
        haapaniemi_surplus_available_mwth=scenario.get("haapaniemi_surplus_available_mwth"),
        storage_energy_capacity_mwhth=scenario.get("storage_energy_capacity_mwhth"),
        storage_discharge_power_mwth=scenario.get("storage_discharge_power_mwth"),
        storage_standing_loss_per_h=scenario.get("storage_standing_loss_per_h"),
    ).to_dict()

    expected = manifest["reference_result"]["metrics"]
    tolerance = manifest["reference_result"]["comparison_tolerance_absolute"]
    if isinstance(tolerance, bool) or not isinstance(tolerance, (int, float)) or tolerance < 0:
        raise ValueError("reference_result.comparison_tolerance_absolute must be non-negative")
    actual_map = {
        "interval_count": summary["interval_count"],
        "annual_heat_demand_mwhth": summary["annual_heat_demand_mwhth"],
        "peak_demand_mwth": summary["peak_demand_mwth"],
        "haapaniemi_heat_mwhth": summary["haapaniemi_heat_mwhth"],
        "heat_centres_heat_mwhth": summary["heat_centres_heat_mwhth"],
        "heat_centres_active_hours": summary["heat_centres_active_hours"],
        "heat_centres_peak_mwth": summary["heat_centres_peak_mwth"],
        "unmet_heat_mwhth": summary["unmet_heat_mwhth"],
        "unmet_heat_hours": summary["unmet_heat_hours"],
        "peak_unmet_mwth": summary["peak_unmet_mwth"],
        "storage_charge_mwhth": summary["storage_charge_mwhth"],
        "storage_charge_hours": summary["storage_charge_hours"],
        "storage_charge_peak_mwth": summary["storage_charge_peak_mwth"],
        "storage_discharge_mwhth": summary["storage_discharge_mwhth"],
        "storage_discharge_hours": summary["storage_discharge_hours"],
        "storage_max_soc_mwhth": summary["storage_max_soc_mwhth"],
        "opening_storage_mwhth": 0.0,
        "final_storage_mwhth": summary["storage_final_soc_mwhth"],
    }
    integer_metrics = {"interval_count", "heat_centres_active_hours"}
    mismatches = {}
    for key, expected_value in expected.items():
        if key not in actual_map:
            raise ValueError(f"No calculated metric mapped for reference field {key!r}")
        actual_value = actual_map[key]
        if key in integer_metrics:
            matches = actual_value == expected_value
        else:
            matches = math.isclose(float(actual_value), float(expected_value), rel_tol=0.0, abs_tol=float(tolerance))
        if not matches:
            mismatches[key] = {"expected": expected_value, "actual": actual_value}

    result = {
        "experiment_id": manifest["experiment_id"],
        "status": "reproduced" if not mismatches else "reference_mismatch",
        "manifest_integrity": integrity,
        "input_rows": len(inputs),
        "calibration": {
            "heat_annual_mwh": calibration.heat_annual_mwh_target,
            "heat_base_mw": calibration.heat_base_mwth,
            "heat_coefficient_mwth_per_c": calibration.heat_coefficient_mwth_per_c,
            "degree_hours_sum_c_h": calibration.degree_hours_sum_c_h,
        },
        "metrics": actual_map,
        "reference_comparison": {
            "tolerance_absolute": tolerance,
            "matched": not mismatches,
            "mismatches": mismatches,
        },
        "annual_summary": summary,
    }
    if mismatches:
        raise RuntimeError(json.dumps(result, ensure_ascii=False, indent=2))
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("tn-025-scenario-lab/experiments/S1-2024-baseline.json"),
    )
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args(argv)
    try:
        result = execute_manifest(args.repo_root, args.manifest)
    except Exception as exc:
        print(f"MANIFEST_RUN_FAILED: {type(exc).__name__}: {exc}")
        return 1
    rendered = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)
    if args.output is not None:
        output = args.output if args.output.is_absolute() else args.repo_root / args.output
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(rendered + "\\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
