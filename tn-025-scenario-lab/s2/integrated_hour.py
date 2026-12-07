"""S2 chronological methane/heat/power integration primitive.
All flows are MWh or kg per one-hour interval. Synthetic parameters, not calibrated.
Caller supplies heat offers and demand; no perfect foresight.
"""
from dataclasses import dataclass, replace
from math import isclose
from s1_chemical_storage import ChemicalStorage, engine_output
from s1_synthesis import Synthesis
from coupled import coupled_step
from loads import Load
from engine_fleet import dispatch as fleet_dispatch
from chp_steam import divert, UNITS
from technology_cases import CASES, ElectrolysisState, step as electrolysis_step
from commitment import Limits, State, step as commit

@dataclass(frozen=True)
class Snapshot:
    hydrogen_kg: float = 0.
    co2_kg: float = 0.
    methane_mwh: float = 0.
    heat_mwh: float = 0.
    engine: State = State("off", 0., 24.)
    electrolysis: ElectrolysisState = ElectrolysisState()
    steam_mwh: float = 0.

def hour(opening, *, spot, heat_demand, electric_demand, offers, heat_priority,
         heat_config, storage, reactor, engine_limits, hydrogen_capacity,
         co2_capacity, hydrogen_rate, electrolyser_mw, co2_in, biomethane_in,
         price_threshold, engine_price, import_limit, export_limit,
         emergency=False, heat_recovery_fraction=0.8, electrolyser_heat_mw=0., supply_c=100., return_c=50., source_c=60., approach_c=5., capture_fraction=0., capture_heat_fraction=0.5, technology=None, steam_capacity_mwh=0., hp_steam_limit_t_h=0., fleet=None, unavailable_engines=0, engine_policy="price", reserve_request_mw=0., reserve_down_request_mw=0., release=False):
    """Trial dispatch is pure; only the selected closing state is returned.
    Engine may trip on fuel shortage; report it explicitly.
    PtX is curtailed as a whole if its electricity is not served.
    CO2 capture and gas conditioning costs/energy are not yet represented.
    """
    if not supply_c>return_c or approach_c<=0:
        raise ValueError("invalid heat exchanger temperatures")
    if not 0<=capture_fraction<=1 or not 0<=capture_heat_fraction<=1:
        raise ValueError("capture envelope")
    for enable in (True, False):
        h_in=min(hydrogen_rate,max(0.,hydrogen_capacity-opening.hydrogen_kg)) if enable and spot<=price_threshold and spot<engine_price else 0.
        trial_offers=tuple(offers)
        hp_steam=0.
        hp_e_loss=0.
        hp_q_loss=0.
        el_state=opening.electrolysis
        steam_used=0.
        el_power=electrolyser_mw*h_in/hydrogen_rate if hydrogen_rate else 0.
        if technology is not None:
            request=electrolyser_mw if enable and spot<=price_threshold and spot<engine_price else 0.
            if enable and not emergency:
                request=min(electrolyser_mw,request+max(0.,reserve_down_request_mw))
            el_state, el=electrolysis_step(CASES[technology],opening.electrolysis,
                rated_mw=electrolyser_mw,request_mw=request,
                steam_heat_mwh=opening.steam_mwh,headroom_kg=max(0.,hydrogen_capacity-opening.hydrogen_kg),
                keep_hot=enable)
            h_in=el["h2_kg"]
            el_power=el["electric_mwh"]
            steam_used=el["external_heat_mwh"]
        c_in=min(co2_in,max(0.,co2_capacity-opening.co2_kg))
        headroom=max(0.,min(storage.capacity_mwh-opening.methane_mwh,storage.charge_limit_mw)-biomethane_in)
        s=reactor.step(hydrogen_kg=opening.hydrogen_kg+h_in if enable else 0.,
                       co2_kg=opening.co2_kg+c_in,product_headroom_kg=headroom/.0139,
                       requested_kg=reactor.capacity_kg_h,duration_h=1.)
        fuel=s["produced_kg"]*.0139
        efficiency=fleet.efficiency if fleet is not None else .45
        target=engine_limits.maximum_mw if emergency or spot>=engine_price else 0.
        if engine_policy in ("deficit","reserve"):
            zero_recovery=replace(offers[0],source="satama_recovered",available_mwth=0.,coupled_electricity_mw=0.,electricity_mw_per_mwth=0.,fuel_mw_lhv=0.)
            reference=coupled_step(heat_demand_mwth=heat_demand,offers=tuple(offers)+(zero_recovery,),
                heat_priority=["satama_recovered"]+list(heat_priority),config=heat_config,
                opening_storage_mwhth=opening.heat_mwh,duration_h=1.,
                loads=[Load("service",electric_demand,0)],
                heat_load_priorities={o.source:1 for o in offers if o.electricity_mw_per_mwth>0},
                independent_generation_mw=0.,import_limit_mw=import_limit,
                export_limit_mw=export_limit,heat_first=True)
            deficit=reference["power"].unmet_mw
            target=min(engine_limits.maximum_mw,max(engine_limits.minimum_mw,deficit)) if deficit>1e-8 else 0.
            # K-TALVI v0.3: release = varanto vapautettu todellisesta signaalista (täysi teho, ei varantotavoitetta)
            if engine_policy=="reserve" and (release or (not emergency and spot>=engine_price and opening.methane_mwh>storage.reserve_mwh)):
                target=engine_limits.maximum_mw
        # Additional hypothetical reserve request, bounded by physical commitment below.
        if not emergency and opening.methane_mwh>storage.reserve_mwh:
            target=min(engine_limits.maximum_mw,target+max(0.,reserve_request_mw))
        # Conservative start gate: opening stock alone must cover minimum run.
        available=max(0.,opening.methane_mwh*(1-storage.loss_fraction_per_hour)-(0. if emergency or release else storage.reserve_mwh))
        if opening.engine.mode=="off" and available < engine_limits.maximum_mw/efficiency*max(1.,engine_limits.minimum_up_h):
            target=0.
        e=commit(engine_limits,opening.engine,target,1.)
        fleet_out=None
        if fleet is not None:
            fleet_out=fleet_dispatch(fleet,requested_mw=e.power_mw,fuel_available_mwh=min(available,storage.discharge_limit_mw),unavailable=unavailable_engines)
            if e.mode=='running' and fleet_out['electricity_mwh']<engine_limits.minimum_mw:
                e=State('off',0.,1.)
                fleet_out=fleet_dispatch(fleet,requested_mw=0.,fuel_available_mwh=0.,unavailable=unavailable_engines)
            else:
                e=replace(e,power_mw=fleet_out['electricity_mwh'])
        m=storage.step(opening_mwh=opening.methane_mwh,production_mwh=fuel,
                       delivery_mwh=biomethane_in,requested_fuel_mwh=e.power_mw/efficiency,
                       duration_h=1.,emergency=emergency or release)
        trip=m["unmet_fuel_mwh"]>1e-8
        if trip:
            e=State("off",0.,1.)
            m=storage.step(opening_mwh=opening.methane_mwh,production_mwh=fuel,delivery_mwh=biomethane_in,requested_fuel_mwh=0.,duration_h=1.,emergency=emergency or release)
        out=engine_output(m["used_mwh"],efficiency,fleet.heat_fraction if fleet is not None else .40)
        exhaust=m["used_mwh"]*fleet.exhaust_fraction if fleet is not None else 0.
        # Capture limited by assumed high-grade heat and remaining CO2 buffer.
        emitted=m["used_mwh"]/.0139*44.009/16.043
        remaining_co2=opening.co2_kg+c_in-s["co2_used_kg"]
        captured=min(emitted*capture_fraction,max(0.,co2_capacity-remaining_co2),(exhaust if fleet is not None else out["recoverable_heat_mwh"]*capture_heat_fraction)*1000.) if enable else 0.
        capture_heat=captured/1000.
        capture_power=captured/1000.*.15
        ptx=el_power+s["auxiliary_mwh"]+capture_power
        # Direct return-water preheat; ideal exchanger bound, no heat pump.
        low_grade_heat=electrolyser_heat_mw*h_in/hydrogen_rate if hydrogen_rate else 0.
        if technology is not None:
            low_grade_heat=el["recoverable_heat_mwh"]
            source_c=CASES[technology].source_c
        direct=min(low_grade_heat*heat_recovery_fraction,heat_demand*max(0.,min(1.,(source_c-approach_c-return_c)/(supply_c-return_c))))
        steam_remaining=opening.steam_mwh-steam_used
        # CHP steam is charged only from actual dispatched CHP heat, below.
        # Reserve a proportional bypass in the offer, then reconcile actual firing.
        if technology=="soec" and enable and hp_steam_limit_t_h>0:
            adjusted=[]
            for o in offers:
                unit={"haapaniemi_2":"HP2","haapaniemi_3":"HP3"}.get(o.source)
                if unit and o.available_mwth>0:
                    u=UNITS[unit]
                    fraction=min(.2,hp_steam_limit_t_h/u["steam_t_h"],
                        max(0.,steam_capacity_mwh-steam_remaining)/(o.available_mwth+o.coupled_electricity_mw))
                    adjusted.append(replace(o,available_mwth=o.available_mwth*(1-fraction),
                        coupled_electricity_mw=o.coupled_electricity_mw*(1-fraction)))
                else:
                    adjusted.append(o)
            trial_offers=tuple(adjusted)
        steam_charge=min(max(0.,steam_capacity_mwh-steam_remaining),s["reaction_heat_mwh"]*heat_recovery_fraction) if technology=="soec" else 0.
        exhaust_steam=min(max(0.,steam_capacity_mwh-steam_remaining-steam_charge),max(0.,exhaust-capture_heat)*heat_recovery_fraction) if technology=="soec" else 0.
        steam_closing=steam_remaining+steam_charge+exhaust_steam
        recovered=(out["recoverable_heat_mwh"]-capture_heat+s["reaction_heat_mwh"])*heat_recovery_fraction-steam_charge-exhaust_steam
        # Heat recovery is a bounded offer, never counted twice as generation.
        seed=offers[0]
        waste=replace(seed,source="satama_recovered",available_mwth=recovered,
                      coupled_electricity_mw=0.,electricity_mw_per_mwth=0.,fuel_mw_lhv=0.)
        r=coupled_step(heat_demand_mwth=heat_demand-direct,offers=trial_offers+(waste,),
            heat_priority=["satama_recovered"]+list(heat_priority),config=heat_config,
            opening_storage_mwhth=opening.heat_mwh,duration_h=1.,
            loads=[Load("service",electric_demand,0),Load("ptx",ptx,2)],
            heat_load_priorities={o.source:1 for o in offers if o.electricity_mw_per_mwth>0},
            independent_generation_mw=out["electricity_mwh"],import_limit_mw=import_limit,
            export_limit_mw=export_limit,heat_first=True)
        if r["allocation"]["ptx"]["unmet_mw"]>1e-8:
            continue
        # Reconcile bypass with dispatched heat, not installed capacity.
        for original, adjusted in zip(offers,trial_offers):
            if adjusted.available_mwth<original.available_mwth and adjusted.available_mwth>0:
                delivered=r["heat"].base.delivered_by_source_mwth.get(adjusted.source,0.)
                delivered+=r["heat"].charge_by_source_mwth.get(adjusted.source,0.)
                firing=min(1.,delivered/adjusted.available_mwth)
                hp_e_loss+=(original.coupled_electricity_mw-adjusted.coupled_electricity_mw)*firing
                hp_q_loss+=(original.available_mwth-adjusted.available_mwth)*firing
        hp_steam=min(max(0.,steam_capacity_mwh-steam_closing),hp_e_loss+hp_q_loss)
        steam_closing+=hp_steam
        hs=opening.hydrogen_kg+h_in-s["hydrogen_used_kg"]
        cs=opening.co2_kg+c_in-s["co2_used_kg"]+captured
        # Existing heat-balance closing state is extracted by caller adapter.
        assert isclose(opening.methane_mwh-m["loss_mwh"]+m["accepted_mwh"]-m["used_mwh"],m["closing_mwh"],abs_tol=1e-7)
        if not (-1e-7 <= hs <= hydrogen_capacity+1e-7 and -1e-7 <= cs <= co2_capacity+1e-7):
            raise ValueError("material inventory balance outside tolerance")
        # Only round floating-point residuals after checking the physical bounds.
        hs=min(hydrogen_capacity,max(0.,hs))
        cs=min(co2_capacity,max(0.,cs))
        return dict(hydrogen_kg=hs,co2_kg=cs,methane_mwh=m["closing_mwh"],
                    engine=e,engine_trip=trip,electrolysis=el_state,steam_mwh=steam_closing,steam_used_mwh=steam_used,steam_charge_mwh=steam_charge,exhaust_steam_mwh=exhaust_steam,engine_exhaust_mwh=exhaust,unit_powers_mw=fleet_out["unit_powers_mw"] if fleet_out is not None and not trip else [],hp_steam_mwh=hp_steam,hp_e_loss_mwh=hp_e_loss,hp_q_loss_mwh=hp_q_loss,heat=r["heat"],power=r["power"],
                    allocation=r["allocation"],synthesis=s,storage=m,
                    diagnostic_offers=r["diagnostic_offers"],diagnostic_selected=r["diagnostic_selected"],diagnostic_generation_mw=r["generation_mw"],
                    ptx_mwh=ptx,recovered_heat_mwh=recovered+direct,electrolyser_heat_mwh=low_grade_heat,direct_preheat_mwh=direct,unrecovered_electrolyser_heat_mwh=low_grade_heat-direct,
                    captured_co2_kg=captured,emitted_co2_kg=emitted-captured,capture_heat_mwh=capture_heat,capture_power_mwh=capture_power,rejected_co2_kg=co2_in-c_in,engine_output=out)
    raise RuntimeError("No feasible dispatch even with PtX disabled")
