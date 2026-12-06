"""Allocate available electricity by scenario-defined priority (lower first)."""
from dataclasses import dataclass
from math import isfinite, fsum

@dataclass(frozen=True)
class Load:
    name: str
    requested_mw: float
    priority: int

def allocate(loads, available_mw):
    loads=tuple(loads)
    if isinstance(available_mw,bool) or not isfinite(available_mw) or available_mw<0:
        raise ValueError("invalid available power")
    if len({x.name for x in loads})!=len(loads):
        raise ValueError("duplicate load")
    for x in loads:
        if not x.name or type(x.priority) is not int or isinstance(x.requested_mw,bool) or not isfinite(x.requested_mw) or x.requested_mw<0:
            raise ValueError("invalid load")
    remaining=available_mw
    result={}
    for priority in sorted({x.priority for x in loads}):
        group=[x for x in loads if x.priority==priority]
        total=fsum(x.requested_mw for x in group)
        fraction=min(1.,remaining/total) if total else 1.
        for x in group:
            served=x.requested_mw*fraction
            result[x.name]={"served_mw":served,"unmet_mw":x.requested_mw-served}
        remaining=max(0.,remaining-min(total,remaining))
    return result
