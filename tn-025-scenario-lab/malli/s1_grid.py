"""Interface power accounting; not physical network power flow."""
from dataclasses import dataclass
from typing import Optional
from s1_market import finite

@dataclass(frozen=True)
class GridInterface:
    name: str
    normal_import_mw: Optional[float] = None
    contingency_import_mw: Optional[float] = None
    commissioning_year: Optional[int] = None

    def __post_init__(self):
        if not self.name.strip():
            raise ValueError("Interface name required")
        for value in (self.normal_import_mw, self.contingency_import_mw):
            if value is not None:
                finite("import limit", value, True)
        if self.commissioning_year is not None and type(self.commissioning_year) is not int:
            raise ValueError("Commissioning year must be integer")

    def assess(self, *, loads_mw, generation_mw, year, contingency=False):
        if type(year) is not int or type(contingency) is not bool:
            raise ValueError("Invalid scenario")
        load = sum(finite("load", v, True) for v in loads_mw.values())
        generation = sum(finite("generation", v, True) for v in generation_mw.values())
        net = load-generation
        required = max(0., net)
        limit = self.contingency_import_mw if contingency else self.normal_import_mw
        if self.commissioning_year is not None and year < self.commissioning_year:
            limit = 0.
        return dict(interface=self.name, load_mw=load, generation_mw=generation,
            import_required_mw=required, export_required_mw=max(0., -net),
            import_limit_mw=limit,
            import_shortfall_mw=None if limit is None else max(0., required-limit),
            import_status="unknown" if limit is None else
                ("exceeds_limit" if required > limit else "within_assumed_limit"),
            export_status="not_assessed")

def shared_heat_power(*, available_mwe, boiler_requested_mwe, pump_requested_mwe, priority):
    """Explicit priority allocation of a single known electrical headroom."""
    available = finite("headroom", available_mwe, True)
    requests = {"boiler": finite("boiler request", boiler_requested_mwe, True),
                "pump": finite("pump request", pump_requested_mwe, True)}
    if tuple(priority) not in (("boiler","pump"), ("pump","boiler")):
        raise ValueError("Explicit priority required")
    result = {}
    for name in priority:
        result[name] = min(available, requests[name])
        available -= result[name]
    return result
