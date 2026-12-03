"""Scenario envelopes, not confirmed heat delivery contracts."""
from core.types import HeatOffer, Provenance
from s1_market import finite

def volaghy_offer(*, operating_fraction, annual_heat_mwh=640000., reference_hours=8000.):
    a = finite("operating fraction", operating_fraction, True)
    e = finite("annual reference heat", annual_heat_mwh, True)
    h = finite("reference hours", reference_hours, True)
    if a > 1 or not 0 < h <= 8784:
        raise ValueError("Invalid process scenario")
    return HeatOffer("volaghy", a*e/h, Provenance("A",
        "TN-025 L23 annual project estimate converted to assumed operating power.",
        source_url="https://aethercontinuity.org/supplements/tn-025-hiilenkierron-oppimisalusta.html",
        uncertainty="Operating hours and instantaneous heat delivery assumed."))

def mustakorpi_offer(*, operating_fraction, recovered_fraction, cop, pump_limit_mwe):
    a = finite("operating fraction", operating_fraction, True)
    f = finite("recovered fraction", recovered_fraction, True)
    c = finite("COP", cop, True)
    limit = finite("pump electricity limit", pump_limit_mwe, True)
    if a > 1 or f > 1 or c <= 1:
        raise ValueError("Invalid heat pump scenario")
    # Use IT power only as assumed recoverable source boundary.
    source = 385*a*f
    heat = min(source*c/(c-1), limit*c)
    return HeatOffer("mustakorpi", heat, Provenance("A",
        "TN-025 L44 IT power with assumed recovery and heat pump COP.",
        source_url="https://aethercontinuity.org/supplements/tn-025-hiilenkierron-oppimisalusta.html",
        uncertainty="No confirmed recovery fraction, pump sizing or network connection."),
        electricity_mw_per_mwth=1/c)
