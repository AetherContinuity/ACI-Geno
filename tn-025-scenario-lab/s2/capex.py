"""Mission-010 screening assumptions, not vendor quotes or complete project CAPEX."""
import json
from math import isfinite

def annualize(capex,rate,years):
    if not all(isfinite(x) for x in (capex,rate,years)) or capex<0 or rate<0 or years<=0:
        raise ValueError("invalid capital assumptions")
    return capex/years if rate==0 else capex*rate/(1-(1+rate)**(-years))

def screen(technology, electrolysis_mw=30, methane_kg_h=1000, rate=.05, years=20):
    unit={"alk":1900,"pem":2300,"soec":3000,"pa":None}[technology]
    e=None if unit is None else unit*electrolysis_mw*1000
    return [dict(technology=technology,electrolysis_eur=e,methanation_eur=m,
        partial_capex_eur=None if e is None else e+m,
        partial_annual_capital_eur=None if e is None else annualize(e+m,rate,years),
        rate=rate,years=years,methanation_eur_kw=u,
        missing=["engine plant","methane storage and conditioning","H2 buffer","CO2 capture and buffer","steam connection","site and grid scope reconciliation","stack replacement"],
        evidence={"electrolysis":"M010-020 ACER ALK/PEM; SOEC analyst sensitivity; PA unknown","methanation":"M010-019 heterogeneous scope sensitivity"})
        for u in (400,750,1000,1500) for m in (methane_kg_h*13.89*u,)]

if __name__=="__main__":
    print(json.dumps([r for t in ("alk","pem","pa","soec") for rate in (.03,.05,.08) for r in screen(t,rate=rate)],indent=2))
