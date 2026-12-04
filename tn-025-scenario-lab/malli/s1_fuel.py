"""Scenario fuel inventory in MWh LHV; no measured Kuopio stock assumed."""
from dataclasses import dataclass, replace
from s1_market import finite

@dataclass(frozen=True)
class Inventory:
    wood: float
    chips: float
    oil: float

    def __post_init__(self):
        for v in (self.wood, self.chips, self.oil):
            finite("inventory", v, True)

def prepare(opening, deliveries, *, duration_h, chipping_mw, yield_fraction=1.):
    h = finite("duration", duration_h, True)
    y = finite("chipping yield", yield_fraction, True)
    if h <= 0 or y > 1:
        raise ValueError("invalid duration or yield")
    wood = opening.wood + deliveries.wood
    converted = min(wood, finite("chipping capacity", chipping_mw, True)*h)
    ready = Inventory(wood-converted, opening.chips+deliveries.chips+converted*y,
                      opening.oil+deliveries.oil)
    return ready, converted*(1-y)

def limit_offers(offers, *, available_mwh, duration_h):
    """Reserve shared fuel in explicit offer order; proportional CHP envelope."""
    remaining = finite("available fuel", available_mwh, True)
    h = finite("duration", duration_h, True)
    if h <= 0:
        raise ValueError("positive duration required")
    result = []
    for o in offers:
        need = finite("fuel power", o.fuel_mw_lhv, True)*h
        if o.available_mwth > 0 and need == 0:
            raise ValueError("fuel-consuming offer needs fuel coefficient")
        fraction = min(1., remaining/need) if need else 1.
        remaining = max(0., remaining-need*fraction)
        result.append(replace(o, available_mwth=o.available_mwth*fraction,
            coupled_electricity_mw=o.coupled_electricity_mw*fraction,
            fuel_mw_lhv=o.fuel_mw_lhv*fraction))
    return tuple(result)

def settle(ready, *, chip_use, oil_use):
    c = finite("chip consumption", chip_use, True)
    o = finite("oil consumption", oil_use, True)
    if c > ready.chips+1e-8 or o > ready.oil+1e-8:
        raise ValueError("fuel consumption exceeds stock")
    return Inventory(ready.wood, max(0.,ready.chips-c), max(0.,ready.oil-o))

def used_fuel(offers, heat_by_source, duration_h):
    h = finite("duration", duration_h, True)
    if h <= 0:
        raise ValueError("positive duration required")
    total = 0.
    for o in offers:
        heat = finite("produced heat", heat_by_source[o.source], True)
        if heat > o.available_mwth+1e-8:
            raise ValueError("heat exceeds offer")
        if o.available_mwth:
            total += heat/o.available_mwth*o.fuel_mw_lhv*h
    return total
