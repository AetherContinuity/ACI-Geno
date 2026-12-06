"""Screening only: no vendor quote, no inferred complete EPC cost."""
import json
from capex import annualize

def screen(power_mw=73.736,stock_mwh=24266.6667,rate=.05,years=20):
    mass=stock_mwh/13.89
    volume=mass/.45/.85 # assumed density t/m3 and usable fraction
    return [dict(power_mw=power_mw,stock_mwh=stock_mwh,methane_t=mass,
        gross_tank_m3=volume,engine_eur_kw=e,terminal_eur_m3=t,
        engine_capex_eur=power_mw*1000*e,terminal_capex_eur=volume*t,
        partial_annual_capital_eur=annualize(power_mw*1000*e+volume*t,rate,years),
        status="analyst sensitivity, not market estimate",
        exclusions=["liquefaction","initial fuel inventory","CHP heat integration scope","grid scope reconciliation","CNG alternative","shared infrastructure rights"])
        for e in (600,1000,1500) for t in (2000,4000,8000)]

REFERENCES={
 "engine_order_2022":"https://www.wartsila.com/investors/wartsila-as-an-investment/announced-orders",
 "engine_scope":"18 50SG engines, >100 MEUR; not full EPC",
 "hamina_2018":"https://news.cision.com/wartsila-corporation/r/financial-closing-gives-wartsila-the-go-ahead-for-building-the-new-hamina-lng-terminal,c2522934",
 "hamina_scope":"100 MEUR total investment, first 30000 m3 tank; not tank-only price",
 "satellite_scope":"https://www.wartsila.com/docs/default-source/oil-gas-documents/onshore/small-and-medium-scale-lng-terminals.pdf"
}
if __name__=="__main__":
    print(json.dumps(dict(references=REFERENCES,results=screen()),indent=2))
