"""Fuel-constrained wrapper; existing reference market runner remains unchanged."""
from dataclasses import dataclass, replace
from datetime import timedelta
from s1_fuel import Inventory, prepare, limit_offers, settle, used_fuel
from s1_market import finite
from s1_market_run import run_market_steps

@dataclass(frozen=True)
class FuelStep:
    market_step: object
    deliveries: Inventory
    chipping_mw: float
    yield_fraction: float = 1.

def run_fuel_steps(steps, *, opening_inventory, storage,
                   opening_storage_mwhth, charge_boiler, oil_efficiency,
                   chip_sources=("haapaniemi_2","haapaniemi_3"),
                   oil_sources=("lampokeskukset",)):
    eta = finite("oil efficiency", oil_efficiency, True)
    if not 0 < eta <= 1 or not steps:
        raise ValueError("invalid efficiency or empty experiment")
    if set(chip_sources) & set(oil_sources):
        raise ValueError("overlapping fuel groups")
    inventory = opening_inventory
    soc = opening_storage_mwhth
    previous_end = None
    rows = []
    for item in steps:
        step = item.market_step
        clock = step.demand.step
        h = clock.duration_h
        if previous_end is not None and clock.start_utc != previous_end:
            raise ValueError("intervals must be contiguous")
        previous_end = clock.start_utc + timedelta(hours=h)
        ready, loss = prepare(inventory,item.deliveries,duration_h=h,
                              chipping_mw=item.chipping_mw,yield_fraction=item.yield_fraction)
        chips = tuple(o for o in step.other_offers if o.source in chip_sources)
        oil = tuple(replace(o,fuel_mw_lhv=o.available_mwth/eta)
                    for o in step.other_offers if o.source in oil_sources)
        others = tuple(o for o in step.other_offers
                       if o.source not in chip_sources and o.source not in oil_sources)
        if any(o.fuel_mw_lhv > 0 for o in others):
            raise ValueError("unassigned fuel-consuming source")
        # Reservation order follows marginal cost; unused reservation is not burned.
        costs = dict(step.other_heat_costs)
        order = lambda o: (costs[o.source],o.source)
        chips = limit_offers(sorted(chips,key=order),available_mwh=ready.chips,duration_h=h)
        oil = limit_offers(sorted(oil,key=order),available_mwh=ready.oil,duration_h=h)
        row = run_market_steps([replace(step,other_offers=chips+oil+others)],
                storage=storage,opening_storage_mwhth=soc,charge_boiler=charge_boiler)[0]
        balance = row["heat_balance"]
        heat = {o.source: balance.base.delivered_by_source_mwth[o.source]
                +balance.charge_by_source_mwth[o.source] for o in chips+oil}
        c = used_fuel(chips,heat,h)
        o = used_fuel(oil,heat,h)
        closing = settle(ready,chip_use=c,oil_use=o)
        row.update(opening_inventory=inventory, closing_inventory=closing,
                   deliveries=item.deliveries, chipping_loss_mwh=loss,
                   chip_consumption_mwh=c,oil_consumption_mwh=o)
        inventory = closing
        soc = row["closing_storage_mwhth"]
        rows.append(row)
    return rows
