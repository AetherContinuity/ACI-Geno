"""Read-only, point-in-time situation picture; no network or actuation."""
from dataclasses import dataclass
from datetime import datetime
from math import isfinite

def utc_aware(t):
    if not isinstance(t, datetime) or t.utcoffset() is None:
        raise ValueError("timezone-aware timestamp required")

@dataclass(frozen=True)
class Observation:
    entity: str
    metric: str
    value: float
    unit: str
    kind: str
    source: str
    valid_at: datetime
    known_at: datetime
    retrieved_at: datetime
    expires_at: datetime
    uncertainty: float | None = None

    def __post_init__(self):
        for t in (self.valid_at,self.known_at,self.retrieved_at,self.expires_at):
            utc_aware(t)
        if not all(isinstance(s,str) and s.strip() for s in (self.entity,self.metric,self.unit,self.source)):
            raise ValueError("missing identity or provenance")
        if self.kind not in ("observed","forecast","simulated","assumed"):
            raise ValueError("unknown evidence kind")
        if not isfinite(self.value) or (self.uncertainty is not None and
            (not isfinite(self.uncertainty) or self.uncertainty < 0)):
            raise ValueError("invalid numeric evidence")
        if self.known_at > self.retrieved_at or self.expires_at <= self.valid_at:
            raise ValueError("invalid chronology")
        if self.kind == "observed" and self.valid_at > self.known_at:
            raise ValueError("future observation")

def situation(observations, as_of, expected=()):
    """Preserve eligible records, including conflicting sources and stale data.
    expected contains (entity, metric, unit, kind) tuples.
    Future forecasts are separate; historical replays cannot see later retrievals.
    """
    utc_aware(as_of)
    current, stale, future = [], [], []
    for o in observations:
        if max(o.known_at,o.retrieved_at) > as_of:
            continue
        if o.valid_at > as_of:
            future.append(o)
        elif o.expires_at <= as_of:
            stale.append(o)
        else:
            current.append(o)
    present={(o.entity,o.metric,o.unit,o.kind) for o in current}
    return dict(as_of=as_of,current=tuple(current),stale=tuple(stale),
                future=tuple(future),missing=tuple(sorted(set(expected)-present)))
