"""Economic requests, not realized dispatch. Reuses S1 marginal cost functions."""
from dataclasses import dataclass
from math import isfinite
from commitment import step

@dataclass(frozen=True)
class HeatCandidate:
    name: str
    capacity_mwth: float
    marginal_eur_mwhth: float

def boiler_candidate(name, market):
    offer=market.boiler_offer()
    return HeatCandidate(name,offer.available_mwth,market.heat_cost)

def chp_candidate(offer, **cost_inputs):
    from s1_chp_units import unit_heat_cost
    return HeatCandidate(offer.source,offer.available_mwth,unit_heat_cost(offer,**cost_inputs))

def heat_requests(candidates, demand_mwth, charge_request_mwth=0.):
    """Merit order for explicit demand and separately requested storage charging."""
    candidates=tuple(candidates)
    if len({c.name for c in candidates})!=len(candidates):
        raise ValueError("duplicate candidate")
    if any(isinstance(v,bool) or not isfinite(v) or v<0 for v in (demand_mwth,charge_request_mwth)):
        raise ValueError("invalid demand")
    for c in candidates:
        if not c.name or not isfinite(c.capacity_mwth) or c.capacity_mwth<0 or not isfinite(c.marginal_eur_mwhth):
            raise ValueError("invalid candidate")
    remaining=demand_mwth+charge_request_mwth
    requests={}
    for c in sorted(candidates,key=lambda c:(c.marginal_eur_mwhth,c.name)):
        requests[c.name]=min(remaining,c.capacity_mwth)
        remaining-=requests[c.name]
    return requests

def commitment_proposals(requests, states, limits, duration_h):
    """Proposed states must be reconciled with physical dispatch before committing."""
    if set(states)!=set(limits) or not set(states)<=set(requests):
        raise ValueError("missing commitment inputs")
    return {name:step(limits[name],state,requests[name],duration_h)
            for name,state in states.items()}
