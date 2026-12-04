"""Separate CHP units using existing dated source variants, not actual operating curves."""
from core.types import HeatOffer, Provenance
from chp_envelope import HAAPANIEMI_2_2016_OCTOBER, HAAPANIEMI_3_HISTORICAL, HAAPANIEMI_3_2016_CARD
from s1_market import finite, chp_net_heat_cost

def unit_offers(*, hp2_availability=1., hp3_availability=1., hp3_variant="historical"):
    variants = {"historical": HAAPANIEMI_3_HISTORICAL, "card": HAAPANIEMI_3_2016_CARD}
    result = []
    for name, point, availability in (
        ("haapaniemi_2", HAAPANIEMI_2_2016_OCTOBER, hp2_availability),
        ("haapaniemi_3", variants[hp3_variant], hp3_availability)):
        a = finite("availability", availability, True)
        if a > 1:
            raise ValueError("availability exceeds nominal point")
        result.append(HeatOffer(source=name, available_mwth=point.chp_heat_mwth*a,
            coupled_electricity_mw=point.electric_power_mw*a,
            fuel_mw_lhv=point.fuel_input_mw*a,
            provenance=Provenance("A", "Proportional scenario from dated rated point; no supplementary recovery or bypass.",
                source_url=point.source_url, uncertainty=point.evidence_note)))
    return tuple(result)

def unit_heat_cost(offer, *, fuel_eur_mwh, taxable_co2_t_per_mwh_fuel,
                   ets_eur_t, other_eur_mwhth, electricity_revenue_eur_mwh):
    if offer.available_mwth <= 0:
        raise ValueError("Inactive unit has no dispatch cost")
    return chp_net_heat_cost(fuel_eur_mwh=fuel_eur_mwh,
        fuel_mwh_per_mwhth=offer.fuel_mw_lhv/offer.available_mwth,
        taxable_co2_t_per_mwh_fuel=taxable_co2_t_per_mwh_fuel,
        ets_eur_t=ets_eur_t, other_eur_mwhth=other_eur_mwhth,
        electricity_mwh_per_mwhth=offer.coupled_electricity_mw/offer.available_mwth,
        electricity_revenue_eur_mwh=electricity_revenue_eur_mwh)
