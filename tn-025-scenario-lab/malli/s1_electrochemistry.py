"""Reduced-order water electrolysis kernel, not calibrated equipment.
Voltage coefficients and validity envelope must be supplied by caller.
References: Ulleberg doi:10.1016/S0360-3199(02)00033-2;
review doi:10.1016/j.rser.2023.113407.
"""
from dataclasses import dataclass
from math import log1p
from s1_market import finite

F=96485.33212
H2_KG_PER_MOL=.00201588

@dataclass(frozen=True)
class Cell:
    technology: str
    cells: int
    area_m2: float
    temperature_k: float
    reversible_v: float
    thermoneutral_v: float
    resistance_ohm_m2: float
    activation_v: float
    activation_scale_m2_a: float
    faraday_efficiency: float
    min_j: float
    max_j: float

    def __post_init__(self):
        if self.technology not in ("ALK","PEM","SOEC"):
            raise ValueError("technology")
        if type(self.cells) is not int or self.cells<=0:
            raise ValueError("cells")
        for k,v in vars(self).items():
            if k not in ("technology","cells"):
                finite(k,v,True)
        if not (self.area_m2>0 and self.temperature_k>0 and
                0<self.reversible_v<=self.thermoneutral_v and
                0<self.faraday_efficiency<=1 and 0<self.min_j<=self.max_j):
            raise ValueError("cell envelope")

    def point(self,j,*,temperature_k):
        j=finite("current density",j,True)
        if finite("temperature",temperature_k,True)!=self.temperature_k:
            raise ValueError("outside calibrated temperature slice")
        if j!=0 and not self.min_j<=j<=self.max_j:
            raise ValueError("outside current envelope")
        voltage=self.reversible_v+self.resistance_ohm_m2*j+self.activation_v*log1p(self.activation_scale_m2_a*j)
        current=j*self.area_m2
        mol_s=self.cells*current*self.faraday_efficiency/(2*F)
        dc_mw=self.cells*current*voltage/1e6
        reaction_mw=self.cells*current*self.faraday_efficiency*self.thermoneutral_v/1e6
        # Simplified closure assumes all non-product electrical energy becomes heat.
        thermal_mw=dc_mw-reaction_mw
        return dict(voltage_v=voltage,current_a=current,dc_mw=dc_mw,
                    hydrogen_kg_h=mol_s*H2_KG_PER_MOL*3600,
                    reaction_enthalpy_mw=reaction_mw,
                    heat_rejection_mw=max(0.,thermal_mw),
                    external_heat_mw=max(0.,-thermal_mw))

def plant_point(cell,j,*,temperature_k,rectifier_efficiency,auxiliary_mw,heat_available_mw):
    e=finite("rectifier efficiency",rectifier_efficiency,True)
    a=finite("auxiliary",auxiliary_mw,True)
    h=finite("heat available",heat_available_mw,True)
    if not 0<e<=1:
        raise ValueError("rectifier efficiency")
    p=cell.point(j,temperature_k=temperature_k)
    if p["external_heat_mw"]>h:
        raise ValueError("insufficient external process heat")
    p["ac_mw"]=p["dc_mw"]/e+a
    return p
