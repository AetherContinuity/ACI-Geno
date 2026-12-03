"""Kuopio heat-only SMR scenario envelope, not a reactor operating model."""
from dataclasses import dataclass
from core.types import HeatOffer, Provenance
from s1_market import finite

@dataclass(frozen=True)
class SMRScenario:
    modules: int
    module_mwth: float
    commissioning_year: int
    network_fraction: float
    technology: str = "unspecified"

    def __post_init__(self):
        if type(self.modules) is not int or not 0 <= self.modules <= 4:
            raise ValueError("Kuopio scenario: zero to four modules")
        power = finite("module_mwth", self.module_mwth, True)
        if power <= 0 or self.modules * power > 150:
            raise ValueError("Kuopio scenario envelope: maximum 150 MWth")
        if type(self.commissioning_year) is not int or self.commissioning_year < 2026:
            raise ValueError("Invalid scenario commissioning year")
        if finite("network_fraction", self.network_fraction, True) > 1:
            raise ValueError("Network fraction exceeds one")
        if not self.technology.strip():
            raise ValueError("Technology label required")

    def offer(self, *, scenario_year, availability):
        if type(scenario_year) is not int:
            raise ValueError("Scenario year must be an integer")
        a = finite("availability", availability, True)
        if a > 1:
            raise ValueError("Availability exceeds one")
        capacity = self.modules * self.module_mwth * self.network_fraction * a
        if scenario_year < self.commissioning_year:
            capacity = 0.
        return HeatOffer("smr", capacity, Provenance("A",
            "Supplier-neutral heat delivery envelope; not an operating curve.",
            source_url="https://aethercontinuity.org/supplements/tn-025-hiilenkierron-oppimisalusta.html",
            uncertainty="Availability, network fraction and date are assumptions. Auxiliary electricity and nuclear fuel not modelled."),
            coupled_electricity_mw=0.)

def annual_capital_cost_eur(*, capex_eur, rate, years):
    c = finite("capex_eur", capex_eur, True)
    r = finite("rate", rate, True)
    if type(years) is not int or years <= 0:
        raise ValueError("Positive integer lifetime required")
    return c / years if r == 0 else c * r / (1 - (1+r)**(-years))
