"""K00.1 diagnostic arithmetic; no dispatch decisions."""
from math import fsum, isfinite

def amount(quantity, price):
    for v in (quantity, price):
        if v is not None and (isinstance(v, bool) or not isfinite(v)):
            raise ValueError("finite numeric value or None required")
    if quantity is not None and quantity < 0:
        raise ValueError("negative physical quantity")
    if quantity == 0:
        return 0.
    return None if quantity is None or price is None else quantity * price

def totals(costs, revenues):
    values = list(costs.values()) + [None if v is None else -v for v in revenues.values()]
    if any(v is not None and (isinstance(v, bool) or not isfinite(v)) for v in values):
        raise ValueError("nonfinite cash flow")
    missing = any(v is None for v in values)
    partial = fsum(v for v in values if v is not None)
    return dict(known_partial_eur=partial, net_cost_eur=None if missing else partial,
                has_missing_components=missing)

def delta(scenario, reference):
    if scenario.keys() != reference.keys():
        raise ValueError("component mismatch")
    return {k: None if scenario[k] is None or reference[k] is None
            else scenario[k]-reference[k] for k in scenario}
