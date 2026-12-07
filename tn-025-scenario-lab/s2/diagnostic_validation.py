"""Validate diagnostic balances without filling unknown values."""
from math import isfinite

def check_residual(value, tolerance=1e-7):
    if value is None:
        return "not_evaluable"
    if not isfinite(value) or abs(value)>tolerance:
        raise ValueError("balance residual: "+str(value))
    return "pass"

def validate_source(row):
    return check_residual(row["q_offered_mwh"]-row["q_received_mwh"]-
                          row["q_stored_mwh"]-row["q_curtailed_mwh"])

def validate_storage(row):
    return check_residual(row["balance_residual_mwh"])
