"""TN-025 S1 adapter: temperature demand + sourced Kuopio heat register.

The register scenario below is an explicit nominal upper-bound case, not an
hourly availability forecast. Unknown unit availability is not inferred.
"""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import replace

from core.types import HeatOffer, Provenance
from demand.temperature_demand import DemandPoint
from heat_balance.balance import step_heat_balance
from heat_balance.types import (
    HeatBalanceConfig,
    HeatBalanceResult,
    HeatStorageConfig,
)
from core.types import ParameterValue


HAAPANIEMI_SOURCE = "haapaniemi_laitosalue"
HEAT_CENTRES_SOURCE = "lampokeskukset"
PITKALAHTI_BIOGAS_SOURCE = "pitkalahti_biokaasu"
ELECTRIC_BOILER_SOURCE = "haapaniemi_sahkokattila"

# Explicit scenario order, not a claim about Kuopion Energia's live dispatch.
KUOPIO_PRIORITY = (
    HAAPANIEMI_SOURCE,
    PITKALAHTI_BIOGAS_SOURCE,
    HEAT_CENTRES_SOURCE,
    ELECTRIC_BOILER_SOURCE,
)


def kuopio_upper_bound_offers() -> tuple[HeatOffer, ...]:
    """Return a transparent nameplate upper-bound scenario.

    300 MW is the operator-reported Haapaniemi site peak, not CHP unit
    availability. 362.1 MW is the arithmetic sum of listed heat-centre
    nameplates, not simultaneous available capacity. The new Pitkälahti
    biogas boiler and electric boiler are OFF in this baseline because their
    commissioned/hourly availability is not established by the register.
    """
    return (
        HeatOffer(
            source=HAAPANIEMI_SOURCE,
            available_mwth=300.0,
            provenance=Provenance(
                "A",
                "Scenario upper bound uses operator-reported 300 MW Haapaniemi "
                "district-heat site peak as if available in this hour. "
                "Not unit-level CHP capacity or verified hourly availability.",
                source_url=(
                    "https://www.kuopionenergia.fi/ajankohtaista/"
                    "kaukolampoa-sahkolla-ensi-vuonna-joustavasti-"
                    "polttoaineita-saastaen/"
                ),
                uncertainty="Full 300 MW availability is an explicit scenario assumption.",
            ),
        ),
        HeatOffer(
            source=PITKALAHTI_BIOGAS_SOURCE,
            available_mwth=0.0,
            provenance=Provenance(
                "A",
                "Baseline OFF: the register records 3–4 MW planned/new boiler "
                "capacity, but verified commissioning and hourly availability "
                "are not established.",
                source_url=(
                    "https://www.kuopionenergia.fi/ajankohtaista/"
                    "pitkalahden-sahkontuotanto-paattyy-biokaasun-"
                    "hyodyntaminen-jatkuu-kaukolammossa/"
                ),
                uncertainty="Excluded from baseline; zero is not a claim of physical unavailability.",
            ),
        ),
        HeatOffer(
            source=HEAT_CENTRES_SOURCE,
            available_mwth=362.1,
            provenance=Provenance(
                "A",
                "Scenario upper bound uses the 362.1 MW arithmetic sum of "
                "listed heat-centre nameplates. It is not guaranteed "
                "simultaneous or hourly available capacity.",
                uncertainty="Nameplate sum only; outages, fuel and network limits unknown.",
            ),
        ),
        HeatOffer(
            source=ELECTRIC_BOILER_SOURCE,
            available_mwth=0.0,
            electricity_mw_per_mwth=1.0,
            provenance=Provenance(
                "A",
                "Baseline OFF: the register records 60 MW electric / 60 MW "
                "thermal nominal rating, but verified commissioning and "
                "hourly availability are not established here.",
                source_url=(
                    "https://www.kuopionenergia.fi/ajankohtaista/"
                    "kaukolampoa-sahkolla-ensi-vuonna-joustavasti-"
                    "polttoaineita-saastaen/"
                ),
                uncertainty="Excluded from baseline; zero is not a claim of physical unavailability.",
            ),
        ),
    )


def kuopio_storage_config() -> HeatStorageConfig:
    """Return sourced nominal storage limits with an explicit zero-loss simplification.

    The 800 MWh and 85 MW figures are secondary-source values. A zero
    standing-loss rate is a one-hour demonstrator assumption, not measured
    storage performance.
    """
    return HeatStorageConfig(
        energy_capacity=ParameterValue(
            800.0, "MWhth",
            Provenance(
                "S",
                "Reported thermal-store energy capacity; secondary source.",
                source_url="https://lampokiertoon.fi/kuopion-energia-varastoi-lampoa-veteen/",
                uncertainty="Usable/net energy capacity not independently verified by operator.",
            ),
        ),
        max_charge_power=ParameterValue(
            85.0, "MWth",
            Provenance(
                "S",
                "Reported maximum thermal-store charging power; secondary source.",
                source_url="https://lampokiertoon.fi/kuopion-energia-varastoi-lampoa-veteen/",
            ),
        ),
        max_discharge_power=ParameterValue(
            85.0, "MWth",
            Provenance(
                "S",
                "Reported maximum thermal-store discharging power; secondary source.",
                source_url="https://lampokiertoon.fi/kuopion-energia-varastoi-lampoa-veteen/",
            ),
        ),
        standing_loss_rate=ParameterValue(
            0.0, "1/h",
            Provenance(
                "A",
                "Zero standing loss used only to isolate the one-hour balance; "
                "not a measured or asserted physical loss rate.",
            ),
        ),
    )


def balance_s1_hour(
    demand_point: DemandPoint,
    offers: Sequence[HeatOffer] | None = None,
    priority: Sequence[str] = KUOPIO_PRIORITY,
    *,
    opening_storage_mwhth: float = 0.0,
    storage: HeatStorageConfig | None = None,
    storage_charge_priority: Sequence[str] = (),
    haapaniemi_offer_mwth: float | None = None,
    heat_centres_offer_mwth: float | None = None,
) -> HeatBalanceResult:
    """Connect one demand-module point to the heat-balance module.

    Network transfer constraints are intentionally disabled at this stage;
    this is a single central-network balance, not a hydraulic model.
    Initial storage state must always be supplied explicitly.
    """
    selected_offers = tuple(offers) if offers is not None else kuopio_upper_bound_offers()
    if haapaniemi_offer_mwth is not None:
        if haapaniemi_offer_mwth < 0:
            raise ValueError("haapaniemi_offer_mwth must be non-negative")
        adjusted = []
        found = False
        for offer in selected_offers:
            if offer.source == HAAPANIEMI_SOURCE:
                found = True
                adjusted.append(replace(
                    offer,
                    available_mwth=haapaniemi_offer_mwth,
                    provenance=Provenance(
                        "A",
                        f"Scenario override sets Haapaniemi heat offer to {haapaniemi_offer_mwth:g} MWth for sensitivity analysis. This is not a measured or verified hourly availability.",
                        uncertainty="Hypothetical scenario value; unit availability and CHP operating envelope remain unknown.",
                    ),
                ))
            else:
                adjusted.append(offer)
        if not found:
            raise ValueError("Haapaniemi offer override requires the default Kuopio offer set")
        selected_offers = tuple(adjusted)
    if heat_centres_offer_mwth is not None:
        if heat_centres_offer_mwth < 0:
            raise ValueError("heat_centres_offer_mwth must be non-negative")
        adjusted = []
        found = False
        for offer in selected_offers:
            if offer.source == HEAT_CENTRES_SOURCE:
                found = True
                adjusted.append(replace(
                    offer,
                    available_mwth=heat_centres_offer_mwth,
                    provenance=Provenance(
                        "A",
                        f"Scenario override sets aggregate heat-centre offer to {heat_centres_offer_mwth:g} MWth. This is a hypothetical simultaneous-availability cap, not unit-level operating data.",
                        uncertainty="Hypothetical aggregate cap; individual unit availability, fuel, ramping and network limits remain unknown.",
                    ),
                ))
            else:
                adjusted.append(offer)
        if not found:
            raise ValueError("Heat-centre offer override requires the default Kuopio offer set")
        selected_offers = tuple(adjusted)
    config = HeatBalanceConfig(
        storage=storage,
        network_acceptance_limit=None,
        storage_charge_priority=tuple(storage_charge_priority),
    )
    return step_heat_balance(
        heat_demand_mwth=demand_point.heat_demand_mwth,
        offers=selected_offers,
        priority=tuple(priority),
        duration_h=demand_point.step.duration_h,
        config=config,
        opening_storage_mwhth=opening_storage_mwhth,
    )
