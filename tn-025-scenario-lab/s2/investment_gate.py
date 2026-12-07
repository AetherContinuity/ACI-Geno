"""Conditional expansion screen. Missing evidence never authorizes investment."""
from math import isfinite

def assess(cashflows, availability, incremental_npv, available_funding,
           required_funding, minimum_availability=.95, minimum_years=2):
    if minimum_years<1 or not 0<=minimum_availability<=1:
        raise ValueError("invalid policy")
    values=[availability,incremental_npv,available_funding,required_funding]
    if cashflows is None or any(v is None for v in values):
        return {"decision":"defer","reasons":["missing_evidence"]}
    if any(v is None for v in cashflows):
        return {"decision":"defer","reasons":["missing_cashflow"]}
    if not all(isfinite(v) for v in values+list(cashflows)):
        raise ValueError("nonfinite evidence")
    if not 0<=availability<=1 or min(available_funding,required_funding)<0:
        raise ValueError("invalid evidence")
    reasons=[]
    if len(cashflows)<minimum_years: reasons.append("insufficient_history")
    elif min(cashflows[-minimum_years:])<=0: reasons.append("cashflow")
    if availability<minimum_availability: reasons.append("availability")
    if incremental_npv<=0: reasons.append("incremental_npv")
    if available_funding<required_funding: reasons.append("funding")
    return {"decision":"defer" if reasons else "eligible_for_review","reasons":reasons}
