"""Evidence-separated Haapaniemi CHP nominal-point scenario helpers.

This module deliberately does not claim to reconstruct the units' true
heat-power operating maps. It exposes dated rated points as proportional
scenario lines and keeps supplementary flue-gas heat recovery separate.
"""
from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class ChpUnitRatedPoint:
    unit: str
    chp_heat_mwth: float
    electric_power_mw: float
    fuel_input_mw_lhv: float
    supplementary_heat_recovery_mwth: float = 0.0
    source_date: str = "unspecified"
    source_url: str = ""
    evidence_note: str = ""

    def __post_init__(self) -> None:
        if not self.unit.strip():
            raise ValueError("unit must be non-empty")
        for name, value in (
            ("chp_heat_mwth", self.chp_heat_mwth),
            ("electric_power_mw", self.electric_power_mw),
            ("fuel_input_mw_lhv", self.fuel_input_mw_lhv),
            ("supplementary_heat_recovery_mwth", self.supplementary_heat_recovery_mwth),
        ):
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"{name} must be a finite non-negative number")
            if not math.isfinite(float(value)) or value < 0:
                raise ValueError(f"{name} must be a finite non-negative number")
        if self.chp_heat_mwth <= 0:
            raise ValueError("chp_heat_mwth must be positive")


@dataclass(frozen=True)
class ChpScenarioPoint:
    unit: str
    load_fraction: float
    chp_heat_mwth: float
    recovered_heat_mwth: float
    total_heat_mwth: float
    electric_power_mw: float
    fuel_input_mw_lhv: float


def evaluate_nominal_line(
    unit: ChpUnitRatedPoint,
    load_fraction: float,
    *,
    recovered_heat_mwth: float = 0.0,
) -> ChpScenarioPoint:
    """Scale a published nominal CHP point linearly; not a measured envelope."""
    if isinstance(load_fraction, bool) or not isinstance(load_fraction, (int, float)):
        raise ValueError("load_fraction must be a finite number in [0, 1]")
    fraction = float(load_fraction)
    if not math.isfinite(fraction) or not 0.0 <= fraction <= 1.0:
        raise ValueError("load_fraction must be a finite number in [0, 1]")
    if (
        isinstance(recovered_heat_mwth, bool)
        or not isinstance(recovered_heat_mwth, (int, float))
        or not math.isfinite(float(recovered_heat_mwth))
        or recovered_heat_mwth < 0
        or recovered_heat_mwth > unit.supplementary_heat_recovery_mwth
    ):
        raise ValueError("recovered_heat_mwth exceeds the separately rated recovery limit")

    chp_heat = unit.chp_heat_mwth * fraction
    electric = unit.electric_power_mw * fraction
    fuel = unit.fuel_input_mw_lhv * fraction
    recovered = float(recovered_heat_mwth)
    return ChpScenarioPoint(
        unit=unit.unit,
        load_fraction=fraction,
        chp_heat_mwth=chp_heat,
        recovered_heat_mwth=recovered,
        total_heat_mwth=chp_heat + recovered,
        electric_power_mw=electric,
        fuel_input_mw_lhv=fuel,
    )


def evaluate_heat_only_bypass(
    unit: str,
    heat_mwth: float,
    *,
    scenario_heat_cap_mwth: float,
) -> dict[str, float | str | None]:
    """Represent turbine-bypass heat-only operation without inventing fuel data.

    The bypass mode is documented qualitatively for Haapaniemi, but a
    quantitative heat-only maximum and its fuel curve are not established
    by the sources used here. Both therefore remain explicit scenario input
    or unknown rather than being inferred from the CHP rated point.
    """
    if not unit.strip():
        raise ValueError("unit must be non-empty")
    for name, value in (
        ("heat_mwth", heat_mwth),
        ("scenario_heat_cap_mwth", scenario_heat_cap_mwth),
    ):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{name} must be a finite non-negative number")
        if not math.isfinite(float(value)) or value < 0:
            raise ValueError(f"{name} must be a finite non-negative number")
    if heat_mwth > scenario_heat_cap_mwth:
        raise ValueError("heat_mwth exceeds the explicit heat-only scenario cap")
    return {
        "unit": unit,
        "mode": "heat_only_turbine_bypass",
        "heat_mwth": float(heat_mwth),
        "electric_power_mw": 0.0,
        "fuel_input_mw_lhv": None,
        "scenario_heat_cap_mwth": float(scenario_heat_cap_mwth),
    }


# These are source variants, not a reconciled current operating map.
# The January and October 2016 cards disagree materially; 2019 permit data
# introduce another configuration and a turbine-rating inconsistency.
HAAPANIEMI_2_2016_OCTOBER = ChpUnitRatedPoint(
    unit="Haapaniemi 2 (2016-10 source-card variant)",
    chp_heat_mwth=200.0,
    electric_power_mw=70.0,
    fuel_input_mw_lhv=280.0,
    supplementary_heat_recovery_mwth=50.0,
    source_date="2016-10",
    source_url="https://www.kuopionenergia.fi/wp-content/uploads/2016/10/Haapaniemi-2-tietokortti18102016.pdf",
    evidence_note="Published nominal point; not reconciled with the January 2016 card or 2019 permit.",
)

HAAPANIEMI_2_2016_JANUARY = ChpUnitRatedPoint(
    unit="Haapaniemi 2 (2016-01 source-card variant)",
    chp_heat_mwth=160.0,
    electric_power_mw=70.0,
    fuel_input_mw_lhv=245.0,
    source_date="2016-01",
    source_url="https://www.kuopionenergia.fi/wp-content/uploads/2016/01/Haapaniemi-2.pdf",
    evidence_note="Published point differs from the October 2016 card: 160 MWth and 245 MW fuel input.",
)

# Backward-compatible name retained for existing tests/callers. It refers
# specifically to the October 2016 variant, not a validated canonical point.
HAAPANIEMI_2_2016 = HAAPANIEMI_2_2016_OCTOBER

HAAPANIEMI_3_2016_CARD = ChpUnitRatedPoint(
    unit="Haapaniemi 3 (2016 source-card variant)",
    chp_heat_mwth=100.0,
    electric_power_mw=50.0,
    fuel_input_mw_lhv=159.0,
    source_date="2016",
    source_url="https://www.kuopionenergia.fi/wp-content/uploads/2016/01/Haapaniemi-3-tietokortti-003.pdf",
    evidence_note="Published source-card values; 2019 permit also lists 159 MW fuel input.",
)

HAAPANIEMI_3_HISTORICAL = ChpUnitRatedPoint(
    unit="Haapaniemi 3 (SaVE historical report variant)",
    chp_heat_mwth=100.0,
    electric_power_mw=50.0,
    fuel_input_mw_lhv=180.0,
    source_date="2017 report",
    source_url="https://www.kuopio.fi/uploads/sites/2/2024/06/save_loppuraportti.pdf",
    evidence_note="SaVE report reports 180 MW fuel input; differs from 159 MW source card and 2019 permit.",
)

# Raw 2019 permit evidence is intentionally not promoted to a single
# simulation point: it lists HP2 245 MW fuel input, 70 MW electric,
# 200 MW district heat plus 50 MW flue-gas recovery, while its prose
# separately describes an HP1 turbine as 29 MW back-pressure / 34 MW
# condensing. This requires operator clarification before reconciliation.
HAAPANIEMI_2_2019_PERMIT_EVIDENCE = {
    "source_date": "2019-07-05",
    "fuel_input_mw": 245.0,
    "electric_power_table_mw": 70.0,
    "district_heat_table_mwth": 200.0,
    "flue_gas_recovery_table_mwth": 50.0,
    "turbine_prose_backpressure_mw": 29.0,
    "turbine_prose_condensing_mw": 34.0,
    "source_url": "https://ylupa.avi.fi/api/v1/documents/attachment/6178458",
    "evidence_note": "Conflicting turbine rating within the permit document; do not reconcile without operator clarification.",
}
