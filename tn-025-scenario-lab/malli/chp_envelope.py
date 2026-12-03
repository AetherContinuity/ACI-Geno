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


# Dated source values. H2's 50 MWth flue-gas recovery is separate from the
# 200 MWth / 70 MWe back-pressure turbine nominal point.
HAAPANIEMI_2_2016 = ChpUnitRatedPoint(
    unit="Haapaniemi 2 (2016 source card)",
    chp_heat_mwth=200.0,
    electric_power_mw=70.0,
    fuel_input_mw_lhv=280.0,
    supplementary_heat_recovery_mwth=50.0,
)

# H3 figures are from the Kuopio SaVE report's historical plant description.
HAAPANIEMI_3_HISTORICAL = ChpUnitRatedPoint(
    unit="Haapaniemi 3 (historical source values)",
    chp_heat_mwth=100.0,
    electric_power_mw=50.0,
    fuel_input_mw_lhv=180.0,
)
