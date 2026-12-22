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
    ELECTRIC_BOILER_SOURCE,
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
# Metsähake käyttöpaikalla 2024, Tilastokeskus 12gb (parametrit/rekisteri-v0.1.json woodchip_eur_mwh_2024, O).
WOODCHIP_EUR_MWH_2024 = 36.2
# CHP:n kokonaishyötysuhde (lämpö + sähkö) / polttoaine; oletus [H], ei Haapaniemen mitattu arvo.
CHP_TOTAL_EFFICIENCY_ASSUMED = 0.9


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
    # Käyttämätön tarjottu kapasiteetti kaikista lähteistä; fyysistä hukkaa on vain smr_rejected_mwhth.
    rejected_heat_mwhth: float = 0.0
    storage_loss_mwhth: float = 0.0
    storage_opening_soc_mwhth: float = 0.0
    storage_displacement_mwhth: float = 0.0
    storage_min_soc_mwhth: float = 0.0
    annual_balance_residual_mwhth: float = 0.0
    # Hintaohjaus (22.12.2026): kenttiä käytetään vain, kun hintasarja annetaan.
    price_controlled: bool = False
    # Halpojen tuntien CHP-vähennys; korvaajana varasto tai, jos sähkökattila on päällä, kattila.
    haapaniemi_displaced_mwhth: float = 0.0
    electric_boiler_heat_mwhth: float = 0.0
    electric_boiler_electricity_mwhe: float = 0.0
    chp_electricity_value_eur: float = 0.0
    electric_boiler_cost_eur: float = 0.0
    high_price_hours: int = 0
    low_price_hours: int = 0
    top_decile_price_eur_mwh: float = 0.0
    chp_mean_mw_top_decile: float = 0.0
    chp_mean_mw_all: float = 0.0
    storage_discharge_top_decile_mwhth: float = 0.0
    seasonal_target: bool = False
    chp_fuel_eur_mwh: float = 0.0
    chp_breakeven_charge_hours: int = 0
    chp_charge_blocked_hours: int = 0
    chp_fuel_cost_eur: float = 0.0
    target_charge_mwhth: float = 0.0
    soc_on_target_date_mwhth: float = 0.0
    # Säädöstermit (22.12.2026, parametrit/saantely.py): vero + verkkomaksu sähkökattilan sähkölle.
    electric_boiler_adder_cost_eur: float = 0.0
    electric_boiler_cheap_hours: int = 0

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
    electricity_price_eur_mwh: Sequence[float] | None = None,
    price_high_eur_mwh: float | None = None,
    price_low_eur_mwh: float | None = None,
    price_window_h: int = 168,
    electric_boiler_mwth: float = 0.0,
    seasonal_target: bool = False,
    target_ramp_start_month: int = 9,
    target_full_month: int = 12,
    chp_fuel_eur_mwh: float | None = None,
    chp_total_efficiency: float = CHP_TOTAL_EFFICIENCY_ASSUMED,
    spring_drain_month: int | None = None,
    electric_boiler_adder_eur_mwh: float | Sequence[float] | None = None,
    haapaniemi_offer_series_mwth: Sequence[float] | None = None,
    electric_boiler_rule: str = "percentile",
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
    - electricity_price_eur_mwh (one value per interval) switches on a causal
      price rule. High price: Haapaniemi CHP charges its surplus into the store
      (more CHP electricity). Other prices: the store displaces Haapaniemi direct
      heat down to the reserve (less CHP electricity). Low price: an electric
      boiler of electric_boiler_mwth also runs; as the last dispatch source it
      covers displaced heat before the store does, and charges the store. Thresholds are fixed when
      given; otherwise the 70th / 30th percentiles of the previous
      price_window_h prices (no look-ahead; no action before 24 h of history).
      Heat-centre displacement, when enabled, is served before Haapaniemi.
    - seasonal_target: calendar fill target (known in advance, not a forecast).
      From the 1st of target_ramp_start_month the target rises linearly to a
      full store on the 1st of target_full_month (local time). Below target,
      Haapaniemi CHP charges in all but low-price intervals, and the target
      acts as the reserve for cost displacement. The target stays at a full
      store until 31 December; from 1 January to the ramp start there is no
      target. A true heat deficit may always use the store. Requires prices.
    - chp_fuel_eur_mwh: CHP fuel price. When given, high-price CHP charging
      (not seasonal-target charging) is allowed only if
      r*price + V >= fuel*(1+r)/eta, where r = chp_power_to_heat, eta =
      chp_total_efficiency and V is the value of the stored heat: 0 if SMR heat
      was rejected during the previous price_window_h intervals (the store would
      then crowd out free SMR heat), otherwise the net cost of CHP heat at the
      median price of the same window (the store displaces later CHP heat).
    - spring_drain_month: calendar ceiling on high-price CHP charging, for
      scenarios where summer heat (e.g. a flat SMR) should fill the store.
      From 1 February the ceiling falls linearly from a full store to the
      reserve on the 1st of spring_drain_month and stays at the reserve until
      the seasonal target ramp starts. Above the ceiling CHP does not charge
      at high prices; SMR and target charging are not affected.
    - electric_boiler_adder_eur_mwh: electricity tax and grid energy fee on
      top of spot, one value or one per interval (parametrit/saantely.py
      sahkokattila_lisa). Cost accounting only: it does not change dispatch,
      which follows spot price percentiles. Reported separately in
      electric_boiler_adder_cost_eur; electric_boiler_cost_eur stays spot only.
    - haapaniemi_offer_series_mwth: per-interval ceiling on the Haapaniemi
      offer (e.g. a unit outage for an N-1 test). The interval offer is the
      minimum of this value and the ordinary offer.
    - electric_boiler_rule: "percentile" (default, previous behaviour: the
      boiler runs in low-price intervals of the rolling window) or "cost": the
      boiler runs first in dispatch order whenever spot + adder is below the
      marginal cost of CHP heat, fuel*(1+r)/eta - r*spot. Causal, no
      foresight. Requires chp_fuel_eur_mwh. Store control is unchanged.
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
    electric_boiler_mwth = _nonnegative_finite("electric_boiler_mwth", electric_boiler_mwth)
    chp_fuel_eur_mwh = _nonnegative_finite("chp_fuel_eur_mwh", chp_fuel_eur_mwh)
    chp_total_efficiency = _nonnegative_finite("chp_total_efficiency", chp_total_efficiency)
    if chp_total_efficiency <= 0 or chp_total_efficiency > 1:
        raise ValueError("chp_total_efficiency must be in (0, 1]")
    if spring_drain_month is not None and not (
            isinstance(spring_drain_month, int) and 3 <= spring_drain_month < target_ramp_start_month):
        raise ValueError("spring_drain_month must be an integer in 3 .. target_ramp_start_month-1")
    if chp_fuel_eur_mwh is not None and electricity_price_eur_mwh is None:
        raise ValueError("chp_fuel_eur_mwh requires electricity_price_eur_mwh")
    prices = None
    if electricity_price_eur_mwh is not None:
        prices = [float(x) for x in electricity_price_eur_mwh]
        if len(prices) != len(demand_points) or not all(math.isfinite(x) for x in prices):
            raise ValueError("electricity_price_eur_mwh must be finite and match demand_points")
        if (price_high_eur_mwh is None) != (price_low_eur_mwh is None):
            raise ValueError("give both price thresholds or neither")
        if price_high_eur_mwh is not None and price_low_eur_mwh > price_high_eur_mwh:
            raise ValueError("price_low_eur_mwh must not exceed price_high_eur_mwh")
        if isinstance(price_window_h, bool) or not isinstance(price_window_h, int) or price_window_h < 24:
            raise ValueError("price_window_h must be an integer >= 24")
    elif electric_boiler_mwth > 0:
        raise ValueError("electric_boiler_mwth requires electricity_price_eur_mwh")
    adders = None
    if electric_boiler_adder_eur_mwh is not None:
        if prices is None:
            raise ValueError("electric_boiler_adder_eur_mwh requires electricity_price_eur_mwh")
        if isinstance(electric_boiler_adder_eur_mwh, (int, float)) and not isinstance(electric_boiler_adder_eur_mwh, bool):
            adders = [float(electric_boiler_adder_eur_mwh)] * len(demand_points)
        else:
            adders = [float(x) for x in electric_boiler_adder_eur_mwh]
        if len(adders) != len(demand_points) or not all(math.isfinite(x) and x >= 0 for x in adders):
            raise ValueError("electric_boiler_adder_eur_mwh must be finite, non-negative and match demand_points")
    haap_series = None
    if haapaniemi_offer_series_mwth is not None:
        haap_series = [float(x) for x in haapaniemi_offer_series_mwth]
        if len(haap_series) != len(demand_points) or not all(math.isfinite(x) and x >= 0 for x in haap_series):
            raise ValueError("haapaniemi_offer_series_mwth must be finite, non-negative and match demand_points")
    if electric_boiler_rule not in ("percentile", "cost"):
        raise ValueError("electric_boiler_rule must be 'percentile' or 'cost'")
    if electric_boiler_rule == "cost" and (chp_fuel_eur_mwh is None or electric_boiler_mwth <= 0):
        raise ValueError("electric_boiler_rule 'cost' requires chp_fuel_eur_mwh and electric_boiler_mwth > 0")
    if not isinstance(seasonal_target, bool):
        raise ValueError("seasonal_target must be a boolean")
    if seasonal_target:
        if prices is None:
            raise ValueError("seasonal_target requires electricity_price_eur_mwh")
        if not (isinstance(target_ramp_start_month, int) and isinstance(target_full_month, int)
                and 1 <= target_ramp_start_month < target_full_month <= 12):
            raise ValueError("target months must satisfy 1 <= ramp start < full <= 12")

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
    if smr_offer_mwth > 0 or electric_boiler_mwth > 0:
        offers = kuopio_upper_bound_offers()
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
        ) + offers
        priority = (SMR_SOURCE,) + tuple(KUOPIO_PRIORITY)
    def _boiler_offers(mwth):
        return tuple(replace(o, available_mwth=mwth, provenance=Provenance(
            "A", f"Hypothetical electric boiler {mwth:g} MWth in low-price intervals only.",
            uncertainty="Scenario value; commissioning and hourly availability not verified."))
            if o.source == ELECTRIC_BOILER_SOURCE else o for o in offers)
    boiler_on_offers = _boiler_offers(electric_boiler_mwth) if electric_boiler_mwth > 0 else offers
    eb_first_priority = tuple(x for x in priority if x != HAAPANIEMI_SOURCE and x != ELECTRIC_BOILER_SOURCE)
    eb_first_priority = (
        ((SMR_SOURCE,) if SMR_SOURCE in eb_first_priority else ())
        + (ELECTRIC_BOILER_SOURCE, HAAPANIEMI_SOURCE)
        + tuple(x for x in eb_first_priority if x != SMR_SOURCE)
    )
    eb_cheap_hours = 0
    charge_priority = (
        ((SMR_SOURCE,) if smr_offer_mwth > 0 and charge_from_smr else ())
        + ((HAAPANIEMI_SOURCE,) if charge_surplus_from_haapaniemi else ())
    )
    remaining_charge_budget = storage_charge_energy_limit_mwhth
    opening_soc = opening_storage_mwhth
    min_soc = opening_soc
    extra = {k: 0.0 for k in ("haapaniemi_charge", "smr_delivered", "smr_charge", "smr_rejected",
                               "rejected", "loss", "displacement", "haap_displaced", "eb_heat",
                               "eb_el", "chp_value", "eb_cost", "eb_direct", "eb_adder")}
    hourly = []  # (price, chp_mw, discharge_mw, duration) for ex-post price-decile reporting
    target_charge = 0.0
    soc_on_target = None
    smr_rejected_flags = []  # per interval: SMR heat rejected (causal window for heat value)
    breakeven_hours = blocked_hours = 0
    fuel_cost = 0.0

    def _ceiling_mwh(start_utc):
        cap = storage.energy_capacity.value
        if spring_drain_month is None:
            return cap
        local = start_utc.astimezone(KUOPIO_TIMEZONE)
        feb = local.replace(month=2, day=1, hour=0, minute=0, second=0, microsecond=0)
        drain = local.replace(month=spring_drain_month, day=1, hour=0, minute=0, second=0, microsecond=0)
        ramp = local.replace(month=target_ramp_start_month, day=1, hour=0, minute=0, second=0, microsecond=0)
        if local < feb or local >= ramp:
            return cap
        if local >= drain:
            return storage_reserve_mwhth
        return cap - (cap - storage_reserve_mwhth) * (local - feb) / (drain - feb)

    def _target_mwh(start_utc):
        if not seasonal_target:
            return 0.0
        local = start_utc.astimezone(KUOPIO_TIMEZONE)
        ramp0 = local.replace(month=target_ramp_start_month, day=1, hour=0, minute=0, second=0, microsecond=0)
        ramp1 = local.replace(month=target_full_month, day=1, hour=0, minute=0, second=0, microsecond=0)
        if local < ramp0:
            return 0.0
        if local >= ramp1:  # held full until the year turns: cold spells usually start around New Year
            return storage.energy_capacity.value
        return storage.energy_capacity.value * (local - ramp0) / (ramp1 - ramp0)
    high_hours = low_hours = 0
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

    for index, point in enumerate(demand_points):
        duration = point.step.duration_h
        interval_storage = storage
        interval_charge_priority = charge_priority
        interval_priority = priority
        interval_offers = offers
        price = prices[index] if prices is not None else None
        is_high = is_low = False
        hi_known = False
        target = _target_mwh(point.step.start_utc)
        below_target = opening_soc < target - 1e-9
        reserve_eff = max(storage_reserve_mwhth, target)
        if seasonal_target and soc_on_target is None:
            local = point.step.start_utc.astimezone(KUOPIO_TIMEZONE)
            if local.month == target_full_month:
                soc_on_target = opening_soc
        if price is not None:
            if price_high_eur_mwh is not None:
                hi, lo = price_high_eur_mwh, price_low_eur_mwh
            else:
                history = sorted(prices[max(0, index - price_window_h):index])
                hi = lo = None
                if len(history) >= 24:
                    hi = history[int(0.7 * (len(history) - 1))]
                    lo = history[int(0.3 * (len(history) - 1))]
            if hi is not None:
                hi_known = True
                is_high = price >= hi and price > lo
                is_low = price <= lo and not is_high
            chp_ok = opening_soc < _ceiling_mwh(point.step.start_utc) - 1e-9
            if is_high and chp_ok and chp_fuel_eur_mwh is not None:
                r = chp_power_to_heat
                window = slice(max(0, index - price_window_h), index)
                if any(smr_rejected_flags[window]):
                    heat_value = 0.0
                else:
                    past = sorted(prices[window]) or [price]
                    median = past[len(past) // 2]
                    heat_value = max(0.0, chp_fuel_eur_mwh * (1 + r) / chp_total_efficiency - r * median)
                chp_ok = r * price + heat_value >= chp_fuel_eur_mwh * (1 + r) / chp_total_efficiency
                if chp_ok:
                    breakeven_hours += 1
                else:
                    blocked_hours += 1
            if is_high:
                high_hours += 1
                if chp_ok and HAAPANIEMI_SOURCE not in interval_charge_priority:
                    interval_charge_priority = tuple(interval_charge_priority) + (HAAPANIEMI_SOURCE,)
            elif is_low:
                low_hours += 1
                if electric_boiler_mwth > 0 and electric_boiler_rule == "percentile":
                    interval_offers = boiler_on_offers
                    interval_charge_priority = tuple(interval_charge_priority) + (ELECTRIC_BOILER_SOURCE,)
            if electric_boiler_rule == "cost":
                r = chp_power_to_heat
                eb_cost = price + (adders[index] if adders is not None else 0.0)
                if eb_cost < chp_fuel_eur_mwh * (1 + r) / chp_total_efficiency - r * price:
                    eb_cheap_hours += 1
                    interval_offers = boiler_on_offers
                    interval_priority = eb_first_priority
                    if ELECTRIC_BOILER_SOURCE not in interval_charge_priority:
                        interval_charge_priority = tuple(interval_charge_priority) + (ELECTRIC_BOILER_SOURCE,)
            if below_target and not is_low and HAAPANIEMI_SOURCE not in interval_charge_priority:
                interval_charge_priority = tuple(interval_charge_priority) + (HAAPANIEMI_SOURCE,)
                target_flag = True
            else:
                target_flag = False
        else:
            target_flag = False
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
        if haap_series is not None:
            interval_haapaniemi_offer = min(
                300.0 if interval_haapaniemi_offer is None else interval_haapaniemi_offer,
                haap_series[index],
            )
        def _run(centres_cap, haap_cap=interval_haapaniemi_offer):
            return balance_s1_hour(
                point,
                offers=interval_offers,
                priority=interval_priority,
                opening_storage_mwhth=opening_soc,
                storage=interval_storage,
                storage_charge_priority=interval_charge_priority,
                haapaniemi_offer_mwth=haap_cap,
                heat_centres_offer_mwth=centres_cap,
            )
        result = _run(heat_centres_offer_mwth)
        displaced = haap_displaced = 0.0
        # 22.12.2026 korjaus: varasto syrjäyttää CHP:tä kaikilla muilla kuin kalliilla tunneilla
        # (aiemmin vain halvoilla, jolloin sähkökattila hoiti syrjäytyksen ja varasto jäi täyteen).
        displace_haap = prices is not None and hi_known and not is_high
        if displace_heat_centres_from_storage or displace_haap:
            loss_rate = interval_storage.standing_loss_rate.value
            after_loss = opening_soc * (1.0 - loss_rate * duration)
            # 22.12.2026 korjaus: vähennä purku, jonka varasto jo antaa vajeeseen ensimmäisessä ajossa.
            # Ilman tätä syrjäytys saattoi ylittää purkutehon ja jättää lämpövajetta (havaittu N0-2024, 12,5 GWh).
            already = result.storage_discharge_mwth
            room = min(
                interval_storage.max_discharge_power.value - already,
                max(0.0, after_loss - already * duration - reserve_eff) / duration,
            )
            room = max(0.0, room)
            centres_first = result.base.delivered_by_source_mwth[HEAT_CENTRES_SOURCE]
            haap_first = result.base.delivered_by_source_mwth[HAAPANIEMI_SOURCE]
            if displace_heat_centres_from_storage:
                displaced = min(centres_first, room)
            if displace_haap:
                haap_displaced = min(haap_first, room - displaced)
            if displaced + haap_displaced > 1e-9:
                result = _run(centres_first - displaced,
                              haap_first - haap_displaced if haap_displaced > 1e-9 else interval_haapaniemi_offer)
        extra["displacement"] += displaced * duration
        extra["haap_displaced"] += haap_displaced * duration
        if target_flag:
            target_charge += result.charge_by_source_mwth.get(HAAPANIEMI_SOURCE, 0.0) * duration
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
        haap_mw = (result.base.delivered_by_source_mwth[HAAPANIEMI_SOURCE]
                   + result.charge_by_source_mwth.get(HAAPANIEMI_SOURCE, 0.0))
        eb_mw = (result.base.delivered_by_source_mwth.get(ELECTRIC_BOILER_SOURCE, 0.0)
                 + result.charge_by_source_mwth.get(ELECTRIC_BOILER_SOURCE, 0.0))
        extra["eb_heat"] += eb_mw * duration
        extra["eb_direct"] += result.base.delivered_by_source_mwth.get(ELECTRIC_BOILER_SOURCE, 0.0) * duration
        extra["eb_el"] += eb_mw * duration  # 1 MWe per MWth (s1_hourly register)
        if price is not None:
            extra["chp_value"] += haap_mw * chp_power_to_heat * duration * price
            extra["eb_cost"] += eb_mw * duration * price
            if adders is not None:
                extra["eb_adder"] += eb_mw * duration * adders[index]
            hourly.append((price, haap_mw * chp_power_to_heat, result.storage_discharge_mwth, duration))
            if chp_fuel_eur_mwh is not None:
                fuel_cost += haap_mw * (1 + chp_power_to_heat) / chp_total_efficiency * duration * chp_fuel_eur_mwh
        smr_rejected_flags.append(result.rejected_by_source_mwth.get(SMR_SOURCE, 0.0) > 1e-9)
        opening_soc = result.storage.closing_mwhth
        max_soc = max(max_soc, opening_soc)
        min_soc = min(min_soc, opening_soc)

        if point.heat_demand_mwth > peak_demand:
            peak_demand = point.heat_demand_mwth
            peak_timestamp = point.step.start_utc.isoformat()

    haapaniemi_total = totals["haapaniemi"] + extra["haapaniemi_charge"]
    top_price = chp_top = chp_all = discharge_top = 0.0
    if hourly:
        ranked = sorted(hourly, key=lambda r: r[0], reverse=True)
        top = ranked[:max(1, len(ranked) // 10)]
        top_price = top[-1][0]
        chp_top = sum(r[1] * r[3] for r in top) / sum(r[3] for r in top)
        chp_all = sum(r[1] * r[3] for r in hourly) / sum(r[3] for r in hourly)
        discharge_top = sum(r[2] * r[3] for r in top)
    # Annual closure: demand = direct deliveries + discharge + unmet; store: opening + charge - loss - discharge = closing.
    direct = totals["haapaniemi"] + totals["heat_centres"] + extra["smr_delivered"] + extra["eb_direct"]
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
        price_controlled=prices is not None,
        haapaniemi_displaced_mwhth=extra["haap_displaced"],
        electric_boiler_heat_mwhth=extra["eb_heat"],
        electric_boiler_electricity_mwhe=extra["eb_el"],
        chp_electricity_value_eur=extra["chp_value"],
        electric_boiler_cost_eur=extra["eb_cost"],
        high_price_hours=high_hours,
        low_price_hours=low_hours,
        top_decile_price_eur_mwh=top_price,
        chp_mean_mw_top_decile=chp_top,
        chp_mean_mw_all=chp_all,
        storage_discharge_top_decile_mwhth=discharge_top,
        seasonal_target=seasonal_target,
        chp_fuel_eur_mwh=chp_fuel_eur_mwh or 0.0,
        chp_breakeven_charge_hours=breakeven_hours,
        chp_charge_blocked_hours=blocked_hours,
        chp_fuel_cost_eur=fuel_cost,
        target_charge_mwhth=target_charge,
        soc_on_target_date_mwhth=soc_on_target if soc_on_target is not None else 0.0,
        electric_boiler_adder_cost_eur=extra["eb_adder"],
        electric_boiler_cheap_hours=eb_cheap_hours,
    )
