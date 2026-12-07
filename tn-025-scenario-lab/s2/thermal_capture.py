"""Candidate kernel; not yet wired into annual dispatch.
Sources: https://www.wartsila.com/energy/solutions/engine-power-plants/wartsila-50sg-gas-engine
https://doi.org/10.1016/j.ijggc.2024.104173
https://doi.org/10.1016/j.ijggc.2025.104310
Heat duties and stream temperatures must be supplied independently.
"""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class HeatStream:
    name: str
    mwh: float
    supply_c: float
    return_c: float

def capture(streams, *, emitted_t, target, headroom_t, thermal_mwh_t,
            electric_mwh_t, regeneration_c, approach_c=5., capacity_t=1e9):
    values=(emitted_t,target,headroom_t,thermal_mwh_t,electric_mwh_t,regeneration_c,approach_c,capacity_t)
    if not all(isfinite(x) for x in values) or min(values)<0 or target>1 or thermal_mwh_t<=0:
        raise ValueError("invalid capture parameters")
    if len({s.name for s in streams})!=len(streams):
        raise ValueError("duplicate stream")
    eligible=[]
    for s in streams:
        if not all(isfinite(x) for x in (s.mwh,s.supply_c,s.return_c)) or s.mwh<0 or s.supply_c<=s.return_c:
            raise ValueError("invalid stream")
        fraction=max(0.,min(1.,(s.supply_c-max(s.return_c,regeneration_c+approach_c))/(s.supply_c-s.return_c)))
        eligible.append((s,s.mwh*fraction))
    tonnes=min(emitted_t*target,headroom_t,capacity_t,sum(q for _,q in eligible)/thermal_mwh_t)
    need=tonnes*thermal_mwh_t
    remaining={}
    used={}
    for s,q in sorted(eligible,key=lambda x:x[0].supply_c):
        take=min(need,q)
        need-=take
        used[s.name]=take
        remaining[s.name]=s.mwh-take
    return dict(captured_t=tonnes,emitted_t=emitted_t-tonnes,electric_mwh=tonnes*electric_mwh_t,
                heat_used=used,heat_remaining=remaining)

def rated_fleet(units, *, unit_mw=18.434, efficiency=.502):
    if not isinstance(units,int) or units<0 or not 0<efficiency<=1 or unit_mw<=0:
        raise ValueError("invalid fleet")
    power=units*unit_mw
    return dict(gross_mw=power,fuel_mw=power/efficiency,
                residual_energy_mw=power/efficiency-power)
