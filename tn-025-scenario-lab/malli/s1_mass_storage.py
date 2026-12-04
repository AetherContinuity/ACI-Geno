"""Material buffer in kg, kg/h and MWh. No calibrated defaults."""
from dataclasses import dataclass
from s1_market import finite

@dataclass(frozen=True)
class MassStorage:
    material: str
    technology: str
    capacity_kg: float
    reserve_kg: float
    charge_kg_h: float
    discharge_kg_h: float
    hourly_loss_fraction: float
    charge_kwh_kg: float
    discharge_kwh_kg: float
    holding_kw: float

    def __post_init__(self):
        if self.material not in ("CO2","H2","CH4","CH3OH"):
            raise ValueError("material")
        if not isinstance(self.technology,str) or not self.technology.strip():
            raise ValueError("technology")
        for k,v in vars(self).items():
            if k not in ("material","technology"):
                finite(k,v,True)
        if self.reserve_kg>self.capacity_kg or self.hourly_loss_fraction>1:
            raise ValueError("storage envelope")

    def step(self, *, opening_kg, incoming_kg, requested_kg, duration_h, emergency=False):
        for k,v in locals().copy().items():
            if k not in ("self","emergency"):
                finite(k,v,True)
        if type(emergency) is not bool or duration_h<=0 or opening_kg>self.capacity_kg:
            raise ValueError("storage state")
        loss=opening_kg*(1-(1-self.hourly_loss_fraction)**duration_h)
        stock=opening_kg-loss
        accepted=min(incoming_kg,self.charge_kg_h*duration_h,self.capacity_kg-stock)
        stock+=accepted
        floor=0 if emergency else self.reserve_kg
        supplied=min(requested_kg,self.discharge_kg_h*duration_h,max(0,stock-floor))
        closing=stock-supplied
        return dict(material=self.material,opening_kg=opening_kg,loss_kg=loss,
                    accepted_kg=accepted,rejected_kg=incoming_kg-accepted,
                    supplied_kg=supplied,unmet_kg=requested_kg-supplied,
                    closing_kg=closing,reserve_shortfall_kg=max(0,self.reserve_kg-closing),
                    auxiliary_mwh=(accepted*self.charge_kwh_kg+
                        supplied*self.discharge_kwh_kg+self.holding_kw*duration_h)/1000)
