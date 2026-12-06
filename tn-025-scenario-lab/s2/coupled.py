"""Discrete coupled dispatch. Caller supplies S1 HeatOffer and HeatBalanceConfig.
No claim of global optimality. Candidate trials never commit storage.
"""
from dataclasses import replace
from itertools import product
from math import fsum
from power import balance_power
from loads import Load, allocate

def coupled_step(*, heat_demand_mwth, offers, heat_priority, config,
                 opening_storage_mwhth, duration_h, loads, heat_load_priorities,
                 independent_generation_mw, import_limit_mw, export_limit_mw,
                 heat_first):
    from heat_balance.balance import step_heat_balance
    offers=tuple(offers)
    loads=tuple(loads)
    if type(heat_first) is not bool:
        raise ValueError("explicit objective order required")
    electric=[o for o in offers if o.electricity_mw_per_mwth>0]
    if set(heat_load_priorities)!= {o.source for o in electric}:
        raise ValueError("explicit priority for every electric heat source required")
    if len(electric)>5:
        raise ValueError("discrete search limited to five electric heat sources")
    candidates=[]
    for fractions in product((1.,.75,.5,.25,0.),repeat=len(electric)):
        factors=dict(zip((o.source for o in electric),fractions))
        trial=tuple(replace(o,available_mwth=o.available_mwth*factors.get(o.source,1.),
                     coupled_electricity_mw=o.coupled_electricity_mw*factors.get(o.source,1.),
                     fuel_mw_lhv=o.fuel_mw_lhv*factors.get(o.source,1.)) for o in offers)
        h=step_heat_balance(heat_demand_mwth,trial,heat_priority,duration_h,
                            config=config,opening_storage_mwhth=opening_storage_mwhth)
        generation=independent_generation_mw+fsum(
            (h.base.delivered_by_source_mwth[o.source]+h.charge_by_source_mwth[o.source])
            /o.available_mwth*o.coupled_electricity_mw for o in trial if o.available_mwth)
        heat_loads=tuple(Load("heat:"+o.source,h.source_electricity_mw[o.source],
                              heat_load_priorities[o.source]) for o in electric)
        all_loads=loads+heat_loads
        p=balance_power(demand_mw=fsum(x.requested_mw for x in all_loads),
                        generation_mw=generation,import_limit_mw=import_limit_mw,
                        export_limit_mw=export_limit_mw)
        allocation=allocate(all_loads,p.served_mw)
        if any(allocation[x.name]["unmet_mw"]>1e-8 for x in heat_loads):
            continue
        deficits=tuple(round(fsum(allocation[x.name]["unmet_mw"] for x in loads if x.priority==k),8)
                       for k in sorted({x.priority for x in loads}))
        heat=(round(h.unmet_heat_mwth,8),)
        key=(heat+deficits if heat_first else deficits+heat)+(p.imported_mw,)
        candidates.append((key,dict(heat=h,power=p,allocation=allocation,generation_mw=generation, diagnostic_offers=offers, diagnostic_selected=trial)))
    if not candidates:
        raise ValueError("no feasible coupled candidate")
    return min(candidates,key=lambda x:x[0])[1]
