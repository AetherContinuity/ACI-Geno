"""TN-025 scenario configuration.

Scenario values are copied from malli/s1_tase.py v0.2. No new scenario
numbers are introduced here.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Optional

from core.types import Provenance
from fuel.storage import StorageConfig


@dataclass(frozen=True)
class HeatSourceSpec:
    name: str
    capacity_mwth: float
    provenance: Provenance
    enabled: bool = True
    price_max_eur_mwh: Optional[float] = None
    electricity_mw_per_mwth: float = 0.0
    coupled_electricity_mw_per_mwth: float = 0.0
    linked_load_mw: float = 0.0


@dataclass(frozen=True)
class GasEngineSpec:
    name: str
    electricity_mw: float
    fuel_mw_lhv: float
    price_min_eur_mwh: float
    fuel_name: str
    provenance: Provenance
    enabled: bool = True


@dataclass(frozen=True)
class LoadSpec:
    name: str
    electricity_mw: float
    provenance: Provenance


@dataclass(frozen=True)
class ScenarioConfig:
    name: str
    heat_sources: tuple[HeatSourceSpec, ...]
    gas_engines: tuple[GasEngineSpec, ...]
    loads: tuple[LoadSpec, ...]
    storages: tuple[StorageConfig, ...]
    initial_storage_mwh_lhv: Mapping[str, float]


def _p(state: str, description: str, uncertainty: Optional[str] = None) -> Provenance:
    return Provenance(state=state, description=description, uncertainty=uncertainty)


def _storage_spec() -> StorageConfig:
    p_capacity = _p("S", "S1 v0.2 LNG-varaston kapasiteettiparametri 25 020 MWh_LHV.")
    p_rate = _p("A", "S1 v0.2 toimitusoletus 2 rekkaa/h × 245 MWh_LHV/rekka = 490 MWh_LHV/h.")
    return StorageConfig(
        fuel_name="LNG",
        capacity_mwh_lhv=25020.0,
        delivery_rate_mwh_per_h=490.0,
        provenance={
            "capacity_mwh_lhv": p_capacity,
            "delivery_rate_mwh_per_h": p_rate,
        },
    )

def s1_v02_scenario(name: str) -> ScenarioConfig:
    """Build S0, S1a, S1b or S1c using only S1 v0.2 parameter values."""
    if name not in ("S0", "S1a", "S1b", "S1c"):
        raise ValueError(f"Unknown scenario: {name}")

    planned = name != "S0"
    volaghy = name in ("S1b", "S1c")
    smr = name == "S1c"
    dc_heat = 100.0 if smr else 0.0

    heat = (
        HeatSourceSpec("pitkalahti", 3.5, _p("O", "Pitkälahti v0.2:n nykyinen lämpöteho.")),
        HeatSourceSpec("pienydinvoimala", 150.0 if smr else 0.0,
                       _p("S", "S1c:n pienydinvoimalan lämpöteho; muissa skenaarioissa pois.")),
        HeatSourceSpec("volaghy", 640000.0 / 8760.0 if volaghy else 0.0,
                       _p("S", "VolagHy 640 GWh/v muunnettuna vuosikeskitehoksi; käyttö hintarajan mukaan."),
                       enabled=volaghy, price_max_eur_mwh=100.0 if volaghy else None,
                       linked_load_mw=250.0 if volaghy else 0.0),
        HeatSourceSpec("datakeskus", dc_heat,
                       _p("A", "S1c:n datakeskuksen lämpöteho v0.2-parametrin mukaan."),
                       electricity_mw_per_mwth=1.0 / 3.0),
        HeatSourceSpec("sahkokattila", 60.0, _p("O", "S1 v0.2 sähkökattilan nimellisteho."),
                       price_max_eur_mwh=20.0, electricity_mw_per_mwth=1.0),
        HeatSourceSpec("chp", 250.0, _p("A", "S1 v0.2 CHP:n lämpötarjous."),
                       coupled_electricity_mw_per_mwth=0.199),
        HeatSourceSpec("varakattilat", 362.1, _p("O", "S1 v0.2 varakattiloiden nimellisteho; käytettävyys oletus.")),
    )

    engines = (
        GasEngineSpec("VE2", 200.0, 490.0, 100.0, "LNG",
                      _p("S", "S1 v0.2 VE2: 200 MWe, polttoaineteho 490 MW_LHV."),
                      enabled=planned),
    )
    loads = (
        (LoadSpec("mustakorpi", 500.0, _p("S", "Mustakorven datakeskuksen 500 MW sähkökuorma.")),)
        if planned else ()
    )
    return ScenarioConfig(
        name=name,
        heat_sources=heat,
        gas_engines=engines,
        loads=loads,
        storages=(_storage_spec(),),
        initial_storage_mwh_lhv={"LNG": 25020.0},
    )
