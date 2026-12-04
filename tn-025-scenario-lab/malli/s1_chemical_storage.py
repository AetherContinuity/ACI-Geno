"""Chemical energy ledger in MWh LHV; no implicit fuel conversion."""
from dataclasses import dataclass
from s1_market import finite

@dataclass(frozen=True)
class ChemicalStorage:
    carrier: str
    capacity_mwh: float
    reserve_mwh: float
    loss_fraction_per_hour: float
    charge_limit_mw: float
    discharge_limit_mw: float

    def __post_init__(self):
        if self.carrier not in ("methane", "methanol"):
            raise ValueError("Unsupported carrier")
        for name in ("capacity_mwh","reserve_mwh","loss_fraction_per_hour",
                     "charge_limit_mw","discharge_limit_mw"):
            finite(name,getattr(self,name),True)
        if self.reserve_mwh > self.capacity_mwh or self.loss_fraction_per_hour > 1:
            raise ValueError("Invalid storage parameters")

    def step(self, *, opening_mwh, production_mwh, delivery_mwh,
             requested_fuel_mwh, duration_h, emergency=False):
        for name,value in locals().copy().items():
            if name not in ("self","emergency"):
                finite(name,value,True)
        if type(emergency) is not bool or duration_h <= 0 or opening_mwh > self.capacity_mwh:
            raise ValueError("Invalid storage state")
        loss=opening_mwh*(1-(1-self.loss_fraction_per_hour)**duration_h)
        stock=opening_mwh-loss
        incoming=production_mwh+delivery_mwh
        accepted=min(incoming,self.charge_limit_mw*duration_h,self.capacity_mwh-stock)
        stock+=accepted
        floor=0. if emergency else self.reserve_mwh
        used=min(requested_fuel_mwh,self.discharge_limit_mw*duration_h,max(0.,stock-floor))
        closing=stock-used
        return dict(opening_mwh=opening_mwh,loss_mwh=loss,accepted_mwh=accepted,
                    rejected_mwh=incoming-accepted,used_mwh=used,
                    unmet_fuel_mwh=requested_fuel_mwh-used,closing_mwh=closing,
                    reserve_shortfall_mwh=max(0.,self.reserve_mwh-closing))

def engine_output(fuel_mwh, electrical_efficiency, heat_efficiency):
    for name,value in (("fuel",fuel_mwh),("electrical",electrical_efficiency),("heat",heat_efficiency)):
        finite(name,value,True)
    if electrical_efficiency+heat_efficiency>1:
        raise ValueError("Efficiency sum exceeds unity")
    return dict(electricity_mwh=fuel_mwh*electrical_efficiency,
                recoverable_heat_mwh=fuel_mwh*heat_efficiency,
                other_energy_mwh=fuel_mwh*(1-electrical_efficiency-heat_efficiency))
