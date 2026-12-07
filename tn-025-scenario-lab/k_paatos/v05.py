"""K-PÄÄTÖS v0.5 (poikkeama 4): mittari 2 kahdella ajosäännöllä rinnakkain.

v0.4 = kiinteä lämpöjärjestys (moottorit hakekattilan jälkeen, sähkökattila ennen varakattiloita).
v0.5 = moottorit polttoainetunneilla sähkön takia, lämpö syrjäyttää vain ei-CHP-yksiköitä, sähkökattila viimeisenä.
Mittari 1 ja mittari 3 ennallaan (k-paatos-v0.4.json).

Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/v05.py --out k_paatos/tulokset
"""
import argparse
import json
from pathlib import Path

import run_k_paatos as k

LAB = Path(__file__).resolve().parents[1]


def m2_verdict(res, rule):
    """H2 mittarilla 2: paras = pienin tuontihuippu tilassa; tasapelit jaetaan."""
    best = {}
    for w, states in res.items():
        for sk, strat in states.items():
            if sk.startswith("_"):
                continue
            vals = {p: (r["m2_import_peak_mw"] if rule == "v04" else r["m2_v05"]["import_peak_mw"])
                    for p, r in strat.items() if r.get("available", True)}
            m = min(vals.values())
            best[w + "/" + sk] = sorted(p for p, v in vals.items() if abs(v - m) < 0.05)
    winners = [tuple(b) for b in best.values()]
    single = {b[0] for b in winners if len(b) == 1}
    dominant = winners[0] if len(set(winners)) == 1 else None
    counts = {}
    for b in winners:
        counts["+".join(b)] = counts.get("+".join(b), 0) + 1
    return dict(states=len(best), best_counts=counts, dominant=list(dominant) if dominant else None,
                h2_verdict="kumoutuu" if dominant else "vahvistuu" if len(set(winners)) > 1 else "ratkaisematon",
                single_winners=sorted(single))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    reg = k.Registry()
    cal, _ = k.read_weather(LAB.parent / "tieto/syotteet/kuopio-savilahti-fmi-2024.csv")
    win, _ = k.read_weather(LAB / "tieto/syotteet/kuopio-savilahti-fmi-talvi-2025-26.csv")
    base = k.peak_matched_base(reg, cal)
    p24, _ = k.demand_series(reg, cal, cal, base)
    p25, _ = k.demand_series(reg, cal, win, base)
    res = k.run(reg, {"2024": p24, "talvi-2025-26": p25}, k.STRATEGIES_V04)
    orig = {v: key for key, v in k.ORIGINAL_V04.items()}
    sub = {w: {sk: ({orig[p]: r for p, r in st.items() if p in orig} if not sk.startswith("_") else st)
               for sk, st in states.items()} for w, states in res.items()}
    out = dict(experiment="K-PÄÄTÖS v0.5 mittari 2",
               preregistration=["K-PAATOS-ennakkokirjaus-v0.1.md", "K-PAATOS-poikkeama-3.md", "K-PAATOS-poikkeama-4.md"],
               m2=res, verdicts={rule: {"laajennettu": m2_verdict(res, rule), "v03_joukko": m2_verdict(sub, rule)}
                                 for rule in ("v04", "v05")},
               parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / "k-paatos-v0.5-m2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out["verdicts"], ensure_ascii=False, indent=1))
    print(out["parameter_snapshot"]["sha256"])


if __name__ == "__main__":
    main()
