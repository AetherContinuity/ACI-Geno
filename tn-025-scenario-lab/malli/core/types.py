"""TN-025 modular core shared data contracts.

Only standard-library types. Power is MW, interval energy is MWh.
Timestamps are UTC interval starts.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Mapping, Optional, Tuple


VALID_CLASSES = {"O", "P", "S", "A", "H", "?"}


@dataclass(frozen=True)
class Provenance:
    state: str
    description: str
    source_url: Optional[str] = None
    locator: Optional[str] = None
    uncertainty: Optional[str] = None

    def __post_init__(self) -> None:
        if self.state not in VALID_CLASSES:
            raise ValueError(f"Unknown provenance state: {self.state}")
        if not self.description.strip():
            raise ValueError("Provenance description must not be empty")


@dataclass(frozen=True)
class ParameterValue:
    value: float
    unit: str
    provenance: Provenance

    def __post_init__(self) -> None:
        if not self.unit.strip():
            raise ValueError("Parameter unit must not be empty")


@dataclass(frozen=True)
class TimeStep:
    start_utc: datetime
    duration_h: float = 1.0

    def __post_init__(self) -> None:
        if self.start_utc.tzinfo is None or self.start_utc.utcoffset() is None:
            raise ValueError("start_utc must be timezone-aware")
        if self.start_utc.utcoffset().total_seconds() != 0:
            raise ValueError("start_utc must be expressed in UTC")
        if not math.isfinite(self.duration_h):
            raise ValueError("duration_h must be finite and positive")
        if self.duration_h <= 0:
            raise ValueError("duration_h must be finite and positive")


@dataclass(frozen=True)
class HourlyInput:
    step: TimeStep
    temperature_c: Optional[float]
    electricity_price_eur_mwh: Optional[float]
    external_constraints: Mapping[str, float] = field(default_factory=dict)


@dataclass(frozen=True)
class Demand:
    electricity_mw: float
    heat_mwth: float

    def __post_init__(self) -> None:
        if self.electricity_mw < 0 or self.heat_mwth < 0:
            raise ValueError("Demand cannot be negative")


@dataclass(frozen=True)
class HeatOffer:
    source: str
    available_mwth: float
    provenance: Provenance
    electricity_mw_per_mwth: float = 0.0
    coupled_electricity_mw: float = 0.0
    fuel_mw_lhv: float = 0.0

    def __post_init__(self) -> None:
        if not self.source.strip():
            raise ValueError("Heat source name must not be empty")
        if min(self.available_mwth, self.electricity_mw_per_mwth,
               self.coupled_electricity_mw, self.fuel_mw_lhv) < 0:
            raise ValueError("Offer values cannot be negative")


@dataclass(frozen=True)
class HeatDispatch:
    delivered_by_source_mwth: Mapping[str, float]
    rejected_by_source_mwth: Mapping[str, float]
    unmet_heat_mwth: float
    heat_pump_electricity_mw: float

    def __post_init__(self) -> None:
        values = list(self.delivered_by_source_mwth.values())
        values += list(self.rejected_by_source_mwth.values())
        if min(values + [self.unmet_heat_mwth,
                         self.heat_pump_electricity_mw]) < 0:
            raise ValueError("Dispatch values cannot be negative")


@dataclass(frozen=True)
class PowerLedger:
    generation_mw: Mapping[str, float]
    demand_mw: Mapping[str, float]
    imports_mw: float = 0.0
    exports_mw: float = 0.0
    unserved_mw: float = 0.0

    @property
    def generation_total_mw(self) -> float:
        return sum(self.generation_mw.values())

    @property
    def demand_total_mw(self) -> float:
        return sum(self.demand_mw.values())

    @property
    def residual_mw(self) -> float:
        return (self.generation_total_mw + self.imports_mw
                - self.exports_mw - self.demand_total_mw
                + self.unserved_mw)


@dataclass(frozen=True)
class FuelState:
    fuel_name: str
    opening_mwh_lhv: float
    deliveries_mwh_lhv: float
    consumption_mwh_lhv: float
    closing_mwh_lhv: float

    @property
    def residual_mwh(self) -> float:
        return (self.opening_mwh_lhv + self.deliveries_mwh_lhv
                - self.consumption_mwh_lhv - self.closing_mwh_lhv)


@dataclass(frozen=True)
class HourResult:
    step: TimeStep
    demand: Demand
    heat: HeatDispatch
    power: PowerLedger
    fuel: Tuple[FuelState, ...] = ()
    co2_t: Mapping[str, float] = field(default_factory=dict)
    diagnostics: Tuple[str, ...] = ()
