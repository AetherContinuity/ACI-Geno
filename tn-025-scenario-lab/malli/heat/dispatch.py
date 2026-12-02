# heat/dispatch.py
"""Prioriteettijärjestykseen perustuva lämmön dispatch; suureet ovat tehoja."""
from core.types import HeatDispatch, HeatOffer


def chp_coupled(
    offer: HeatOffer, delivered_mwth: float
) -> tuple[float, float]:
    """Johda CHP-sähkö ja polttoaine lineaarisesti toimitetusta lämmöstä."""
    available = offer.available_mwth
    if available <= 0:
        raise ValueError("CHP available_mwth must be positive")
    if delivered_mwth < 0 or delivered_mwth > available:
        raise ValueError("delivered_mwth must be within the offered heat")
    share = delivered_mwth / available
    return (
        offer.coupled_electricity_mw * share,
        offer.fuel_mw_lhv * share,
    )


def dispatch_heat(
    heat_demand_mwth: float,
    offers: list[HeatOffer],
    priority: list[str],
    duration_h: float = 1.0,
) -> HeatDispatch:
    if heat_demand_mwth < 0:
        raise ValueError("heat_demand_mwth cannot be negative")
    if duration_h <= 0:
        raise ValueError("duration_h must be positive")

    by_source: dict[str, HeatOffer] = {}
    for offer in offers:
        if offer.source in by_source:
            raise ValueError(f"duplicate heat source: {offer.source}")
        if min(
            offer.available_mwth,
            offer.electricity_mw_per_mwth,
            offer.coupled_electricity_mw,
            offer.fuel_mw_lhv,
        ) < 0:
            raise ValueError("offer values cannot be negative")
        if offer.available_mwth == 0 and (
            offer.coupled_electricity_mw > 0 or offer.fuel_mw_lhv > 0
        ):
            raise ValueError("zero-sized CHP offer cannot have coupled output")
        by_source[offer.source] = offer

    if (
        len(priority) != len(set(priority))
        or set(priority) != set(by_source)
    ):
        raise ValueError(
            "priority must contain every offered source exactly once and no others"
        )

    delivered = {source: 0.0 for source in by_source}
    remaining = heat_demand_mwth

    # Ainoa dispatch-järjestys on eksplisiittinen priority.
    for source in priority:
        offer = by_source[source]
        take = min(offer.available_mwth, remaining)
        delivered[source] = take
        remaining -= take

    rejected = {
        source: by_source[source].available_mwth - delivered[source]
        for source in by_source
    }
    heat_pump_electricity = sum(
        delivered[offer.source] * offer.electricity_mw_per_mwth
        for offer in by_source.values()
        if offer.electricity_mw_per_mwth > 0
    )

    # duration_h validoidaan, mutta tehoja ei muuteta HeatDispatchiin energioiksi.
    return HeatDispatch(
        delivered_by_source_mwth=delivered,
        rejected_by_source_mwth=rejected,
        unmet_heat_mwth=remaining,
        heat_pump_electricity_mw=heat_pump_electricity,
    )
