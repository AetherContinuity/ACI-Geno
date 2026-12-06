"""Passive K00.1 diagnostics. Quantities are interval energy, not power."""
from math import isfinite, isclose
from diagnostic_economics import amount, totals

def source_rows(offers, selected, heat, duration_h):
    if not isfinite(duration_h) or duration_h <= 0:
        raise ValueError("invalid duration")
    chosen = {o.source:o for o in selected}
    rows = {}
    for o in offers:
        s = o.source
        t = chosen[s]
        offered = o.available_mwth * duration_h
        received = heat.base.delivered_by_source_mwth[s] * duration_h
        stored = heat.charge_by_source_mwth[s] * duration_h
        rejected = heat.rejected_by_source_mwth[s] * duration_h
        curtailed = offered - received - stored
        if not isclose(t.available_mwth*duration_h, received+stored+rejected, abs_tol=1e-7):
            raise ValueError("selected heat balance: "+s)
        fraction = (received+stored)/(t.available_mwth*duration_h) if t.available_mwth else 0.
        rows[s] = dict(q_offered_mwh=offered, q_received_mwh=received,
            q_stored_mwh=stored, q_curtailed_mwh=curtailed,
            q_selected_offer_mwh=t.available_mwth*duration_h,
            q_selected_unused_mwh=rejected, q_generated_mwh=None,
            q_unproduced_mwh=None, q_rejected_mwh=None, q_loss_mwh=None,
            fuel_input_mwh_lhv=t.fuel_mw_lhv*duration_h*fraction,
            chp_elec_gen_mwh=t.coupled_electricity_mw*duration_h*fraction,
            heat_elec_cons_mwh=heat.source_electricity_mw[s]*duration_h,
            status="modelled", physical_rejection_status="not_modelled")
    return rows

def storage_row(opening, charge, discharge, loss, closing):
    values=(opening,charge,discharge,loss,closing)
    if any(v is None for v in values):
        residual=None
    else:
        if any(not isfinite(v) or v < -1e-8 for v in values):
            raise ValueError("invalid storage quantity")
        residual=opening+charge-discharge-loss-closing
    return dict(opening_mwh=opening,charge_mwh=charge,discharge_mwh=discharge,
                loss_mwh=loss,closing_mwh=closing,balance_residual_mwh=residual)

def electricity_row(power, spot, duration_h):
    imported=power.imported_mw*duration_h
    exported=power.exported_mw*duration_h
    costs=dict(elec_procurement_cost_eur=amount(imported,spot),
               fuel_cost_eur=None,external_heat_cost_eur=None,other_cost_eur=None)
    revenues=dict(electricity_sales_revenue_eur=amount(exported,None),
                  other_sales_revenue_eur=None)
    return dict(grid_import_mwh=imported,grid_export_mwh=exported,
                costs=costs,revenues=revenues,**totals(costs,revenues))
