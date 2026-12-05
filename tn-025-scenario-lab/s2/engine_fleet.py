"""Hourly screening of 18V50SG fleet, not manufacturer part-load curves.
Rated electrical power 18.434 MW and efficiency 50.2% (Wartsila 50SG leaflet).
Exhaust heat fraction and total recoverable heat are explicit assumptions.
"""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class Fleet:
    units: int=4
    unit_mw: float=18.434
    efficiency: float=.502
    heat_fraction: float=.35
    exhaust_fraction: float=.16
    minimum_fraction: float=.10

def dispatch(fleet, *, requested_mw, fuel_available_mwh, unavailable=0):
    if not isinstance(fleet.units,int) or not isinstance(unavailable,int) or not 0<=unavailable<=fleet.units:
        raise ValueError("invalid unit count")
    if not all(isfinite(x) and x>=0 for x in (requested_mw,fuel_available_mwh,fleet.unit_mw,fleet.efficiency,fleet.heat_fraction,fleet.exhaust_fraction,fleet.minimum_fraction)):
        raise ValueError("invalid fleet inputs")
    if not (fleet.unit_mw>0 and 0<fleet.efficiency<=1 and 0<fleet.minimum_fraction<=1 and fleet.exhaust_fraction<=fleet.heat_fraction and fleet.efficiency+fleet.heat_fraction<=1):
        raise ValueError("invalid energy envelope")
    remaining=min(requested_mw,fuel_available_mwh*fleet.efficiency)
    powers=[]
    for i in range(fleet.units):
        p=min(remaining,fleet.unit_mw) if i<fleet.units-unavailable else 0.
        if p<fleet.unit_mw*fleet.minimum_fraction:
            p=0.
        powers.append(p)
        remaining-=p
    electricity=sum(powers)
    fuel=electricity/fleet.efficiency
    heat=fuel*fleet.heat_fraction
    exhaust=fuel*fleet.exhaust_fraction
    return dict(unit_powers_mw=powers,electricity_mwh=electricity,fuel_mwh=fuel,
                recoverable_heat_mwh=heat,exhaust_heat_mwh=exhaust,
                other_energy_mwh=fuel-electricity-heat,
                unmet_request_mwh=max(0.,requested_mw-electricity))
