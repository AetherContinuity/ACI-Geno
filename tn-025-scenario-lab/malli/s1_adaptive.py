"""Discrete adaptive policy, not a global optimizer or grid simulation."""
from dataclasses import replace
from s1_control import control_hour
from s1_market import finite

def adaptive_hour(point, offers, costs, *, storage, opening_mwh,
                  future_cost, import_limit_mw, spread=10., reserve_mwh=200.):
    limit=finite("import limit",import_limit_mw,True)
    offers=tuple(offers)
    def evaluate(candidate, mode):
        r=control_hour(point,candidate,costs,storage=storage,
            opening_mwh=opening_mwh,future_cost=future_cost,
            spread=spread,reserve_mwh=reserve_mwh,mode=mode)
        b=r["balance"]
        net=point.electricity_demand_mw
        cost=0.
        for o in candidate:
            q=b.base.delivered_by_source_mwth[o.source]+b.charge_by_source_mwth[o.source]
            net+=q*o.electricity_mw_per_mwth
            if o.available_mwth:
                net-=q/o.available_mwth*o.coupled_electricity_mw
            cost+=q*costs[o.source]*point.step.duration_h
        excess=max(0.,net-limit)
        return dict(r,offers=candidate,policy=mode,net_import_mw=net,
                    excess_mw=excess,cost_eur=cost)
    initial=evaluate(offers,"C")
    if initial["excess_mw"]<=1e-8 and initial["unmet_heat_mw"]<=1e-8:
        return initial
    candidates=[initial]
    for fraction in (1.,.75,.5,.25,0.):
        limited=tuple(replace(o,available_mwth=o.available_mwth*fraction)
            if o.source=="haapaniemi_sahkokattila" else o for o in offers)
        for mode in ("A","B","C"):
            candidates.append(evaluate(limited,mode))
    # Explicit provisional priority: heat delivery, then electrical adequacy,
    # then immediate cost. No claim of intertemporal optimality.
    return min(candidates,key=lambda r:(round(r["unmet_heat_mw"],8),
                round(r["excess_mw"],8),r["cost_eur"]))
