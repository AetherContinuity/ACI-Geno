"""Partial cost screen, not profitability or equal-service comparison."""
import json
from pathlib import Path
from capex import annualize

def screen(data, rate=.05, years=20, stock_price=0):
    out=[]
    for r in data["rows"]:
        if not r["capacity_mwh"]: continue
        b=next(x for x in data["rows"] if not x["capacity_mwh"] and all(x[k]==r[k] for k in ("electrolyser_capacity_mw","methanation_kg_h","unavailable_engines")))
        cap=r["electrolyser_capacity_mw"]*3e6+r["methanation_kg_h"]*13.89*1000+r["engine_units"]*18.434e6+r["capacity_mwh"]/13.89/.45/.85*4000
        capital=annualize(cap,rate,years)
        delta=(r["import_cost_eur"]-b["import_cost_eur"])/2
        stock=(r["closing_ch4"]-b["closing_ch4"])*stock_price/2
        out.append(dict(electrolyser_mw=r["electrolyser_capacity_mw"],methanation_kg_h=r["methanation_kg_h"],outage=r["unavailable_engines"],storage_mwh=r["capacity_mwh"],partial_capex_eur=cap,annual_capital_eur=capital,annual_import_delta_eur=delta,annual_terminal_stock_credit_eur=stock,annual_partial_cost_eur=capital+delta-stock,avoided_unmet_mwh_two_years=b["unmet_electric"]-r["unmet_electric"],stress_min_ch4_mwh=r["stress_min_ch4"],missing_costs=["liquefaction","CO2 supply and capture","heat integration","site and grid","maintenance","stack replacement","CHP fuel changes","taxes"],missing_revenues=["heat value","exports","reserve"],grant_eur=0))
    return out

if __name__=="__main__":
    data=json.loads(Path(__file__).with_name("verified-ptx-sizing-results-2026-12-06.json").read_text())
    print(json.dumps({"source_run":data["run_id"],"rate":.05,"years":20,"stock_price":0,"limitations":["Two-year mean under synthetic stress; unequal delivered service","Zero stock credit is a conservative sensitivity, not market value","No complete lifecycle or profitability estimate"],"rows":screen(data)},indent=2))
