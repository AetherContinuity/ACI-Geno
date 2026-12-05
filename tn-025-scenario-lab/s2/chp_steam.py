"""Conditional main-steam diversion screening, not verified extraction capacity.
Source cards:
https://www.kuopionenergia.fi/wp-content/uploads/2016/01/Haapaniemi-2.pdf
https://www.kuopionenergia.fi/wp-content/uploads/2016/01/Haapaniemi-3-tietokortti-003.pdf
Alternative dated ratings exist; do not combine ratings across cards.
"""
from math import isfinite
UNITS={"HP2":dict(steam_t_h=316.8,pressure_bar=115,temperature_c=525,electric_mw=70,heat_mw=160,fuel_mw=245),
       "HP3":dict(steam_t_h=234.,pressure_bar=130,temperature_c=535,electric_mw=50,heat_mw=100,fuel_mw=159)}

def divert(unit, *, load_fraction, requested_t_h, connection_limit_t_h=0., steam_kwh_kg=.8):
    """One hour, proportional main-steam bypass at fixed firing.
    Connection limit defaults to zero. No additional firing assumed.
    Remaining bypass energy is uncredited; no free heat or electricity.
    """
    u=UNITS[unit]
    vals=(load_fraction,requested_t_h,connection_limit_t_h,steam_kwh_kg)
    if not all(isfinite(x) and x>=0 for x in vals) or load_fraction>1:
        raise ValueError("invalid steam inputs")
    flow=min(requested_t_h,connection_limit_t_h,u["steam_t_h"]*load_fraction)
    # Conservative energy bound on useful steam, not an enthalpy calculation.
    ratio=flow/u["steam_t_h"]
    lost_e=u["electric_mw"]*ratio
    lost_q=u["heat_mw"]*ratio
    useful=min(flow*steam_kwh_kg,lost_e+lost_q)
    return dict(steam_t=flow,steam_mwh=useful,uncredited_mwh=lost_e+lost_q-useful,
                electricity_lost_mwh=lost_e,heat_lost_mwh=lost_q,
                electricity_mwh=u["electric_mw"]*load_fraction-lost_e,
                heat_mwh=u["heat_mw"]*load_fraction-lost_q,
                fuel_mwh=u["fuel_mw"]*load_fraction,unmet_steam_t=requested_t_h-flow)
