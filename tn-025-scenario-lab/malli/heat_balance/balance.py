"""Deterministic one-interval heat dispatch, optional charging and storage discharge."""
from __future__ import annotations

import math
from collections.abc import Sequence

from core.types import HeatDispatch, HeatOffer, ParameterValue, Provenance
from heat.dispatch import dispatch_heat
from heat_balance.types import (
    HeatBalanceConfig,
    HeatBalanceResult,
    HeatStorageConfig,
    HeatStorageLedger,
)


_TOL = 1e-9


def _finite_number(name: str, value: object, *, minimum: float = 0.0) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite number")
    try:
        number = float(value)
    except (OverflowError, TypeError, ValueError):
        raise ValueError(f"{name} must be a finite number") from None
    if not math.isfinite(number) or number < minimum:
        raise ValueError(f"{name} must be finite and >= {minimum}")
    return number


def _parameter(name: str, parameter: object, unit: str) -> float:
    if not isinstance(parameter, ParameterValue):
        raise ValueError(f"{name} must be a ParameterValue")
    if parameter.unit != unit:
        raise ValueError(f"{name} must use unit {unit}")
    if not isinstance(parameter.provenance, Provenance):
        raise ValueError(f"{name} must have provenance")
    return _finite_number(name, parameter.value)


def _validate_offer(offer: object) -> HeatOffer:
    if not isinstance(offer, HeatOffer):
        raise ValueError("offers must contain HeatOffer values")
    if not isinstance(offer.source, str) or not offer.source.strip():
        raise ValueError("heat offer source must be a non-empty string")
    for field, value in (
        ("available_mwth", offer.available_mwth),
        ("electricity_mw_per_mwth", offer.electricity_mw_per_mwth),
        ("coupled_electricity_mw", offer.coupled_electricity_mw),
        ("fuel_mw_lhv", offer.fuel_mw_lhv),
    ):
        _finite_number(f"{offer.source}.{field}", value)
    if not isinstance(offer.provenance, Provenance):
        raise ValueError(f"{offer.source} must have provenance")
    if offer.available_mwth == 0 and (
        offer.coupled_electricity_mw > 0 or offer.fuel_mw_lhv > 0
    ):
        raise ValueError("zero-sized CHP offer cannot have coupled output")
    return offer


def _zero_within_tolerance(name: str, value: float) -> float:
    """Treat numerical residue within the contract tolerance as exact zero."""
    if abs(value) <= _TOL:
        return 0.0
    return _finite_number(name, value)


def _assert_close(name: str, actual: float, expected: float) -> None:
    if not math.isfinite(actual) or not math.isfinite(expected):
        raise ValueError(f"{name} must remain finite")
    if not math.isclose(actual, expected, rel_tol=0.0, abs_tol=_TOL):
        raise ValueError(f"{name} residual exceeds tolerance")


def _validate_config(config: object) -> tuple[float, float, float, float, float]:
    if not isinstance(config, HeatBalanceConfig):
        raise ValueError("config must be HeatBalanceConfig")

    if config.storage is None:
        if config.storage_charge_priority != ():
            raise ValueError("storage charge priority must be empty when storage is disabled")
        capacity = charge_power = discharge_power = loss_rate = 0.0
    else:
        if not isinstance(config.storage, HeatStorageConfig):
            raise ValueError("storage must be HeatStorageConfig")
        capacity = _parameter("energy_capacity", config.storage.energy_capacity, "MWhth")
        charge_power = _parameter("max_charge_power", config.storage.max_charge_power, "MWth")
        discharge_power = _parameter("max_discharge_power", config.storage.max_discharge_power, "MWth")
        loss_rate = _parameter("standing_loss_rate", config.storage.standing_loss_rate, "1/h")

    network_limit = (
        math.inf if config.network_acceptance_limit is None
        else _parameter("network_acceptance_limit", config.network_acceptance_limit, "MWth")
    )

    if not isinstance(config.storage_charge_priority, tuple):
        raise ValueError("storage_charge_priority must be a tuple")
    if any(not isinstance(name, str) or not name.strip()
           for name in config.storage_charge_priority):
        raise ValueError("storage charge priority names must be non-empty strings")
    if len(set(config.storage_charge_priority)) != len(config.storage_charge_priority):
        raise ValueError("duplicate storage charge priority")
    return capacity, charge_power, discharge_power, loss_rate, network_limit


def step_heat_balance(
    heat_demand_mwth: float,
    offers: Sequence[HeatOffer],
    priority: Sequence[str],
    duration_h: float = 1.0,
    *,
    config: HeatBalanceConfig,
    opening_storage_mwhth: float,
) -> HeatBalanceResult:
    """Calculate one interval without mutating inputs or retaining state."""
    demand = _finite_number("heat_demand_mwth", heat_demand_mwth)
    duration = _finite_number("duration_h", duration_h, minimum=0.0)
    if duration == 0.0:
        raise ValueError("duration_h must be positive")
    opening = _finite_number("opening_storage_mwhth", opening_storage_mwhth)

    capacity, charge_power, discharge_power, loss_rate, network_limit = _validate_config(config)

    if not isinstance(offers, Sequence) or isinstance(offers, (str, bytes)):
        raise ValueError("offers must be a sequence")
    offer_list = [_validate_offer(offer) for offer in offers]
    names = [offer.source for offer in offer_list]
    if len(set(names)) != len(names):
        raise ValueError("duplicate heat offer source")

    if not isinstance(priority, Sequence) or isinstance(priority, (str, bytes)):
        raise ValueError("priority must be a sequence")
    priority_list = list(priority)
    if any(not isinstance(name, str) for name in priority_list):
        raise ValueError("priority names must be strings")
    if len(priority_list) != len(set(priority_list)) or set(priority_list) != set(names):
        raise ValueError("priority must contain every offered source exactly once")

    charge_priority = config.storage_charge_priority
    if not set(charge_priority) <= set(names):
        raise ValueError("storage charge priority contains an unknown source")

    if config.storage is None:
        if opening != 0.0:
            raise ValueError("opening storage must be zero when storage is disabled")
    else:
        if opening > capacity:
            raise ValueError("opening storage exceeds energy capacity")
        if loss_rate * duration > 1.0:
            raise ValueError("standing loss rate × duration must not exceed one")

    # The existing heat module remains the sole direct-dispatch implementation.
    direct_target = min(demand, network_limit)
    direct_dispatch = dispatch_heat(direct_target, offer_list, priority_list, duration)
    direct = dict(direct_dispatch.delivered_by_source_mwth)
    available = {offer.source: float(offer.available_mwth) for offer in offer_list}
    ratio = {offer.source: float(offer.electricity_mw_per_mwth) for offer in offer_list}
    offer_by_name = {offer.source: offer for offer in offer_list}
    direct_total = _finite_number("direct_total", sum(direct.values()))
    # dispatch_heat can exceed demand by one or two ULPs when decimal offers
    # are summed. Use the contract's absolute tolerance for a zero residual.
    unmet_before_storage = _zero_within_tolerance(
        "unmet_before_storage", demand - direct_total
    )

    residual_by_source = {
        name: _zero_within_tolerance(
            f"{name}.residual_offer_mwth", available[name] - direct[name]
        )
        for name in names
    }
    base_rejected = dict(residual_by_source)
    direct_electricity = {
        name: direct[name] * ratio[name]
        for name in names
    }
    base = HeatDispatch(
        delivered_by_source_mwth=direct,
        rejected_by_source_mwth=base_rejected,
        unmet_heat_mwth=unmet_before_storage,
        heat_pump_electricity_mw=sum(direct_electricity.values()),
    )

    standing_loss = 0.0
    charge_by_source = {name: 0.0 for name in names}
    discharge_mwth = 0.0
    storage_ledger = None

    if config.storage is not None:
        loss_fraction = _finite_number("standing_loss_fraction", loss_rate * duration)
        if loss_fraction > 1.0:
            raise ValueError("standing loss rate × duration must not exceed one")
        standing_loss = _finite_number("standing_loss_mwhth", opening * loss_fraction)
        pre_charge_state = _finite_number("pre_charge_state", opening - standing_loss)
        if pre_charge_state < 0.0:
            raise ValueError("standing loss would make storage state negative")

        remaining_network_power = (
            math.inf if math.isinf(network_limit)
            else _zero_within_tolerance(
                "remaining_network_power",
                max(0.0, network_limit - direct_total),
            )
        )
        headroom_power = (capacity - pre_charge_state) / duration
        charge_request = min(charge_power, headroom_power, remaining_network_power)

        if charge_request > 0.0 and charge_priority:
            residual_offers = []
            for name in charge_priority:
                original = offer_by_name[name]
                residual = residual_by_source[name]
                fraction = residual / available[name] if available[name] > 0.0 else 0.0
                residual_offers.append(HeatOffer(
                    source=name,
                    available_mwth=residual,
                    provenance=original.provenance,
                    electricity_mw_per_mwth=ratio[name],
                    coupled_electricity_mw=original.coupled_electricity_mw * fraction,
                    fuel_mw_lhv=original.fuel_mw_lhv * fraction,
                ))
            charge_dispatch = dispatch_heat(
                charge_request, residual_offers, list(charge_priority), duration
            )
            charge_by_source.update(charge_dispatch.delivered_by_source_mwth)

        charge_energy = _finite_number(
            "charge_energy_mwhth", sum(charge_by_source.values()) * duration
        )
        # Bound discharge in energy units first. Computing E_pre / h and
        # multiplying the resulting power by h can overshoot E_pre by an ULP
        # for durations such as 1/3 h, producing a negative closing state.
        discharge_energy = _finite_number(
            "discharge_energy_mwhth",
            min(
                unmet_before_storage * duration,
                discharge_power * duration,
                pre_charge_state,
            ),
        )
        discharge_mwth = discharge_energy / duration
        if charge_energy > 0.0 and discharge_energy > 0.0:
            raise ValueError("storage cannot charge and discharge in the same interval")
        closing = _finite_number(
            "closing_storage_mwhth", pre_charge_state + charge_energy - discharge_energy
        )
        storage_ledger = HeatStorageLedger(
            opening_mwhth=opening,
            standing_loss_mwhth=standing_loss,
            charge_input_mwhth=charge_energy,
            discharge_output_mwhth=discharge_energy,
            closing_mwhth=closing,
        )
    else:
        charge_energy = 0.0
        discharge_energy = 0.0
        closing = 0.0

    rejected = {
        name: _zero_within_tolerance(
            f"{name}.rejected_mwth", residual_by_source[name] - charge_by_source[name]
        )
        for name in names
    }
    source_electricity = {
        name: _finite_number(
            f"{name}.source_electricity_mw",
            (direct[name] + charge_by_source[name]) * ratio[name],
        )
        for name in names
    }
    heat_pump_electricity = _finite_number(
        "heat_pump_electricity_mw", sum(source_electricity.values())
    )
    network_accepted = _finite_number(
        "network_accepted_mwth", direct_total + sum(charge_by_source.values())
    )
    unmet = _zero_within_tolerance(
        "unmet_heat_mwth", demand - direct_total - discharge_mwth
    )

    result = HeatBalanceResult(
        duration_h=duration,
        base=base,
        charge_by_source_mwth=charge_by_source,
        rejected_by_source_mwth=rejected,
        storage_discharge_mwth=discharge_mwth,
        unmet_heat_mwth=unmet,
        source_electricity_mw=source_electricity,
        heat_pump_electricity_mw=heat_pump_electricity,
        network_accepted_mwth=network_accepted,
        storage=storage_ledger,
    )

    # Validate the returned ledgers rather than silently clipping numerical errors.
    delivered = direct_total + discharge_mwth
    _assert_close("demand balance", demand, delivered + unmet)
    for name in names:
        _assert_close(
            f"source balance {name}",
            available[name],
            direct[name] + charge_by_source[name] + rejected[name],
        )
        if rejected[name] < -_TOL or charge_by_source[name] < -_TOL:
            raise ValueError("negative source flow")
    if network_accepted > network_limit + _TOL:
        raise ValueError("network acceptance limit exceeded")
    _assert_close(
        "source electricity",
        heat_pump_electricity,
        sum(source_electricity.values()),
    )
    if result.unmet_heat_mwth < -_TOL:
        raise ValueError("negative unmet heat")

    if storage_ledger is not None:
        if storage_ledger.closing_mwhth < -_TOL or storage_ledger.closing_mwhth > capacity + _TOL:
            raise ValueError("storage state outside capacity")
        if storage_ledger.charge_input_mwhth > charge_power * duration + _TOL:
            raise ValueError("storage charge power exceeded")
        if storage_ledger.discharge_output_mwhth > discharge_power * duration + _TOL:
            raise ValueError("storage discharge power exceeded")
        _assert_close(
            "storage balance",
            storage_ledger.closing_mwhth,
            opening - standing_loss + charge_energy - discharge_energy,
        )
        if charge_energy > 0.0 and discharge_energy > 0.0:
            raise ValueError("storage cannot charge and discharge in the same interval")

    total_offer_energy = _finite_number(
        "total_offer_energy_mwhth", sum(available.values()) * duration
    )
    total_rejected_energy = _finite_number(
        "total_rejected_energy_mwhth", sum(rejected.values()) * duration
    )
    closing_state = storage_ledger.closing_mwhth if storage_ledger else 0.0
    opening_state = opening if storage_ledger else 0.0
    _assert_close(
        "system energy balance",
        total_offer_energy,
        delivered * duration + (closing_state - opening_state)
        + standing_loss + total_rejected_energy,
    )
    return result
