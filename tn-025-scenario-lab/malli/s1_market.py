"""S1-2026+ scenario: marginal heat costs and electric-boiler offer.

Explicit hypothetical inputs only. No historical baseline changes.
CHP comparator is a scenario net heat cost, not a validated operating map.
"""
from dataclasses import dataclass
import math
from core.types import HeatOffer, Provenance

def finite(name, value, nonnegative=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    if nonnegative and value < 0:
        raise ValueError(f"{name} must be nonnegative")
    return float(value)

@dataclass(frozen=True)
class MarketHour:
    spot_eur_mwh: float
    electricity_adders_eur_mwh: float
    alternative_heat_eur_mwhth: float
    available_electric_mw: float
    grid_headroom_mw: float
    efficiency: float = 1.0

    def __post_init__(self):
        for name in ("spot_eur_mwh", "alternative_heat_eur_mwhth"):
            finite(name, getattr(self, name))
        for name in ("electricity_adders_eur_mwh", "available_electric_mw", "grid_headroom_mw"):
            finite(name, getattr(self, name), True)
        if not 0 < finite("efficiency", self.efficiency) <= 1:
            raise ValueError("efficiency must be in (0, 1]")

    @property
    def heat_cost(self):
        return (self.spot_eur_mwh + self.electricity_adders_eur_mwh) / self.efficiency

    def boiler_offer(self):
        # Strictly cheaper than the selected alternative. Equal cost stays off.
        power = min(60.0, self.available_electric_mw, self.grid_headroom_mw)
        heat = power * self.efficiency if self.heat_cost < self.alternative_heat_eur_mwhth else 0.0
        return HeatOffer(
            source="haapaniemi_sahkokattila",
            available_mwth=heat,
            electricity_mw_per_mwth=1 / self.efficiency,
            provenance=Provenance("A", "S1-2026+ explicit price and availability scenario; 60 MW nominal electrical limit."),
        )

def chp_net_heat_cost(*, fuel_eur_mwh, fuel_mwh_per_mwhth,
                      taxable_co2_t_per_mwh_fuel, ets_eur_t,
                      other_eur_mwhth, electricity_mwh_per_mwhth,
                      electricity_revenue_eur_mwh):
    """Scenario net cost; emissions factor must already reflect applicable ETS rules."""
    vals = [fuel_eur_mwh, fuel_mwh_per_mwhth, taxable_co2_t_per_mwh_fuel,
            ets_eur_t, other_eur_mwhth, electricity_mwh_per_mwhth]
    for v in vals:
        finite("cost or physical coefficient", v, True)
    finite("electricity_revenue_eur_mwh", electricity_revenue_eur_mwh)
    return (fuel_mwh_per_mwhth * (fuel_eur_mwh + taxable_co2_t_per_mwh_fuel * ets_eur_t)
            + other_eur_mwhth - electricity_mwh_per_mwhth * electricity_revenue_eur_mwh)
