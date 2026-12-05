"""Discrete commitment envelope; explicit synthetic or sourced parameters.
Startup occupies whole intervals; no production during startup.
Ramp applies to running setpoints, not startup/shutdown transitions.
"""
from dataclasses import dataclass
from math import isfinite

def valid(v):
    return not isinstance(v,bool) and isinstance(v,(int,float)) and isfinite(v) and v>=0

@dataclass(frozen=True)
class Limits:
    minimum_mw: float
    maximum_mw: float
    ramp_mw_h: float
    startup_h: float
    minimum_up_h: float
    minimum_down_h: float
    def __post_init__(self):
        if not all(valid(v) for v in vars(self).values()) or not 0<self.minimum_mw<=self.maximum_mw:
            raise ValueError("invalid operating limits")

@dataclass(frozen=True)
class State:
    mode: str
    power_mw: float
    elapsed_h: float

def step(limits, state, request_mw, duration_h):
    if not all(valid(v) for v in (request_mw,duration_h,state.power_mw,state.elapsed_h)) or duration_h==0:
        raise ValueError("invalid step")
    if state.mode not in ("off","starting","running"):
        raise ValueError("invalid mode")
    if state.mode=="running":
        if not limits.minimum_mw<=state.power_mw<=limits.maximum_mw:
            raise ValueError("invalid running power")
    elif state.power_mw!=0:
        raise ValueError("non-running power must be zero")
    target=min(request_mw,limits.maximum_mw)
    if state.mode=="off":
        if target==0 or state.elapsed_h<limits.minimum_down_h:
            return State("off",0.,state.elapsed_h+duration_h)
        if limits.startup_h>0:
            return State("starting",0.,duration_h)
        return State("running",limits.minimum_mw,duration_h)
    if state.mode=="starting":
        if state.elapsed_h<limits.startup_h:
            return State("starting",0.,state.elapsed_h+duration_h)
        return State("running",limits.minimum_mw,duration_h)
    if target==0 and state.elapsed_h>=limits.minimum_up_h and state.power_mw<=limits.minimum_mw:
        return State("off",0.,duration_h)
    target=max(limits.minimum_mw,target)
    delta=limits.ramp_mw_h*duration_h
    power=min(state.power_mw+delta,max(state.power_mw-delta,target))
    return State("running",power,state.elapsed_h+duration_h)
