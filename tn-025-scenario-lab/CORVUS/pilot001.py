import json
import hashlib
from pathlib import Path
from math import isfinite
ROOT=Path(__file__).resolve().parents[1]
def main():
    sources={}
    for name in ("S1-adaptive-2024-result","S1-structure-stress-2035-result"):
        raw=(ROOT/"experiments"/(name+".json")).read_bytes()
        sources[name]=(json.loads(raw),hashlib.sha256(raw).hexdigest())
    a=sources["S1-adaptive-2024-result"][0]
    b=sources["S1-structure-stress-2035-result"][0]
    cases=b["cases"]
    ref=cases["reference-336h-0MW"]["excess_mwh"]
    exit=cases["exit-336h-0MW"]["excess_mwh"]
    smr={str(n):cases[f"smr{n}-336h-0MW"]["excess_mwh"] for n in (50,100,150)}
    assert all(isfinite(x) and x>=0 for x in [ref,exit,*smr.values()])
    assert all(cases[k]["unmet"]==0 for k in cases if k.endswith("336h-0MW"))
    report=dict(mission="kuopio-001",kind="simulated",basis_year=2024,
        sources={k:{"sha256":v[1],"provenance":v[0].get("provenance")} for k,v in sources.items()},
        annual_cost_delta_eur=a["cases"]["50"]["cost"]-a["cases"]["150"]["cost"],
        stress_residual_mwh=dict(reference=ref,exit=exit,smr=smr,delta=exit-ref),
        missing=["verified local grid boundary","actual fuel stock","actual plant availability",
                 "hydrology observations","institutional evidence","satellite pixel evidence"],
        limitations=["hypothetical import limits","not measured outage","2024 inputs, 2035 structural counterfactual",
                     "weather and price not independently revalidated in this mission"])
    print(json.dumps(report,indent=2,allow_nan=False))
if __name__=="__main__": main()
