"""Deterministic observation proposals; never executes network requests."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Capability:
    id: str
    evidence_key: tuple
    source: str
    priority: int
    cost: int
    def __post_init__(self):
        if not self.id or not self.source or len(self.evidence_key)!=4:
            raise ValueError("invalid capability")
        if type(self.cost) is not int or self.cost<=0 or type(self.priority) is not int or self.priority<0:
            raise ValueError("invalid budget or priority")

def plan(picture, capabilities, budget, *, pending=(), enabled_sources=()):
    if type(budget) is not int or budget<0:
        raise ValueError("invalid budget")
    missing=set(picture["missing"])
    pending=set(pending)
    enabled=set(enabled_sources)
    capabilities=tuple(capabilities)
    if len({c.id for c in capabilities})!=len(capabilities):
        raise ValueError("duplicate capability")
    tasks=[]
    for c in sorted(capabilities,key=lambda c:(-c.priority,c.cost,c.id)):
        if c.source not in enabled or c.id in pending or c.evidence_key not in missing or c.cost>budget:
            continue
        tasks.append(dict(capability=c.id,source=c.source,evidence_key=c.evidence_key,
                          reason="missing_current_evidence",cost=c.cost,status="proposed"))
        budget-=c.cost
        missing.remove(c.evidence_key)
    return dict(tasks=tuple(tasks),remaining_budget=budget,unplanned=tuple(sorted(missing)))
