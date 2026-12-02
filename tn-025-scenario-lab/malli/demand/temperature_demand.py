"""TN-025 demand module — temperature-driven heat and electricity demand.

Implements the demand module per:
- tn-025-scenario-lab/malli/demand/CONTRACT.md v0.1
- tn-025-scenario-lab/INTERFACE-CONTRACT.md v0.1

Architect decisions from PR #18 review (commit 8c09c1a7...):
- B1: Functions accept any complete, gap-free period in principle; the
  production-calibration default requires a full year (8760 or 8784 h).
  Shorter periods are rejected unless allow_partial_period=True is passed
  explicitly (test fixtures only).
- A1: Input is Sequence[HourlyInput]; no separate steps/temperatures lists.
- C1: Negative temperature coefficient is an error, not a fixable edge case.
- A5/F2: Default provenance: 1 015 600 MWh [O], 606 700 MWh [O],
  35 MW [A], 30 % [A], 17 °C [A]; all referencing S1-syotteet.md.
- D3/A4: Tests in malli/demand/test_demand.py. The module returns hourly
  powers (MW, MWth) only; energies are Σ(P × duration_h), computed by
  the caller (tests, later shared aggregation).

The module does not read electricity_price_eur_mwh, does not aggregate
15-minute data to hourly, and does not compute heat-pump electricity.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import timedelta
from types import MappingProxyType
from typing import Mapping, Sequence

from core.types import HourlyInput, Provenance, TimeStep


# ---------------------------------------------------------------------------
# Full-year validation (architect decision, PR #18 review fix)
# ---------------------------------------------------------------------------

#: Permitted full-year hour counts for production calibration.
_FULL_YEAR_HOURS: tuple[float, ...] = (8760.0, 8784.0)


# ---------------------------------------------------------------------------
# Default provenance (architect decision A5/F2, PR #18)
# ---------------------------------------------------------------------------

_DEFAULT_PROVENANCE: dict[str, Provenance] = {
    "heat_annual_mwh": Provenance(
        state="O",
        description=(
            "Toteutunut Kuopion kaukolämmön vuosienergia 1 015,6 GWh. "
            "Lähde: S1-syotteet.md."
        ),
    ),
    "heat_base_mw": Provenance(
        state="A",
        description=(
            "Kaukolämmön pohjakuorman mallinnusoletus 35 MWth. "
            "Lähde: S1-syotteet.md."
        ),
    ),
    "electricity_annual_mwh": Provenance(
        state="O",
        description=(
            "Toteutunut Kuopion nykyinen sähkön vuosienergia 606,7 GWh. "
            "Lähde: S1-syotteet.md."
        ),
    ),
    "electricity_temperature_share": Provenance(
        state="A",
        description=(
            "Sähkön lämpötilariippuvan osuuden mallinnusoletus 30 %. "
            "Lähde: S1-syotteet.md."
        ),
    ),
    "balance_temperature_c": Provenance(
        state="A",
        description=(
            "Tasapainolämpötilan mallinnusoletus 17 °C. "
            "Lähde: S1-syotteet.md."
        ),
    ),
}


# ---------------------------------------------------------------------------
# Datatypes
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class DemandPoint:
    """One hourly demand point. Powers in MW / MWth.

    Energies are not stored; the caller computes them as
    ``power * step.duration_h`` per the architect decision D3/A4.
    """

    step: TimeStep
    heat_demand_mwth: float
    electricity_demand_mw: float

    def __post_init__(self) -> None:
        if self.heat_demand_mwth < 0 or self.electricity_demand_mw < 0:
            raise ValueError("Demand cannot be negative")


@dataclass(frozen=True)
class DemandCalibration:
    """Result of :func:`calibrate_demand`."""

    balance_temperature_c: float
    heat_base_mwth: float
    heat_coefficient_mwth_per_c: float
    electricity_base_mw: float
    electricity_coefficient_mw_per_c: float
    calibration_hours: float
    heat_annual_mwh_target: float
    electricity_annual_mwh_target: float
    degree_hours_sum_c_h: float
    provenance: Mapping[str, Provenance]


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _validate_inputs(inputs: Sequence[HourlyInput]) -> None:
    if not inputs:
        raise ValueError("Input sequence is empty")
    prev_end = None
    for i, h in enumerate(inputs):
        t = h.temperature_c
        if t is None:
            raise ValueError(f"Missing temperature at index {i}")
        if not math.isfinite(t):
            raise ValueError(f"Non-finite temperature at index {i}: {t!r}")
        step = h.step
        if prev_end is not None:
            delta_seconds = (step.start_utc - prev_end).total_seconds()
            if delta_seconds > 1e-6:
                raise ValueError(
                    f"Timestamp gap at index {i}: {delta_seconds / 3600.0} h"
                )
            if delta_seconds < -1e-6:
                raise ValueError(
                    f"Duplicate or overlapping timestamp at index {i}"
                )
        prev_end = step.start_utc + timedelta(hours=step.duration_h)


def _validate_full_year(total_hours: float) -> None:
    """Reject periods whose total duration is not a full year."""
    for h in _FULL_YEAR_HOURS:
        if abs(total_hours - h) < 1e-6:
            return
    raise ValueError(
        f"Production calibration requires a full year "
        f"(8760 or 8784 h); got {total_hours} h. "
        f"Pass allow_partial_period=True for short test fixtures."
    )


def _check_nonneg_finite(name: str, value: float) -> None:
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite, got {value!r}")
    if value < 0:
        raise ValueError(f"{name} must be non-negative, got {value!r}")


def _check_finite(name: str, value: float) -> None:
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite, got {value!r}")


def _provenance_for(name: str, value: float, default: float) -> Provenance:
    if value == default:
        return _DEFAULT_PROVENANCE[name]
    return Provenance(
        state="A",
        description=(
            f"Rakentajan yliajo: {name}={value!r} (oletus {default!r}). "
            f"Lähde tarkistettava ennen tuotantokäyttöä; oletus: S1-syotteet.md."
        ),
    )


# ---------------------------------------------------------------------------
# Public functions
# ---------------------------------------------------------------------------

def calibrate_demand(
    inputs: Sequence[HourlyInput],
    heat_annual_mwh: float = 1_015_600.0,
    heat_base_mw: float = 35.0,
    electricity_annual_mwh: float = 606_700.0,
    electricity_temperature_share: float = 0.30,
    balance_temperature_c: float = 17.0,
    allow_partial_period: bool = False,
) -> DemandCalibration:
    """Calibrate heat and electricity profiles to the given annual energies.

    By default, the input must cover a full year (8760 or 8784 h). Pass
    ``allow_partial_period=True`` only for unit-test fixtures or explicit
    sub-period analyses; the default reflects production intent.
    """
    inputs = list(inputs)
    _validate_inputs(inputs)
    _check_nonneg_finite("heat_annual_mwh", heat_annual_mwh)
    _check_nonneg_finite("heat_base_mw", heat_base_mw)
    _check_nonneg_finite("electricity_annual_mwh", electricity_annual_mwh)
    _check_nonneg_finite(
        "electricity_temperature_share", electricity_temperature_share
    )
    _check_finite("balance_temperature_c", balance_temperature_c)
    if electricity_temperature_share > 1.0:
        raise ValueError(
            "electricity_temperature_share must be in [0, 1], got "
            f"{electricity_temperature_share!r}"
        )

    total_hours = sum(h.step.duration_h for h in inputs)
    if not allow_partial_period:
        _validate_full_year(total_hours)

    degree_hours = sum(
        max(0.0, balance_temperature_c - h.temperature_c) * h.step.duration_h
        for h in inputs
    )

    # Heat calibration
    base_heat_energy = heat_base_mw * total_hours
    if base_heat_energy > heat_annual_mwh:
        raise ValueError(
            f"Heat base-load energy ({base_heat_energy} MWhth) exceeds "
            f"heat annual energy target ({heat_annual_mwh} MWhth); "
            f"negative temperature coefficient not permitted."
        )
    if degree_hours <= 0:
        if heat_annual_mwh > base_heat_energy:
            raise ValueError(
                "Degree-hour sum is zero but heat annual energy exceeds "
                "base-load energy; cannot solve for heat coefficient."
            )
        heat_coeff = 0.0
    else:
        heat_coeff = (heat_annual_mwh - base_heat_energy) / degree_hours

    # Electricity calibration
    base_elec = (
        (1.0 - electricity_temperature_share)
        * electricity_annual_mwh
        / total_hours
    )
    temp_dep_energy = electricity_temperature_share * electricity_annual_mwh
    if degree_hours <= 0:
        if temp_dep_energy > 0:
            raise ValueError(
                "Degree-hour sum is zero but electricity temperature-"
                "dependent energy is positive; cannot solve for "
                "electricity coefficient."
            )
        elec_coeff = 0.0
    else:
        elec_coeff = temp_dep_energy / degree_hours

    provenance = MappingProxyType(
        {
            "heat_annual_mwh": _provenance_for(
                "heat_annual_mwh", heat_annual_mwh, 1_015_600.0
            ),
            "heat_base_mw": _provenance_for(
                "heat_base_mw", heat_base_mw, 35.0
            ),
            "electricity_annual_mwh": _provenance_for(
                "electricity_annual_mwh", electricity_annual_mwh, 606_700.0
            ),
            "electricity_temperature_share": _provenance_for(
                "electricity_temperature_share",
                electricity_temperature_share,
                0.30,
            ),
            "balance_temperature_c": _provenance_for(
                "balance_temperature_c", balance_temperature_c, 17.0
            ),
        }
    )

    return DemandCalibration(
        balance_temperature_c=balance_temperature_c,
        heat_base_mwth=heat_base_mw,
        heat_coefficient_mwth_per_c=heat_coeff,
        electricity_base_mw=base_elec,
        electricity_coefficient_mw_per_c=elec_coeff,
        calibration_hours=total_hours,
        heat_annual_mwh_target=heat_annual_mwh,
        electricity_annual_mwh_target=electricity_annual_mwh,
        degree_hours_sum_c_h=degree_hours,
        provenance=provenance,
    )


def calculate_demand(
    inputs: Sequence[HourlyInput],
    calibration: DemandCalibration,
) -> list[DemandPoint]:
    """Produce hourly heat and electricity demand from a calibration.

    No period-length check is performed here: ``calculate_demand`` applies
    an existing calibration to whatever inputs it is given. Full-year
    validation belongs to the calibration step only.
    """
    inputs = list(inputs)
    _validate_inputs(inputs)
    points: list[DemandPoint] = []
    balance = calibration.balance_temperature_c
    for h in inputs:
        x = max(0.0, balance - h.temperature_c)
        heat = (
            calibration.heat_base_mwth
            + calibration.heat_coefficient_mwth_per_c * x
        )
        elec = (
            calibration.electricity_base_mw
            + calibration.electricity_coefficient_mw_per_c * x
        )
        points.append(
            DemandPoint(
                step=h.step,
                heat_demand_mwth=heat,
                electricity_demand_mw=elec,
            )
        )
    return points


def calibrate_and_calculate(
    inputs: Sequence[HourlyInput],
    heat_annual_mwh: float = 1_015_600.0,
    heat_base_mw: float = 35.0,
    electricity_annual_mwh: float = 606_700.0,
    electricity_temperature_share: float = 0.30,
    balance_temperature_c: float = 17.0,
    allow_partial_period: bool = False,
) -> tuple[DemandCalibration, list[DemandPoint]]:
    """Convenience wrapper: calibrate then calculate on the same inputs."""
    calibration = calibrate_demand(
        inputs,
        heat_annual_mwh=heat_annual_mwh,
        heat_base_mw=heat_base_mw,
        electricity_annual_mwh=electricity_annual_mwh,
        electricity_temperature_share=electricity_temperature_share,
        balance_temperature_c=balance_temperature_c,
        allow_partial_period=allow_partial_period,
    )
    points = calculate_demand(inputs, calibration)
    return calibration, points
