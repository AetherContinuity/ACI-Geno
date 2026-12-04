"""Sequential S1-2026+ market experiment using the existing heat balance.

All offers, marginal costs and availability are explicit scenario inputs.
Storage charges from eligible boiler surplus and discharges only on shortage;
this is not intertemporal economic optimization.
"""
from dataclasses import dataclass
from datetime import timedelta
from s1_market import MarketHour, finite
from s1_hourly import balance_s1_hour, ELECTRIC_BOILER_SOURCE
from core.types import HeatOffer

@dataclass(frozen=True)
class MarketStep:
    demand: object
    market: MarketHour
    other_offers: tuple
    other_heat_costs: tuple

def run_market_steps(steps, *, storage, opening_storage_mwhth, charge_boiler):
    if not steps:
        raise ValueError("empty experiment")
    soc = finite("opening storage", opening_storage_mwhth, True)
    previous_end = None
    results = []
    for step in steps:
        point = step.demand
        start = point.step.start_utc
        duration = point.step.duration_h
        if previous_end is not None and start != previous_end:
            raise ValueError("intervals must be contiguous")
        previous_end = start + timedelta(hours=duration)
        offers = tuple(step.other_offers)
        costs = dict(step.other_heat_costs)
        names = {o.source for o in offers}
        if len(names) != len(offers) or ELECTRIC_BOILER_SOURCE in names:
            raise ValueError("duplicate or reserved source")
        if len(costs) != len(step.other_heat_costs) or set(costs) != names:
            raise ValueError("one explicit cost per other source required")
        for cost in costs.values():
            finite("heat cost", cost)
        # Other electrical heat loads need a shared grid allocation model.
        if any(o.electricity_mw_per_mwth != 0 for o in offers):
            raise ValueError("other electrical heat loads not supported")
        boiler = step.market.boiler_offer()
        offers += (boiler,)
        costs[ELECTRIC_BOILER_SOURCE] = step.market.heat_cost
        priority = tuple(sorted(costs, key=lambda n: (costs[n], n)))
        result = balance_s1_hour(
            point, offers=offers, priority=priority, storage=storage,
            opening_storage_mwhth=soc,
            storage_charge_priority=(ELECTRIC_BOILER_SOURCE,) if charge_boiler else (),
        )
        soc = result.storage.closing_mwhth if result.storage else 0.0
        heat = {o.source: (result.base.delivered_by_source_mwth[o.source]
                          + result.charge_by_source_mwth[o.source]) for o in offers}
        # Coupled outputs are explicit proportional scenario coefficients.
        generation = sum(heat[o.source] / o.available_mwth * o.coupled_electricity_mw
                         for o in offers if o.available_mwth > 0)
        fuel = sum(heat[o.source] / o.available_mwth * o.fuel_mw_lhv
                   for o in offers if o.available_mwth > 0)
        results.append({
            "start_utc": start.isoformat(),
            "heat_balance": result,
            "boiler_electricity_mwh": result.source_electricity_mw[ELECTRIC_BOILER_SOURCE] * duration,
            "coupled_generation_mwh": generation * duration,
            "coupled_fuel_mwh": fuel * duration,
            "net_heat_cost_eur": sum(heat[n] * costs[n] * duration for n in heat),
            "closing_storage_mwhth": soc,
        })
    return results
