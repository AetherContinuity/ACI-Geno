"""Chronological orchestration harness, not a calibrated dispatch policy.
Dispatch must return physically realized closing states, not requested states.
"""
from dataclasses import dataclass
from datetime import datetime, timedelta
from math import isfinite
from types import MappingProxyType
from commitment import State

@dataclass(frozen=True)
class Snapshot:
    storage_mwhth: float
    units: dict
    def __post_init__(self):
        if isinstance(self.storage_mwhth,bool) or not isfinite(self.storage_mwhth) or self.storage_mwhth<0:
            raise ValueError("invalid storage")
        if any(not isinstance(s,State) for s in self.units.values()):
            raise ValueError("invalid unit state")
        object.__setattr__(self,"units",MappingProxyType(dict(self.units)))

@dataclass(frozen=True)
class Interval:
    start: datetime
    duration_h: float
    spot_eur_mwh: float
    heat_demand_mwth: float
    def __post_init__(self):
        if self.start.utcoffset()!=timedelta(0):
            raise ValueError("UTC required")
        if any(isinstance(v,bool) or not isfinite(v) for v in (self.duration_h,self.spot_eur_mwh,self.heat_demand_mwth)):
            raise ValueError("finite inputs required")
        if self.duration_h<=0 or self.heat_demand_mwth<0:
            raise ValueError("invalid interval")

def run(intervals, opening, dispatch):
    """Callback receives current interval and immutable opening snapshot only.
    Returns (closing Snapshot, metrics). No implicit future price access.
    """
    state=opening
    expected=None
    rows=[]
    for interval in intervals:
        if expected is not None and interval.start!=expected:
            raise ValueError("noncontiguous chronology")
        closing,metrics=dispatch(interval,state)
        if not isinstance(closing,Snapshot) or set(closing.units)!=set(state.units):
            raise ValueError("invalid closing state")
        rows.append(dict(interval=interval,opening=state,closing=closing,metrics=dict(metrics)))
        state=closing
        expected=interval.start+timedelta(hours=interval.duration_h)
    if not rows:
        raise ValueError("empty chronology")
    return dict(rows=rows,closing=state)
