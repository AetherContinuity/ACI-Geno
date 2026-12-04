import csv
import json
import math
import sys
from datetime import datetime, timedelta
from pathlib import Path

def analyze(rows, limit):
    hours = energy = peak = streak = longest = 0.
    for row in rows:
        h = float(row["duration_h"])
        p = float(row["import_required_mw"])
        if not math.isfinite(p) or p < 0 or h != 1:
            raise ValueError("invalid hourly input")
        excess = max(0., p-limit) if limit is not None else 0.
        if excess > 1e-9:
            hours += h
            energy += excess*h
            peak = max(peak, excess)
            streak += h
            longest = max(longest, streak)
        else:
            streak = 0.
    return dict(limit_mw=limit, exceedance_hours=hours,
                longest_exceedance_h=longest, excess_mwh=energy,
                peak_excess_mw=peak)

def main():
    with Path(sys.argv[1]).open() as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 3*8784 or set(r["mode"] for r in rows) != {"A","B","C"}:
        raise ValueError("unexpected coverage")
    result = {}
    for mode in ("A","B","C"):
        group = [r for r in rows if r["mode"] == mode]
        times = [datetime.fromisoformat(r["timestamp_utc"]) for r in group]
        if len(times)!=8784 or any(b-a != timedelta(hours=1) for a,b in zip(times,times[1:])):
            raise ValueError("noncontiguous year")
        result[mode] = [analyze(group, limit) for limit in (None,150,125,100,75,50,0)]
    report = dict(cases=result, notes="Diagnostic only: fixed dispatch, hypothetical common boundary and import limits; excess is required adjustment, not predicted outage or physical unserved energy.")
    Path(sys.argv[2]).write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))

if __name__ == "__main__":
    main()
