"""Immutable configuration and result types for the heat-balance module."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Optional, Tuple

from core.types import HeatDispatch, ParameterValue


@dataclass(frozen=True)
class HeatStorageConfig:
    energy_capacity: ParameterValue
    max_charge_power: ParameterValue
    max_discharge_power: ParameterValue
    standing_loss_rate: ParameterValue


@dataclass(frozen=True)
class HeatBalanceConfig:
    # None means explicitly disabled, not unknown.
    storage: Optional[HeatStorageConfig]
    network_acceptance_limit: Optional[ParameterValue]
    storage_charge_priority: Tuple[str, ...] = ()


@dataclass(frozen=True)
class HeatStorageLedger:
    opening_mwhth: float
    standing_loss_mwhth: float
    charge_input_mwhth: float
    discharge_output_mwhth: float
    closing_mwhth: float


@dataclass(frozen=True)
class HeatBalanceResult:
    duration_h: float
    base: HeatDispatch
    charge_by_source_mwth: Mapping[str, float]
    rejected_by_source_mwth: Mapping[str, float]
    storage_discharge_mwth: float
    unmet_heat_mwth: float
    source_electricity_mw: Mapping[str, float]
    heat_pump_electricity_mw: float
    network_accepted_mwth: float
    storage: Optional[HeatStorageLedger]
