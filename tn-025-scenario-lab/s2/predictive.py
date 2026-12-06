"""Causal persistence forecast, not MPC or a weather forecast.
Only completed observations are supplied; no future realized data."""
from math import isfinite

def reserve_target(history, capacity, efficiency=.502, horizon=168, seasonal_floor=.25):
    if not all(isfinite(x) for x in (capacity,efficiency,horizon,seasonal_floor)) or capacity<0 or not 0<efficiency<=1 or horizon<=0 or not 0<=seasonal_floor<=1:
        raise ValueError("invalid reserve parameters")
    recent=history[-24:]
    if any(not isfinite(x) or x<0 for x in recent):
        raise ValueError("invalid observed deficit")
    mean=sum(recent)/len(recent) if recent else 0.
    return min(capacity,max(capacity*seasonal_floor,mean*horizon/efficiency))

if __name__=="__main__":
    assert reserve_target([],100)==25
    assert reserve_target([0]*24,100)==25
    assert reserve_target([10]*24,100)==100
    assert reserve_target([1]*24,1000,horizon=24)==250
    print("predictive reserve smoke checks passed")
