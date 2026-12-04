"""Net reaction model, not reactor kinetics. Mass kg, energy MWh.
Reaction heat parameter must match product phase and process boundary.
Unreacted feed remains available; no implicit purge or conversion loss.
"""
from dataclasses import dataclass
from s1_market import finite

# Rounded consistent molecular masses, kg/kmol.
REACTIONS={"CH3OH":(6.048,44.009,32.042,18.015),
           "CH4":(8.064,44.009,16.043,36.030)}

@dataclass(frozen=True)
class Synthesis:
    product: str
    capacity_kg_h: float
    minimum_fraction: float
    auxiliary_kwh_kg: float
    reaction_heat_kwh_kg: float

    def __post_init__(self):
        if self.product not in REACTIONS:
            raise ValueError("product")
        for k,v in vars(self).items():
            if k!="product":
                finite(k,v,True)
        if self.minimum_fraction>1:
            raise ValueError("minimum fraction")

    def step(self, *, hydrogen_kg, co2_kg, product_headroom_kg,
             requested_kg, duration_h):
        for k,v in locals().copy().items():
            if k!="self":
                finite(k,v,True)
        if duration_h<=0:
            raise ValueError("duration")
        h,c,p,w=REACTIONS[self.product]
        capacity=self.capacity_kg_h*duration_h
        produced=min(capacity,requested_kg,product_headroom_kg,
                     hydrogen_kg*p/h,co2_kg*p/c)
        if produced<capacity*self.minimum_fraction:
            produced=0.
        extent=produced/p
        return dict(product=self.product,produced_kg=produced,
                    hydrogen_used_kg=extent*h,co2_used_kg=extent*c,
                    hydrogen_remaining_kg=hydrogen_kg-extent*h,
                    co2_remaining_kg=co2_kg-extent*c,
                    water_kg=extent*w,unmet_product_kg=requested_kg-produced,
                    auxiliary_mwh=produced*self.auxiliary_kwh_kg/1000,
                    reaction_heat_mwh=produced*self.reaction_heat_kwh_kg/1000)
