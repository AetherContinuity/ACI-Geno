import json,glob
from math import fsum
from pathlib import Path
rows=[]
for f in glob.glob("ptx/**/observed-*.json",recursive=True):
    cases=json.loads(Path(f).read_text())
    b=next(c for c in cases if not c["summary"]["capacity_mwh"])
    for c in cases:
        s=c["summary"]
        if s["capacity_mwh"]!=15000 or (s["electrolyser_capacity_mw"],s["methanation_kg_h"]) not in [(10,500),(20,1000),(30,1000)]: continue
        a,z=c["ledger"],b["ledger"]
        assert len(a)==len(z)==17544
        assert all(x["timestamp"]==y["timestamp"] and x["spot"]==y["spot"] for x,y in zip(a,z))
        sources=sorted({k for x in a+z for field in ("heat_by_source","heat_charge_by_source") for k in x[field]})
        def heat(x,k): return x["heat_by_source"].get(k,0)+x["heat_charge_by_source"].get(k,0)
        row=dict(electrolyser=s["electrolyser_capacity_mw"],methanation=s["methanation_kg_h"],outage=s["unavailable_engines"],heat_delta_mwh={k:fsum(heat(x,k)-heat(y,k) for x,y in zip(a,z)) for k in sources},hp_e_loss_mwh=fsum(x["hp_e_loss"]-y["hp_e_loss"] for x,y in zip(a,z)),hp_q_loss_mwh=fsum(x["hp_q_loss"]-y["hp_q_loss"] for x,y in zip(a,z)),terminal_heat_delta=a[-1]["thermal"]-z[-1]["thermal"],external_co2_kg=s["external_co2"],unmet_heat=s["unmet_heat"])
        rows.append(row)
        print("HEAT_RESULT "+json.dumps(row))
assert len(rows)==6
Path("heat-results.json").write_text(json.dumps(rows,indent=2))
