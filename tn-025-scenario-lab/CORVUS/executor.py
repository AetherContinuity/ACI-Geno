"""Execute approved registered read-only handlers; journal outcomes as JSONL."""
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
import json
import hashlib

@dataclass(frozen=True)
class Handler:
    capability: str
    source: str
    cost: int
    acquire: object
    validate: object

def execute(tasks, handlers, approved, budget, directory):
    if type(budget) is not int or budget < 0:
        raise ValueError("invalid budget")
    directory=Path(directory)
    directory.mkdir(parents=True,exist_ok=True)
    approved=set(approved)
    seen=set()
    results=[]
    for task in tasks:
        cid=task["capability"]
        h=handlers.get(cid)
        if (cid in seen or cid not in approved or h is None or
            h.capability != cid or h.source != task["source"] or
            type(h.cost) is not int or h.cost<=0 or h.cost>budget or
            h.cost!=task["cost"] or task["status"]!="proposed"):
            continue
        seen.add(cid)
        budget-=h.cost
        record=dict(capability=cid,source=h.source,cost=h.cost,
                    started_at=datetime.now(timezone.utc).isoformat())
        try:
            raw=h.acquire()
            if not isinstance(raw,bytes):
                raise ValueError("handler must return bytes")
            digest=hashlib.sha256(raw).hexdigest()
            (directory/(digest+".raw")).write_bytes(raw)
            record["raw_sha256"]=digest
            record["response_bytes"]=len(raw)
            derived=h.validate(raw)
            json.dumps(derived,allow_nan=False)
            record.update(status="validated",derived=derived)
        except Exception as exc:
            record.update(status="failed",error_type=type(exc).__name__)
        record["finished_at"]=datetime.now(timezone.utc).isoformat()
        with (directory/"journal.jsonl").open("a",encoding="utf-8") as f:
            f.write(json.dumps(record,allow_nan=False)+"\n")
        results.append(record)
    return dict(results=results,remaining_budget=budget)
