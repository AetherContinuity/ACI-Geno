"""Transparent active storage policy; not an optimizer or actual operator policy."""
from dataclasses import replace
from core.types import HeatOffer, Provenance
from s1_market import finite
from s1_hourly import balance_s1_hour

def control_hour(point, offers, costs, *, storage, opening_mwh,
                 future_cost=None, spread=10., reserve_mwh=0., mode="B"):
    """A: input order; B: cost order; C: explicit forecast cost threshold.
    Forecast is a scenario input, not automatically known future spot prices.
    Returns existing heat balance plus separately accounted active discharge.
    """
    if mode not in ("A","B","C"):
        raise ValueError("unknown policy")
    offers=tuple(offers)
    names=[o.source for o in offers]
    if len(set(names))!=len(names) or set(costs)!=set(names):
        raise ValueError("one cost per unique source")
    for c in costs.values():
        finite("cost",c)
    h=point.step.duration_h
    opening=finite("opening",opening_mwh,True)
    reserve=finite("reserve",reserve_mwh,True)
    # reserve_mwh rajaa vain aktiivista kustannusperusteista purkua (tila C). Todellinen lämpövaje
    # saa purkaa varastoa myös reservin alle: reservi pidätetään syrjäytykseltä, ei toimitusvarmuudelta.
    # Tarkoituksellinen; testi test_s1_annual_buffer.ControlReserveSemantics (katselmointi 22.12.2026, löydös 3).
    spread=finite("spread",spread,True)
    if opening>storage.energy_capacity.value or reserve>storage.energy_capacity.value:
        raise ValueError("storage bounds")
    priority=tuple(names if mode=="A" else sorted(names,key=lambda n:(costs[n],n)))
    active=0.
    charge=()
    if mode=="C":
        forecast=finite("forecast cost",future_cost)
        # Displace only production more expensive than forecast + spread.
        cheap=sum(o.available_mwth for o in offers if costs[o.source]<=forecast+spread)
        expensive_need=max(0.,point.heat_demand_mwth-cheap)
        pre=opening*(1-storage.standing_loss_rate.value*h)
        active=min(expensive_need,storage.max_discharge_power.value,
                   max(0.,pre-reserve)/h)
        if active==0:
            charge=tuple(n for n in priority if costs[n]<forecast-spread)
    # Represent active withdrawal by reducing demand and opening stock.
    # Compensate for standing loss so the existing ledger applies it once.
    factor=1-storage.standing_loss_rate.value*h
    if factor<0:
        raise ValueError("invalid standing loss")
    adjusted=opening-active*h/factor if active else opening
    reduced=replace(point,heat_demand_mwth=point.heat_demand_mwth-active)
    config=replace(storage,max_discharge_power=replace(storage.max_discharge_power,
                    value=max(0.,storage.max_discharge_power.value-active)))
    result=balance_s1_hour(reduced,offers=offers,priority=priority,storage=config,
                opening_storage_mwhth=adjusted,storage_charge_priority=charge)
    produced=sum(result.base.delivered_by_source_mwth.values())
    discharge=active+result.storage_discharge_mwth
    loss=opening*storage.standing_loss_rate.value*h
    closing=result.storage.closing_mwhth
    charged=result.storage.charge_input_mwhth
    if abs(opening-loss+charged-discharge*h-closing)>1e-7:
        raise ValueError("combined storage residual")
    if abs(produced+discharge+result.unmet_heat_mwth-point.heat_demand_mwth)>1e-7:
        raise ValueError("combined demand residual")
    return dict(balance=result,active_discharge_mw=active,total_discharge_mw=discharge,
                opening_mwh=opening,closing_mwh=closing,loss_mwh=loss,
                charge_mwh=charged,unmet_heat_mw=result.unmet_heat_mwth)
