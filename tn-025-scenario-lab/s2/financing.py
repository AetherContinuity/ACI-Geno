"""Scenario screening, not an award or a complete investment appraisal."""
from math import isfinite
from capex import annualize

def finance(capex, eligible_base, grant_rate, rate, years, firm_mw=0., capacity_price=0.):
    vals=(capex,eligible_base,grant_rate,rate,years,firm_mw,capacity_price)
    if not all(isfinite(x) for x in vals) or min(vals)<0 or years<=0 or grant_rate>1:
        raise ValueError("invalid financing scenario")
    grant=eligible_base*grant_rate
    if grant>capex: raise ValueError("grant exceeds capital in capital-only screen")
    net=capex-grant
    capital=annualize(net,rate,years)
    revenue=firm_mw*capacity_price
    return dict(capex_eur=capex,eligible_base_eur=eligible_base,grant_eur=grant,
        net_capex_eur=net,annual_capital_eur=capital,capacity_revenue_eur=revenue,
        residual_capital_eur=capital-revenue,firm_mw=firm_mw,
        status="hypothetical; excludes operating costs and other revenues")

def staged(stages, rate):
    """Discount dated capital outlays; no assumption of equal service across stages."""
    if not isfinite(rate) or rate<0: raise ValueError("rate")
    total=0.
    for year,net_capex in stages:
        if not all(isfinite(x) and x>=0 for x in (year,net_capex)):
            raise ValueError("invalid stage")
        total+=net_capex/(1+rate)**year
    return total

if __name__=="__main__":
    import json
    print(json.dumps([finance(250e6,200e6,g,.05,25,100,p)
        for g in (0,.2,.3,.4,.6) for p in (0,50000,100000,150000)],indent=2))
