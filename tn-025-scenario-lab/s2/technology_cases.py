"""Screening parameters, not vendor guarantees.
Convion C250e datasheet 2023: 38.8 kWh/kg excludes steam generation.
Nel ALK stack 50 plus assumed 3 kWh/kg balance of plant.
Nel PA 52 and PEM 56.77 provisional system screening values.
All compression allowances and dynamic SOEC parameters are assumptions.
"""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class Technology:
    name: str
    electric_kwh_kg: float
    steam_kg_kg: float=0.
    steam_kwh_kg: float=0.
    compression_kwh_kg: float=0.
    minimum_fraction: float=.2
    standby_fraction: float=.02
    startup_h: int=0
    source_c: float=60.
    recoverable_fraction: float=.6  # provisional fraction of non-chemical energy

CASES={
    "pem":Technology("Nel PEM",56.77),
    "alk":Technology("Nel ALK",53.,compression_kwh_kg=2.,source_c=80.),
    "pa":Technology("Nel PA",52.,compression_kwh_kg=1.,source_c=80.),
    "soec":Technology("Convion SOEC",38.8,11.1,.8,2.,startup_h=10,source_c=60.),
}

@dataclass(frozen=True)
class ElectrolysisState:
    warm_hours: int=0
    idle_hours: int=0
    operating_hours: int=0

def step(tech,state,*,rated_mw,request_mw,steam_heat_mwh=0.,headroom_kg=1e12,keep_hot=True):
    vals=(rated_mw,request_mw,steam_heat_mwh,headroom_kg)
    if not all(isfinite(x) and x>=0 for x in vals):
        raise ValueError("invalid input")
    power=min(rated_mw,request_mw)
    if not rated_mw or not keep_hot and power==0:
        return ElectrolysisState(0,0,state.operating_hours),dict(h2_kg=0.,electric_mwh=0.,steam_mwh=0.,external_heat_mwh=0.,recoverable_heat_mwh=0.)
    if power<rated_mw*tech.minimum_fraction or state.warm_hours<tech.startup_h:
        warming=power>=rated_mw*tech.minimum_fraction
        # Startup duty is a screening assumption, not measured.
        draw=rated_mw*(.1 if warming else tech.standby_fraction)
        warm=min(tech.startup_h,state.warm_hours+1) if warming else state.warm_hours
        return ElectrolysisState(warm,state.idle_hours+1,state.operating_hours),dict(h2_kg=0.,electric_mwh=draw,steam_mwh=0.,external_heat_mwh=0.,recoverable_heat_mwh=0.)
    specific=tech.electric_kwh_kg+tech.compression_kwh_kg
    steam_specific=tech.steam_kg_kg*tech.steam_kwh_kg
    # Electric boiler supplies any missing steam duty within total electrical budget.
    h2=min(headroom_kg,power*1000/specific,(power+steam_heat_mwh)*1000/(specific+steam_specific))
    if h2*specific/1000<rated_mw*tech.minimum_fraction:
        return ElectrolysisState(state.warm_hours,state.idle_hours+1,state.operating_hours),dict(h2_kg=0.,electric_mwh=rated_mw*tech.standby_fraction,steam_mwh=0.,external_heat_mwh=0.,recoverable_heat_mwh=0.)
    steam=h2*steam_specific/1000
    heat=min(steam,steam_heat_mwh)
    recoverable=0. if steam_specific else max(0.,h2*(tech.electric_kwh_kg-39.4)/1000)*tech.recoverable_fraction
    return ElectrolysisState(state.warm_hours,0,state.operating_hours+1),dict(h2_kg=h2,electric_mwh=h2*specific/1000+steam-heat,steam_mwh=steam,external_heat_mwh=heat,recoverable_heat_mwh=recoverable)
