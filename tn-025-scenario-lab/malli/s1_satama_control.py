"""Causal hourly charging policy; normalized full-load hours, not plant dispatch."""
from math import isfinite

def charging_fraction(*, price, threshold, remaining_hours, stock_kg,
                      target_kg, rate_kg_h, capacity_kg):
    """Return one-hour load fraction. Deadline is known, future prices are not."""
    values=(price,threshold,remaining_hours,stock_kg,target_kg,rate_kg_h,capacity_kg)
    if not all(isfinite(x) for x in values):
        raise ValueError("nonfinite input")
    if remaining_hours < 1 or rate_kg_h <= 0 or not 0 <= stock_kg <= capacity_kg or target_kg < 0:
        raise ValueError("invalid state")
    need=max(0.,target_kg-stock_kg)
    maximum=min(1.,need/rate_kg_h,(capacity_kg-stock_kg)/rate_kg_h)
    mandatory=max(0.,need/rate_kg_h-(remaining_hours-1))
    return maximum if price <= threshold else min(maximum,mandatory)
