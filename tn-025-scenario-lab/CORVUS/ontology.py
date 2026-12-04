"""Directed dependency graph: reachability is not a quantified impact."""
from dataclasses import dataclass
from datetime import datetime
from collections import deque
from situation import utc_aware

@dataclass(frozen=True)
class Entity:
    id: str
    kind: str
    label: str
    def __post_init__(self):
        if not all(isinstance(x,str) and x.strip() for x in (self.id,self.kind,self.label)):
            raise ValueError("invalid entity")

@dataclass(frozen=True)
class Relation:
    upstream: str
    downstream: str
    predicate: str
    kind: str
    source: str
    valid_from: datetime
    known_at: datetime
    retrieved_at: datetime
    valid_until: datetime | None = None
    def __post_init__(self):
        for t in (self.valid_from,self.known_at,self.retrieved_at):
            utc_aware(t)
        if self.valid_until is not None:
            utc_aware(self.valid_until)
            if self.valid_until <= self.valid_from:
                raise ValueError("invalid validity")
        if self.known_at > self.retrieved_at:
            raise ValueError("invalid chronology")
        if self.kind not in ("observed","forecast","simulated","assumed"):
            raise ValueError("invalid evidence kind")
        if not all(isinstance(x,str) and x.strip() for x in (self.upstream,self.downstream,self.predicate,self.source)):
            raise ValueError("missing relation identity")

def dependencies(entities, relations, origin, as_of, *, kinds=("observed",)):
    """Return reachable entities and one shortest evidence path per entity.
    Edges point from dependency to dependent. No inference of outage or causation.
    """
    utc_aware(as_of)
    entities=tuple(entities)
    ids={e.id for e in entities}
    if len(ids)!=len(entities) or origin not in ids:
        raise ValueError("duplicate or unknown entity")
    adjacency={i:[] for i in ids}
    for r in relations:
        if r.upstream not in ids or r.downstream not in ids:
            raise ValueError("unknown relation endpoint")
        if (r.kind in kinds and r.predicate=="supports" and
            max(r.valid_from,r.known_at,r.retrieved_at)<=as_of and
            (r.valid_until is None or as_of<r.valid_until)):
            adjacency[r.upstream].append(r)
    paths={origin:()}
    queue=deque([origin])
    while queue:
        node=queue.popleft()
        for r in adjacency[node]:
            if r.downstream not in paths:
                paths[r.downstream]=paths[node]+(r,)
                queue.append(r.downstream)
    del paths[origin]
    return paths
