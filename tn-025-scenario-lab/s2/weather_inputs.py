"""S2 calendar-year weather reader."""
import csv
from datetime import datetime, timedelta, timezone
from pathlib import Path
from core.types import HourlyInput, TimeStep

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


