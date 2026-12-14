"""K-PÄÄTÖS poikkeama 13: kapasiteettisitoumuksen tasapainomaksu (HE 354/2026 vp, 20 e §).

Lukee arvausskenaarion tulokset; ei simuloi. Ajetaan vasta, kun K-PAATOS-poikkeama-13.md on yhdistetty.

Käyttö (tn-025-scenario-lab-hakemistosta):
  python3 k_paatos/v14.py --out k_paatos/tulokset
"""
import argparse
import json
from pathlib import Path

import m1 as m13
import run_k_paatos as k

LAB = Path(__file__).resolve().parents[1]
P_KW = {"P1a": 70_000.0, "P6c": 3 * 18_434.0}
X_EUR_KW = (25.0, 50.0, 100.0)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    reg = k.Registry()
    cal, _ = k.read_weather(LAB.parent / "tieto/syotteet/kuopio-savilahti-fmi-2024.csv")
    pts, _ = k.demand_series(reg, cal, cal, k.peak_matched_base(reg, cal))
    demand = sum(h for _, h, _ in pts)
    ann = m13.annuity(reg, reg.get("hp2_life_extension_years"))
    arv = json.loads((LAB / "k_paatos/tulokset/k-paatos-arvaus.json").read_text(encoding="utf-8"))
    out = {}
    for year, states in arv["m1"]["perus"].items():
        for sk, strat in states.items():
            row = {}
            for s, pkw in P_KW.items():
                if s not in strat:
                    continue
                vals = []
                for i in (0, 1):
                    alts = [strat[p]["A_eur_mwh"][i] for p in strat if p != s and not strat[p]["missing"]]
                    if not alts:  # Mustakorpi-tilat: arvausskenaariossa ei täydellisiä vertailukohtia
                        vals.append(None)
                        continue
                    best = min(alts)
                    b = (strat[s]["A_eur_mwh"][i] - best) * demand / pkw
                    vals.append(round(b, 1))
                row[s] = dict(B_eur_kw_y=vals, osasumma=bool(strat[s]["missing"]), puuttuu=strat[s]["missing"])
            if "P1a" in row:
                row["P1a_lisapaaoma_meur"] = {
                    str(int(x)): [round((x * P_KW["P1a"] - max(0.0, b * P_KW["P1a"])) / ann / 1e6, 1)
                                  if b is not None else None for b in row["P1a"]["B_eur_kw_y"]] for x in X_EUR_KW}
            out.setdefault(year, {})[sk] = row
    res = dict(experiment="K-PÄÄTÖS poikkeama 13", classification="arvaus, ei lukittu tulos",
               preregistration=["K-PAATOS-poikkeama-13.md", "K-PAATOS-poikkeama-5.md"],
               unit="B €/kW/v [halpa, kallis]; lisäpääoma M€ [halpa, kallis]",
               demand_mwh=round(demand), annuity_factor=round(ann, 5), tulokset=out,
               parameter_snapshot=reg.snapshot())
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / "k-paatos-p13.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(res["parameter_snapshot"]["sha256"])


if __name__ == "__main__":
    main()
