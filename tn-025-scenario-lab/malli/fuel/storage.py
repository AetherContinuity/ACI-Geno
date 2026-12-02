# fuel/storage.py
"""Yhden polttoainevaraston täydennys ja kulutus aikavälillä."""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Mapping, Optional

from core.types import FuelState, Provenance


def _require_finite(name: str, value: float) -> None:
    if not isfinite(value):
        raise ValueError(f"{name} must be finite")


@dataclass(frozen=True)
class StorageConfig:
    fuel_name: str
    capacity_mwh_lhv: float
    delivery_rate_mwh_per_h: float
    provenance: Mapping[str, Provenance]

    def __post_init__(self) -> None:
        if not isinstance(self.fuel_name, str) or not self.fuel_name.strip():
            raise ValueError("fuel_name must not be empty")
        _require_finite("capacity_mwh_lhv", self.capacity_mwh_lhv)
        _require_finite(
            "delivery_rate_mwh_per_h", self.delivery_rate_mwh_per_h
        )
        if self.capacity_mwh_lhv < 0.0:
            raise ValueError("capacity_mwh_lhv cannot be negative")
        if self.delivery_rate_mwh_per_h < 0.0:
            raise ValueError("delivery_rate_mwh_per_h cannot be negative")


def delivery_rate(trucks_per_h: float, truck_mwh_lhv: float) -> float:
    _require_finite("trucks_per_h", trucks_per_h)
    _require_finite("truck_mwh_lhv", truck_mwh_lhv)
    if trucks_per_h < 0.0 or truck_mwh_lhv < 0.0:
        raise ValueError("delivery rate inputs cannot be negative")
    return float(trucks_per_h * truck_mwh_lhv)


def step_storage(
    opening_mwh_lhv: float,
    requested_mw_lhv: float,
    config: StorageConfig,
    duration_h: float = 1.0,
) -> StorageStep:
    _require_finite("opening_mwh_lhv", opening_mwh_lhv)
    _require_finite("requested_mw_lhv", requested_mw_lhv)
    _require_finite("duration_h", duration_h)

    if opening_mwh_lhv < 0.0:
        raise ValueError("opening_mwh_lhv cannot be negative")
    if requested_mw_lhv < 0.0:
        raise ValueError("requested_mw_lhv cannot be negative")
    if duration_h <= 0.0:
        raise ValueError("duration_h must be positive")
    if opening_mwh_lhv > config.capacity_mwh_lhv:
        raise ValueError("opening_mwh_lhv cannot exceed capacity")

    deliveries = min(
        config.delivery_rate_mwh_per_h * duration_h,
        config.capacity_mwh_lhv - opening_mwh_lhv,
    )
    available = opening_mwh_lhv + deliveries
    requested = requested_mw_lhv * duration_h
    consumption = min(requested, available)
    closing = (
        0.0 if consumption == available else available - consumption
    )
    served_fraction = (
        0.0 if requested == 0.0 else consumption / requested
    )

    if consumption > 0.0 and closing == 0.0:
        depleted_offset_h: Optional[float] = (
            consumption / requested_mw_lhv
        )
    else:
        depleted_offset_h = None

    state = FuelState(
        fuel_name=config.fuel_name,
        opening_mwh_lhv=opening_mwh_lhv,
        deliveries_mwh_lhv=deliveries,
        consumption_mwh_lhv=consumption,
        closing_mwh_lhv=closing,
    )
    return StorageStep(
        state=state,
        requested_mwh_lhv=requested,
        served_fraction=served_fraction,
        depleted_offset_h=depleted_offset_h,
    )


@dataclass(frozen=True)
class StorageStep:
    state: FuelState
    requested_mwh_lhv: float
    served_fraction: float
    depleted_offset_h: Optional[float]
