"""S2 hard electricity boundary, independent of dispatch policy."""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class PowerBalance:
    imported_mw: float
    exported_mw: float
    served_mw: float
    unmet_mw: float
    curtailed_mw: float

def balance_power(*, demand_mw: float, generation_mw: float,
                  import_limit_mw: float, export_limit_mw: float) -> PowerBalance:
    values=(demand_mw,generation_mw,import_limit_mw,export_limit_mw)
    if any(isinstance(v,bool) or not isfinite(v) or v<0 for v in values):
        raise ValueError("finite nonnegative power required")
    imported=min(import_limit_mw,max(0.,demand_mw-generation_mw))
    exported=min(export_limit_mw,max(0.,generation_mw-demand_mw))
    served=min(demand_mw,generation_mw+imported)
    return PowerBalance(imported,exported,served,demand_mw-served,
                        max(0.,generation_mw-served-exported))
