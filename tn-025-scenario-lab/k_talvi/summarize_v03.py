"""K-TALVI v0.3: yhteenveto Actions-ajon tuloksista (T5, T6)."""
import csv, json, os
from pathlib import Path


def case(f, cap):
    c = [c for c in json.load(open(f)) if c["summary"]["capacity_mwh"] == cap][0]
    s, l = c["summary"], c["ledger"]
    assert s["hours"] == len(l) == 8784 and s["stress_start"] == "2026-01-17T00:00:00+00:00" and s["stress_unmet_mwh"] <= 1e-6
    return s, l


ps, pl = case("out-price.json", 50000)
_, ref = case("out-price.json", 0)
win = [i for i, r in enumerate(pl) if r["stress"]]
top = sorted(win, key=lambda i: -ref[i]["import_mwh"])[:100]


def metrics(s, l, name, signal=None):
    flags = set()
    if signal:
        with open(signal) as f:
            flags = {r["timestamp_utc"] for r in csv.DictReader(f) if r["flag"] == "1"}
    autumn = [r for r in l if "2025-10-01" <= r["timestamp"][:10] < "2026-01-17"]
    return dict(case=name, engine_window_mwh=round(sum(l[i]["engine_mwh"] for i in win)),
                engine_top100_mwh=round(sum(l[i]["engine_mwh"] for i in top)),
                stock_at_window_start=round(s["stress_opening_ch4"] or 0),
                engine_autumn_mwh=round(sum(r["engine_mwh"] for r in autumn)), engine_annual_mwh=round(s["engine_mwh"]),
                trigger_hours_year=len(flags), trigger_hours_window=sum(1 for i in win if l[i]["timestamp"] in flags))


rows = [metrics(ps, pl, "hinta")]
for L in ("L0", "L1", "L2", "L3", "L4"):
    s, l = case(f"out-{L}.json", 50000)
    rows.append(metrics(s, l, "varanto-" + L, None if L == "L0" else f"signals/signal-{L}.csv"))
p = rows[0]
r1 = next(r for r in rows if r["case"] == "varanto-L1"); r4 = next(r for r in rows if r["case"] == "varanto-L4")
ratio = r1["engine_window_mwh"] / p["engine_window_mwh"] if p["engine_window_mwh"] else None
t5 = dict(ratio=None if ratio is None else round(ratio, 3),
          verdict=None if ratio is None else "vahvistuu" if ratio >= 1 else "kumoutuu" if ratio < .8 else "ratkaisematon")
t6 = dict(reserve_L4_top100=r4["engine_top100_mwh"], price_top100=p["engine_top100_mwh"],
          verdict="vahvistuu" if r4["engine_top100_mwh"] > p["engine_top100_mwh"] else "kumoutuu")
out = dict(experiment="K-TALVI v0.3", preregistration="K-TALVI-ennakkokirjaus-v0.3.md", run_id=int(os.environ.get("GITHUB_RUN_ID", 0)),
           commit=os.environ.get("GITHUB_SHA"), signal_hours=json.load(open("signals/signal-summary.json")), rows=rows, t5=t5, t6=t6)
d = Path("tn-025-scenario-lab/k_talvi/tulokset"); d.mkdir(parents=True, exist_ok=True)
(d / "k-talvi-v0.3.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(json.dumps(out, ensure_ascii=False, indent=1))
