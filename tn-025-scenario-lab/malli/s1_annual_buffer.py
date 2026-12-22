"""S1-vuosiajo suuren lämpövaraston tarkasteluun (22.12.2026).

Laajennettu kopio s1_annual.run_annual_s1:stä. Alkuperäinen tiedosto on lukittu
koemanifesteihin (git blob), joten sitä ei muuteta. Oletusparametreilla tämä
toistaa run_annual_s1:n tulokset (testi test_s1_annual_buffer).
Taustalla OGAS3 katselmoinnit/tn025-malli-kasittely-2026-12-22.md.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import math
from typing import Sequence
from zoneinfo import ZoneInfo

from core.types import HeatOffer, ParameterValue, Provenance
from demand.temperature_demand import DemandPoint
from s1_hourly import (
    HAAPANIEMI_SOURCE,
    HEAT_CENTRES_SOURCE,
    KUOPIO_PRIORITY,
    balance_s1_hour,
    kuopio_storage_config,
    kuopio_upper_bound_offers,
)

SMR_SOURCE = "smr_lampo"
# Haapaniemen sähkö / lämpö 2024: Kuopion Energian sähköntuotanto 195,7 GWh / Haapaniemen
# kaukolämpö 985 GWh (vuosikertomus 2024, TN-025 rekisteri L22). Vakio suhde on yksinkertaistus:
# yksiköiden välinen jako, osakuorma ja menoveden lämpötila eivät ole mukana (katselmointi 22.12.2026, löydös 14).
HAAPANIEMI_POWER_TO_HEAT_2024 = 195.7 / 985.0


KUOPIO_TIMEZONE = ZoneInfo("Europe/Helsinki")


@dataclass(frozen=True)
class AnnualBufferSummary:
    interval_count: int
    annual_heat_demand_mwhth: float
    peak_demand_mwth: float
    peak_timestamp_utc: str
    haapaniemi_heat_mwhth: float
    heat_centres_heat_mwhth: float
    heat_centres_active_hours: int
    heat_centres_peak_mwth: float
    unmet_heat_mwhth: float
    unmet_heat_hours: int
    peak_unmet_mwth: float
    storage_charge_mwhth: float
    storage_discharge_mwhth: float
    storage_charge_hours: int
    storage_charge_peak_mwth: float
    storage_discharge_hours: int
    storage_max_soc_mwhth: float
    storage_final_soc_mwhth: float
    # 22.12.2026 lisäykset (katselmointi tn025-malli): vuositase ja CHP-sähkö.
    # haapaniemi_heat_mwhth yllä on SUORA toimitus kysyntään; kokonaislämpö = suora + lataus.
    haapaniemi_charge_mwhth: float = 0.0
    haapaniemi_total_heat_mwhth: float = 0.0
    chp_electricity_mwhe: float = 0.0
    chp_power_to_heat: float = 0.0
    smr_delivered_mwhth: float = 0.0
    smr_charge_mwhth: float = 0.0
    smr_rejected_mwhth: float = 0.0
    rejected_heat_mwhth: float = 0.0
    storage_loss_mwhth: float = 0.0
    storage_opening_soc_mwhth: float = 0.0
    storage_displacement_mwhth: float = 0.0
    storage_min_soc_mwhth: float = 0.0
    annual_balance_residual_mwhth: float = 0.0

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def _nonnegative_finite(name: str, value: float | None) -> float | None:
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite non-negative number")
    number = float(value)
    if not math.isfinite(number) or number < 0:
        raise ValueError(f"{name} must be a finite non-negative number")
    return number


def _validate_local_charge_hours(
    hours: Sequence[int] | None,
) -> frozenset[int] | None:
    if hours is None:
        return None
    selected = tuple(hours)
    if any(
        isinstance(hour, bool) or not isinstance(hour, int) or not 0 <= hour <= 23
        for hour in selected
    ):
        raise ValueError("storage_charge_allowed_hours_local must contain integers 0..23")
    return frozenset(selected)


def run_annual_s1_buffer(
    demand_points: Sequence[DemandPoint],
    *,
    charge_surplus_from_haapaniemi: bool = False,
    haapaniemi_offer_mwth: float | None = None,
    heat_centres_offer_mwth: float | None = None,
    storage_charge_power_mwth: float | None = None,
    storage_charge_energy_limit_mwhth: float | None = None,
    storage_charge_allowed_hours_local: Sequence[int] | None = None,
    haapaniemi_surplus_available_mwth: float | None = None,
    storage_energy_capacity_mwhth: float | None = None,
    storage_discharge_power_mwth: float | None = None,
    storage_standing_loss_per_h: float | None = None,
    opening_storage_mwhth: float = 0.0,
    smr_offer_mwth: float = 0.0,
    charge_from_smr: bool = True,
    displace_heat_centres_from_storage: bool = False,
    storage_reserve_mwhth: float = 0.0,
    chp_power_to_heat: float = HAAPANIEMI_POWER_TO_HEAT_2024,
) -> AnnualBufferSummary:
    """Run sequential intervals; carry each closing store state into the next.

    Surplus charging is an idealized opportunity. Optional charge-power,
    cumulative-charge-energy and local-clock charging-window limits are
    explicit hypothetical [A] constraints. The local-clock window uses
    Europe/Helsinki, including daylight-saving transitions.

    22.12.2026 additions (all default to the previous behaviour):
    - opening_storage_mwhth: explicit opening state of charge.
    - smr_offer_mwth: flat heat-only SMR offer, first in dispatch order. Its
      surplus charges the store when charge_from_smr is True; the remainder is
      reported as rejected SMR heat.
    - displace_heat_centres_from_storage: the store also discharges to replace
      heat-centre production, but only down to storage_reserve_mwhth. A true
      heat deficit may still use the whole store; the reserve is held back from
      cost displacement, not from supply security.
    - chp_power_to_heat: CHP electricity = (direct + charged Haapaniemi heat)
      x ratio. Default is the 2024 operator ratio; a constant-ratio simplification.
    """
    if not demand_points:
        raise ValueError("demand_points must not be empty")
    haapaniemi_offer_mwth = _nonnegative_finite(
        "haapaniemi_offer_mwth", haapaniemi_offer_mwth
    )
    heat_centres_offer_mwth = _nonnegative_finite(
        "heat_centres_offer_mwth", heat_centres_offer_mwth
    )
    storage_charge_power_mwth = _nonnegative_finite(
        "storage_charge_power_mwth", storage_charge_power_mwth
    )
    storage_charge_energy_limit_mwhth = _nonnegative_finite(
        "storage_charge_energy_limit_mwhth", storage_charge_energy_limit_mwhth
    )
    haapaniemi_surplus_available_mwth = _nonnegative_finite(
        "haapaniemi_surplus_available_mwth", haapaniemi_surplus_available_mwth
    )
    storage_energy_capacity_mwhth = _nonnegative_finite(
        "storage_energy_capacity_mwhth", storage_energy_capacity_mwhth
    )
    storage_discharge_power_mwth = _nonnegative_finite(
        "storage_discharge_power_mwth", storage_discharge_power_mwth
    )
    storage_standing_loss_per_h = _nonnegative_finite(
        "storage_standing_loss_per_h", storage_standing_loss_per_h
    )
    allowed_charge_hours = _validate_local_charge_hours(
        storage_charge_allowed_hours_local
    )
    opening_storage_mwhth = _nonnegative_finite("opening_storage_mwhth", opening_storage_mwhth)
    smr_offer_mwth = _nonnegative_finite("smr_offer_mwth", smr_offer_mwth)
    storage_reserve_mwhth = _nonnegative_finite("storage_reserve_mwhth", storage_reserve_mwhth)
    chp_power_to_heat = _nonnegative_finite("chp_power_to_heat", chp_power_to_heat)
    if not isinstance(charge_from_smr, bool) or not isinstance(displace_heat_centres_from_storage, bool):
        raise ValueError("charge_from_smr and displace_heat_centres_from_storage must be booleans")

    storage = kuopio_storage_config()
    if storage_energy_capacity_mwhth is not None:
        storage = replace(
            storage,
            energy_capacity=ParameterValue(
                storage_energy_capacity_mwhth,
                "MWhth",
                Provenance(
                    "A",
                    f"Hypothetical annual scenario sets storage energy capacity to {storage_energy_capacity_mwhth:g} MWhth.",
                    uncertainty="Scenario value; usable physical capacity not independently verified.",
                ),
            ),
        )
    if storage_discharge_power_mwth is not None:
        storage = replace(
            storage,
            max_discharge_power=ParameterValue(
                storage_discharge_power_mwth,
                "MWth",
                Provenance(
                    "A",
                    f"Hypothetical annual scenario limits storage discharge power to {storage_discharge_power_mwth:g} MWth.",
                    uncertainty="Scenario cap only; no verified operational discharge profile.",
                ),
            ),
        )
    if storage_standing_loss_per_h is not None:
        storage = replace(
            storage,
            standing_loss_rate=ParameterValue(
                storage_standing_loss_per_h,
                "1/h",
                Provenance(
                    "A",
                    f"Hypothetical annual scenario sets storage standing loss to {storage_standing_loss_per_h:g} per hour.",
                    uncertainty="Scenario simplification; measured loss rate is not supplied.",
                ),
            ),
        )
    if storage_charge_power_mwth is not None:
        storage = replace(
            storage,
            max_charge_power=ParameterValue(
                storage_charge_power_mwth,
                "MWth",
                Provenance(
                    "A",
                    f"Hypothetical annual scenario limits storage charge power to {storage_charge_power_mwth:g} MWth.",
                    uncertainty="Scenario cap only; no verified operational charge-power profile.",
                ),
            ),
        )
    if opening_storage_mwhth > storage.energy_capacity.value + 1e-9:
        raise ValueError("opening_storage_mwhth exceeds storage energy capacity")
    if storage_reserve_mwhth > storage.energy_capacity.value + 1e-9:
        raise ValueError("storage_reserve_mwhth exceeds storage energy capacity")
    offers = None
    priority = KUOPIO_PRIORITY
    if smr_offer_mwth > 0:
        offers = (
            HeatOffer(
                source=SMR_SOURCE,
                available_mwth=smr_offer_mwth,
                provenance=Provenance(
                    "A",
                    f"Hypothetical flat heat-only SMR offer {smr_offer_mwth:g} MWth, first in dispatch order.",
                    uncertainty="Scenario value; availability, outages and ramping not modelled.",
                ),
            ),
        ) + kuopio_upper_bound_offers()
        priority = (SMR_SOURCE,) + tuple(KUOPIO_PRIORITY)
    charge_priority = (
        ((SMR_SOURCE,) if smr_offer_mwth > 0 and charge_from_smr else ())
        + ((HAAPANIEMI_SOURCE,) if charge_surplus_from_haapaniemi else ())
    )
    remaining_charge_budget = storage_charge_energy_limit_mwhth
    opening_soc = opening_storage_mwhth
    min_soc = opening_soc
    extra = {k: 0.0 for k in ("haapaniemi_charge", "smr_delivered", "smr_charge", "smr_rejected",
                               "rejected", "loss", "displacement")}
    totals = {
        "demand": 0.0,
        "haapaniemi": 0.0,
        "heat_centres": 0.0,
        "unmet": 0.0,
        "charge": 0.0,
        "discharge": 0.0,
    }
    active_heat_centre_hours = 0
    unmet_hours = 0
    charge_hours = 0
    peak_charge_power = 0.0
    discharge_hours = 0
    peak_demand = -1.0
    peak_timestamp = ""
    peak_unmet = 0.0
    peak_heat_centres = 0.0
    max_soc = opening_soc

    for point in demand_points:
        duration = point.step.duration_h
        interval_storage = storage
        interval_charge_priority = charge_priority
        if allowed_charge_hours is not None:
            local_hour = point.step.start_utc.astimezone(
                KUOPIO_TIMEZONE
            ).hour
            if local_hour not in allowed_charge_hours:
                interval_charge_priority = ()
        if remaining_charge_budget is not None:
            if remaining_charge_budget <= 1e-12:
                interval_charge_priority = ()
            else:
                budget_power = remaining_charge_budget / duration
                effective_power = min(
                    storage.max_charge_power.value, budget_power
                )
                interval_storage = replace(
                    storage,
                    max_charge_power=ParameterValue(
                        effective_power,
                        "MWth",
                        Provenance(
                            "A",
                            "Per-interval charge power is capped by the remaining cumulative annual charging-energy budget.",
                            uncertainty="Bookkeeping constraint for the hypothetical scenario.",
                        ),
                    ),
                )
        # Source-side surplus availability is independent of storage-side
        # acceptance power. Cap the Haapaniemi offer at direct demand plus
        # the explicitly assumed surplus available for charging.
        interval_haapaniemi_offer = haapaniemi_offer_mwth
        if haapaniemi_surplus_available_mwth is not None:
            base_haapaniemi_offer = (
                300.0 if haapaniemi_offer_mwth is None
                else haapaniemi_offer_mwth
            )
            interval_haapaniemi_offer = min(
                base_haapaniemi_offer,
                point.heat_demand_mwth + haapaniemi_surplus_available_mwth,
            )
        def _run(centres_cap):
            return balance_s1_hour(
                point,
                offers=offers,
                priority=priority,
                opening_storage_mwhth=opening_soc,
                storage=interval_storage,
                storage_charge_priority=interval_charge_priority,
                haapaniemi_offer_mwth=interval_haapaniemi_offer,
                heat_centres_offer_mwth=centres_cap,
            )
        result = _run(heat_centres_offer_mwth)
        displaced = 0.0
        if displace_heat_centres_from_storage:
            centres_first = result.base.delivered_by_source_mwth[HEAT_CENTRES_SOURCE]
            loss_rate = interval_storage.standing_loss_rate.value
            after_loss = opening_soc * (1.0 - loss_rate * duration)
            room = min(
                interval_storage.max_discharge_power.value,
                max(0.0, after_loss - storage_reserve_mwhth) / duration,
            )
            displaced = min(centres_first, room)
            if displaced > 1e-9:
                result = _run(centres_first - displaced)
        extra["displacement"] += displaced * duration
        totals["demand"] += point.heat_demand_mwth * duration
        totals["haapaniemi"] += (
            result.base.delivered_by_source_mwth[HAAPANIEMI_SOURCE] * duration
        )
        centre_power = result.base.delivered_by_source_mwth[HEAT_CENTRES_SOURCE]
        totals["heat_centres"] += centre_power * duration
        if centre_power > 1e-9:
            active_heat_centre_hours += 1
        peak_heat_centres = max(peak_heat_centres, centre_power)

        totals["unmet"] += result.unmet_heat_mwth * duration
        if result.unmet_heat_mwth > 1e-9:
            unmet_hours += 1
        peak_unmet = max(peak_unmet, result.unmet_heat_mwth)

        charged_power = sum(result.charge_by_source_mwth.values())
        charged_energy = charged_power * duration
        totals["charge"] += charged_energy
        if charged_power > 1e-9:
            charge_hours += 1
        peak_charge_power = max(peak_charge_power, charged_power)
        if remaining_charge_budget is not None:
            remaining_charge_budget = max(
                0.0, remaining_charge_budget - charged_energy
            )
        totals["discharge"] += result.storage_discharge_mwth * duration
        if result.storage_discharge_mwth > 1e-9:
            discharge_hours += 1

        if result.storage is None:
            raise AssertionError("S1 annual run requires an enabled storage ledger")
        extra["haapaniemi_charge"] += result.charge_by_source_mwth.get(HAAPANIEMI_SOURCE, 0.0) * duration
        extra["smr_delivered"] += result.base.delivered_by_source_mwth.get(SMR_SOURCE, 0.0) * duration
        extra["smr_charge"] += result.charge_by_source_mwth.get(SMR_SOURCE, 0.0) * duration
        extra["smr_rejected"] += result.rejected_by_source_mwth.get(SMR_SOURCE, 0.0) * duration
        extra["rejected"] += sum(result.rejected_by_source_mwth.values()) * duration
        extra["loss"] += result.storage.standing_loss_mwhth
        opening_soc = result.storage.closing_mwhth
        max_soc = max(max_soc, opening_soc)
        min_soc = min(min_soc, opening_soc)

        if point.heat_demand_mwth > peak_demand:
            peak_demand = point.heat_demand_mwth
            peak_timestamp = point.step.start_utc.isoformat()

    haapaniemi_total = totals["haapaniemi"] + extra["haapaniemi_charge"]
    # Annual closure: demand = direct deliveries + discharge + unmet; store: opening + charge - loss - discharge = closing.
    direct = totals["haapaniemi"] + totals["heat_centres"] + extra["smr_delivered"]
    residual_demand = totals["demand"] - (direct + totals["discharge"] + totals["unmet"])
    residual_store = opening_storage_mwhth + totals["charge"] - extra["loss"] - totals["discharge"] - opening_soc
    residual = max(abs(residual_demand), abs(residual_store))
    return AnnualBufferSummary(
        interval_count=len(demand_points),
        annual_heat_demand_mwhth=totals["demand"],
        peak_demand_mwth=peak_demand,
        peak_timestamp_utc=peak_timestamp,
        haapaniemi_heat_mwhth=totals["haapaniemi"],
        heat_centres_heat_mwhth=totals["heat_centres"],
        heat_centres_active_hours=active_heat_centre_hours,
        heat_centres_peak_mwth=peak_heat_centres,
        unmet_heat_mwhth=totals["unmet"],
        unmet_heat_hours=unmet_hours,
        peak_unmet_mwth=peak_unmet,
        storage_charge_mwhth=totals["charge"],
        storage_discharge_mwhth=totals["discharge"],
        storage_charge_hours=charge_hours,
        storage_charge_peak_mwth=peak_charge_power,
        storage_discharge_hours=discharge_hours,
        storage_max_soc_mwhth=max_soc,
        storage_final_soc_mwhth=opening_soc,
        haapaniemi_charge_mwhth=extra["haapaniemi_charge"],
        haapaniemi_total_heat_mwhth=haapaniemi_total,
        chp_electricity_mwhe=haapaniemi_total * chp_power_to_heat,
        chp_power_to_heat=chp_power_to_heat,
        smr_delivered_mwhth=extra["smr_delivered"],
        smr_charge_mwhth=extra["smr_charge"],
        smr_rejected_mwhth=extra["smr_rejected"],
        rejected_heat_mwhth=extra["rejected"],
        storage_loss_mwhth=extra["loss"],
        storage_opening_soc_mwhth=opening_storage_mwhth,
        storage_displacement_mwhth=extra["displacement"],
        storage_min_soc_mwhth=min_soc,
        annual_balance_residual_mwhth=residual,
    )
