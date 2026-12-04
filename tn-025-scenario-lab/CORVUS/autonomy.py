"""Finite observation cycles; caller supplies trusted handlers and evidence adapters."""
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4
from situation import situation
from learning import learned_plan
from executor import execute
from registry import ingest, experience

def cycle(directory, observations, expected, capabilities, handlers, approved,
          enabled_sources, budget, derive):
    root=Path(directory)
    root.mkdir(parents=True,exist_ok=True)
    db=root/"experience.sqlite"
    ingest(db,"initialization",[])
    now=datetime.now(timezone.utc)
    observations=tuple(observations)
    before=situation(observations,now,expected)
    proposal=learned_plan(before,capabilities,experience(db,now),budget,
                          enabled_sources=enabled_sources)
    run_id=uuid4().hex
    result=execute(proposal["tasks"],handlers,approved,budget,root/run_id)
    ingest(db,run_id,result["results"])
    additions=[]
    for record in result["results"]:
        if record["status"]=="validated":
            additions.extend(derive(record))
    after=situation(observations+tuple(additions),datetime.now(timezone.utc),expected)
    return dict(run_id=run_id,before=before,after=after,proposal=proposal,
                result=result,observations=observations+tuple(additions))

def mission(directory, observations, expected, capabilities, handlers, approved,
            enabled_sources, budget, max_cycles, derive):
    if type(max_cycles) is not int or not 1<=max_cycles<=10:
        raise ValueError("invalid cycle bound")
    if type(budget) is not int or budget<0:
        raise ValueError("invalid budget")
    reports=[]
    for _ in range(max_cycles):
        if budget==0: break
        r=cycle(directory,observations,expected,capabilities,handlers,approved,
                enabled_sources,budget,derive)
        reports.append(r)
        observations=r["observations"]
        budget=r["result"]["remaining_budget"]
        if not r["result"]["results"] or not r["after"]["missing"]:
            break
        # Fail closed rather than retry failed acquisitions automatically.
        if any(x["status"]=="failed" for x in r["result"]["results"]): break
    return dict(cycles=reports,remaining_budget=budget,observations=observations)
