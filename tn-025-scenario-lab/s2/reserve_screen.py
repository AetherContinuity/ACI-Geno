"""Ex-post independent hourly headroom screen, NOT chronological activation or bids."""
import json,glob
from pathlib import Path
from datetime import datetime
def ts(s): return datetime.fromisoformat(s.replace("Z","+00:00"))
market={}
for f in Path("tn-025-scenario-lab/evidence/derived/fingrid-mfrr-energy-2024").glob("part-*.json"):
    for r in json.loads(f.read_text()):
        t=ts(r["start_time"])
        assert t not in market
        market[t]=r
assert len(market)==8784
rows=[]
for f in glob.glob("tech/**/observed-*.json",recursive=True):
    for c in json.loads(Path(f).read_text()):
        s=c["summary"]
        if not s["capacity_mwh"]: continue
        for policy in ("commercial","protected","combined"):
            total=dict(up_headroom_mwh=0,down_headroom_mwh=0,up_market_overlap_mwh=0,down_market_overlap_mwh=0,matched_hours=0,missing_hours=0)
            prev=0
            for r in c["ledger"][:8784]:
                t=ts(r["timestamp"]); m=market.get(t)
                floor=0 if policy=="commercial" else s["capacity_mwh"] if policy=="protected" else r["reserve_target_mwh"]
                # Conservative stock: minimum of opening and closing; no additional fuel credit.
                fuel=max(0,min(prev,r["ch4"])-floor)*.502
                prev=r["ch4"]
                if not m or m["status"]!="observed":
                    total["missing_hours"]+=1
                    continue
                total["matched_hours"]+=1
                # Nameplate headroom only; no ramp/start/heat/commitment feasibility claim.
                up=min(max(0,(s["engine_units"]-s["unavailable_engines"])*18.434-r["engine_mwh"]),fuel)
                # Additional electrolyser load limited by grid import headroom.
                down=min(max(0,s["electrolyser_capacity_mw"]-r["ptx"]),max(0,r["import_limit_mw"]-r["import_mwh"]))
                if policy=="protected": up=down=0
                total["up_headroom_mwh"]+=up
                total["down_headroom_mwh"]+=down
                total["up_market_overlap_mwh"]+=min(up,m["dataset_34_up_regulation_mwh_per_h"])
                total["down_market_overlap_mwh"]+=min(down,-m["dataset_33_down_regulation_mwh_per_h"])
            row=dict(technology=s["technology"],electrolyser=s["electrolyser_capacity_mw"],outage=s["unavailable_engines"],policy=policy,**total)
            assert total["matched_hours"]+total["missing_hours"]==8784
            rows.append(row)
            print("RESERVE_RESULT "+json.dumps(row))
assert len(rows)==54
Path("reserve-screen.json").write_text(json.dumps({"limitations":["Independent hourly upper bounds; no sequential activation, actual awards, prices or revenue","No ramp, heat, H2 buffer or reactor feasibility; down headroom approximate","2024 local-year data aligned to UTC model; unmatched excluded","Protected policy no commercial bids"],"rows":rows},indent=2))
