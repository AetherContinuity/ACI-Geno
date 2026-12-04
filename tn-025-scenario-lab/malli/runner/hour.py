"""TN-025 one-step and time-series coordinator."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
import math
from typing import Callable, Mapping, Optional, Sequence

from core.types import Demand, HourResult, HourlyInput, PowerLedger
from demand.temperature_demand import DemandCalibration, DemandPoint, calculate_demand
from heat.dispatch import chp_coupled, dispatch_heat
from fuel.storage import step_storage

FuelStep = Callable[..., object]


@dataclass(frozen=True)
class HourOutcome:
    result: HourResult
    storage_closing_mwh_lhv: Mapping[str, float]
    depleted_offset_h: Mapping[str, float]


@dataclass(frozen=True)
class SeriesResult:
    hours: tuple[HourResult, ...]
    first_depletion_utc: Mapping[str, Optional[datetime]]
    closing_storage_mwh_lhv: Mapping[str, float]


def _finite(name: str, value: float) -> None:
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")


def _add_unique(target: dict[str, float], name: str, value: float) -> None:
    if name in target:
        raise ValueError(f"Duplicate ledger key: {name}")
    _finite(name, value)
    if value < 0:
        raise ValueError(f"{name} cannot be negative")
    target[name] = value


def _resolve_fuel_step(fuel_step: Optional[FuelStep], has_storages: bool) -> Optional[FuelStep]:
    if not has_storages:
        return fuel_step
    if fuel_step is not None:
        return fuel_step
    return step_storage


def run_hour(
    inp: HourlyInput,
    demand: DemandPoint,
    scenario,
    storage_opening_mwh_lhv: Mapping[str, float],
    fuel_step: Optional[FuelStep] = None,
) -> HourOutcome:
    """Run one interval. fuel_step is injectable for deterministic tests."""
    if demand.step != inp.step:
        raise ValueError("demand.step must equal inp.step")
    duration_h = inp.step.duration_h
    _finite("duration_h", duration_h)
    if duration_h <= 0:
        raise ValueError("duration_h must be positive")

    price_bound = any(
        spec.enabled and spec.price_max_eur_mwh is not None
        for spec in scenario.heat_sources
    ) or any(spec.enabled for spec in scenario.gas_engines)
    if price_bound:
        price = inp.electricity_price_eur_mwh
        if price is None or not math.isfinite(price):
            raise ValueError("A finite electricity price is required by an enabled price-bound source")

    offers = []
    available_by_source: dict[str, float] = {}
    offer_by_source = {}
    for spec in scenario.heat_sources:
        if spec.capacity_mwth < 0 or spec.electricity_mw_per_mwth < 0:
            raise ValueError(f"Negative heat source parameter: {spec.name}")
        if spec.coupled_electricity_mw_per_mwth < 0 or spec.linked_load_mw < 0:
            raise ValueError(f"Negative coupled or linked load parameter: {spec.name}")
        available = spec.capacity_mwth if spec.enabled else 0.0
        if spec.enabled and spec.price_max_eur_mwh is not None:
            available = available if inp.electricity_price_eur_mwh <= spec.price_max_eur_mwh else 0.0
        from core.types import HeatOffer
        offer = HeatOffer(
            source=spec.name,
            available_mwth=available,
            provenance=spec.provenance,
            electricity_mw_per_mwth=spec.electricity_mw_per_mwth,
            coupled_electricity_mw=spec.coupled_electricity_mw_per_mwth * available,
            fuel_mw_lhv=0.0,
        )
        offers.append(offer)
        offer_by_source[spec.name] = offer
        available_by_source[spec.name] = available

    priority = [spec.name for spec in scenario.heat_sources]
    heat = dispatch_heat(demand.heat_demand_mwth, offers, priority, duration_h)

    source_electricity: dict[str, float] = {}
    for spec in scenario.heat_sources:
        delivered = heat.delivered_by_source_mwth[spec.name]
        source_electricity[spec.name] = delivered * spec.electricity_mw_per_mwth
    hp_and_boiler_electricity = sum(source_electricity.values())
    if abs(hp_and_boiler_electricity - heat.heat_pump_electricity_mw) > 1e-9:
        raise ValueError("HeatDispatch electricity does not match source-level electricity")

    generation: dict[str, float] = {}
    for spec in scenario.heat_sources:
        if offer_by_source[spec.name].coupled_electricity_mw > 0:
            electric, _ = chp_coupled(
                offer_by_source[spec.name],
                heat.delivered_by_source_mwth[spec.name],
            )
            _add_unique(generation, spec.name, electric)

    requested_by_fuel: dict[str, float] = {}
    engine_by_fuel = {}
    for engine in scenario.gas_engines:
        if engine.fuel_name in engine_by_fuel:
            raise ValueError(f"Multiple gas engines use the same storage: {engine.fuel_name}")
        engine_by_fuel[engine.fuel_name] = engine
        requested_by_fuel[engine.fuel_name] = (
            engine.fuel_mw_lhv
            if engine.enabled and inp.electricity_price_eur_mwh >= engine.price_min_eur_mwh
            else 0.0
        )

    storage_configs = {storage.fuel_name: storage for storage in scenario.storages}
    if len(storage_configs) != len(scenario.storages):
        raise ValueError("Duplicate fuel storage name")
    unknown_fuels = set(requested_by_fuel) - set(storage_configs)
    if unknown_fuels:
        raise ValueError(f"Gas engine has no matching storage: {sorted(unknown_fuels)}")
    if set(storage_opening_mwh_lhv) - set(storage_configs):
        raise ValueError("Opening balance supplied for unknown storage")
    stepper = _resolve_fuel_step(fuel_step, bool(storage_configs))

    fuel_states = []
    closing: dict[str, float] = {}
    depleted: dict[str, float] = {}
    for fuel_name, storage in storage_configs.items():
        if fuel_name not in storage_opening_mwh_lhv:
            raise ValueError(f"Missing opening storage balance: {fuel_name}")
        opening = storage_opening_mwh_lhv[fuel_name]
        requested_mw = requested_by_fuel.get(fuel_name, 0.0)
        storage_result = stepper(opening, requested_mw, storage, duration_h)
        state = storage_result.state
        fuel_states.append(state)
        closing[fuel_name] = state.closing_mwh_lhv
        offset = storage_result.depleted_offset_h
        if offset is not None:
            depleted[fuel_name] = offset
        engine = engine_by_fuel.get(fuel_name)
        if engine is not None:
            _add_unique(
                generation,
                engine.name,
                engine.electricity_mw * storage_result.served_fraction,
            )

    power_demand: dict[str, float] = {}
    _add_unique(power_demand, "kuopio_peruskuorma", demand.electricity_demand_mw)
    for load in scenario.loads:
        _add_unique(power_demand, load.name, load.electricity_mw)
    for spec in scenario.heat_sources:
        if available_by_source[spec.name] > 0 and spec.linked_load_mw > 0:
            _add_unique(power_demand, spec.name + "_linked_load", spec.linked_load_mw)
        if source_electricity[spec.name] > 0:
            _add_unique(power_demand, spec.name + "_sahko", source_electricity[spec.name])

    generation_total = sum(generation.values())
    demand_total = sum(power_demand.values())
    imports = max(0.0, demand_total - generation_total)
    exports = max(0.0, generation_total - demand_total)
    power = PowerLedger(
        generation_mw=generation,
        demand_mw=power_demand,
        imports_mw=imports,
        exports_mw=exports,
        unserved_mw=0.0,
    )
    if abs(power.residual_mw) > 1e-6:
        raise ValueError(f"Power balance residual exceeds tolerance: {power.residual_mw}")

    diagnostics = tuple(
        f"depleted:{name}:{offset}"
        for name, offset in depleted.items()
    )
    result = HourResult(
        step=inp.step,
        demand=Demand(demand.electricity_demand_mw, demand.heat_demand_mwth),
        heat=heat,
        power=power,
        fuel=tuple(fuel_states),
        co2_t={},
        diagnostics=diagnostics,
    )
    heat_residual = (
        demand.heat_demand_mwth
        - sum(heat.delivered_by_source_mwth.values())
        - heat.unmet_heat_mwth
    )
    if abs(heat_residual) > 1e-6:
        raise ValueError(f"Heat balance residual exceeds tolerance: {heat_residual}")
    for state in fuel_states:
        if abs(state.residual_mwh) > 1e-6 or state.closing_mwh_lhv < 0:
            raise ValueError(f"Fuel balance invalid for {state.fuel_name}")
    return HourOutcome(result, closing, depleted)


def run_series(
    inputs: Sequence[HourlyInput],
    calibration: DemandCalibration,
    scenario,
    fuel_step: Optional[FuelStep] = None,
) -> SeriesResult:
    """Apply one calibration to a sequence and carry every storage forward."""
    inputs = tuple(inputs)
    demand_points = calculate_demand(inputs, calibration)
    if len(inputs) != len(demand_points):
        raise ValueError("Demand output length does not match input length")
    opening = dict(scenario.initial_storage_mwh_lhv)
    first_depletion: dict[str, Optional[datetime]] = {
        storage.fuel_name: None for storage in scenario.storages
    }
    outcomes = []
    for inp, point in zip(inputs, demand_points):
        outcome = run_hour(inp, point, scenario, opening, fuel_step=fuel_step)
        for fuel_name, offset in outcome.depleted_offset_h.items():
            if first_depletion[fuel_name] is None:
                first_depletion[fuel_name] = inp.step.start_utc + timedelta(hours=offset)
        opening = dict(outcome.storage_closing_mwh_lhv)
        outcomes.append(outcome.result)
    return SeriesResult(tuple(outcomes), first_depletion, opening)
