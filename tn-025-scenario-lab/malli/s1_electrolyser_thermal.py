"""Constant-input thermal step; parameters not calibrated.
Basis: https://doi.org/10.1016/S0360-3199(02)00033-2
All powers MW, capacity MWh/K, temperatures K.
"""
from dataclasses import dataclass
from math import expm1
from s1_market import finite

@dataclass(frozen=True)
class ThermalStack:
    capacity_mwh_k: float
    conductance_mw_k: float
    min_operating_k: float
    max_operating_k: float
    max_heater_mw: float
    max_cooling_mw: float

    def __post_init__(self):
        for k,v in vars(self).items():
            finite(k,v,True)
        if not (self.capacity_mwh_k>0 and 0<self.min_operating_k<self.max_operating_k):
            raise ValueError("thermal envelope")

    def step(self, *, opening_k, ambient_k, duration_h, reaction_heat_mw,
             heater_mw, cooling_mw, producing):
        for k,v in locals().copy().items():
            if k not in ("self","producing"):
                finite(k,v,k!="reaction_heat_mw")
        if type(producing) is not bool or min(opening_k,ambient_k,duration_h)<=0:
            raise ValueError("thermal state")
        if heater_mw>self.max_heater_mw or cooling_mw>self.max_cooling_mw:
            raise ValueError("actuator limit")
        if not producing and reaction_heat_mw!=0:
            raise ValueError("reaction heat while idle")
        q=reaction_heat_mw+heater_mw-cooling_mw
        c=self.capacity_mwh_k
        g=self.conductance_mw_k
        delta=(q-g*(opening_k-ambient_k))*(-expm1(-g*duration_h/c))/g if g else q*duration_h/c
        closing=opening_k+delta
        if not 0<closing<=self.max_operating_k or opening_k>self.max_operating_k:
            raise ValueError("thermal safety envelope")
        if producing and min(opening_k,closing)<self.min_operating_k:
            raise ValueError("stack too cold for production")
        stored=c*delta
        return dict(closing_k=closing,stored_heat_mwh=stored,
                    ambient_loss_mwh=q*duration_h-stored,
                    heater_heat_mwh=heater_mw*duration_h,
                    cooling_heat_mwh=cooling_mw*duration_h)
