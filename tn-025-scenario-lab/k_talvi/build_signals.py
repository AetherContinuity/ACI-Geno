"""K-TALVI v0.3: laukaisijasignaalit L1–L4 (ennakkokirjaus v0.3 § 2).

L1 spot >= 200, L2 spot >= 300 (sarjan omat tuntihinnat), L3 Fingrid DS 336 >= 1
(vain ikkunassa haettu, kaikki 0; muualla 0 — rajaus), L4 Suomi nettotuoja
kaikilla 72 edellisellä tunnilla (ENTSO-E A11, vain aiemmin havaittu tieto).
Käyttö: python build_signals.py BASE_JSON NET_IMPORT_CSV OUTDIR
"""
import csv, json, sys
from datetime import datetime, timedelta
from pathlib import Path

base, flows, outdir = sys.argv[1:4]
rows = [r for r in json.load(open(base))["rows"] if r["mode"] == "D0_B_exit"]
times = [datetime.fromisoformat(r["timestamp"]) for r in rows]
spot = {t: r["spot"] for t, r in zip(times, rows)}
net = {datetime.fromisoformat(r["timestamp_utc"].replace("Z", "+00:00")): float(r["net_import_mw"]) for r in csv.DictReader(open(flows))}
sig = {
    "L1": {t: spot[t] >= 200 for t in times},
    "L2": {t: spot[t] >= 300 for t in times},
    "L3": {t: False for t in times},
    "L4": {t: all(net.get(t - timedelta(hours=k), -1) > 0 for k in range(1, 73)) for t in times},
}
Path(outdir).mkdir(parents=True, exist_ok=True)
summary = {}
for name, s in sig.items():
    with open(Path(outdir) / f"signal-{name}.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["timestamp_utc", "flag"])
        w.writerows((t.isoformat(), int(v)) for t, v in s.items())
    summary[name] = sum(s.values())
json.dump(summary, open(Path(outdir) / "signal-summary.json", "w"), indent=1)
print(summary)
