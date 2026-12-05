"""Incremental electricity settlement against matched no-Satama comparator.
Not total profitability: excludes fuel, heat, export (legacy ledger lacks export),
CAPEX, taxes, and non-methane inventory valuation.
"""
import json,argparse
from pathlib import Path
from math import fsum,isfinite

def compare(case,base,stock_price):
    a,b=case["ledger"],base["ledger"]
    if len(a)!=len(b) or any(x["timestamp"]!=y["timestamp"] or x["spot"]!=y["spot"] for x,y in zip(a,b)):
        raise ValueError("unmatched chronology")
    if not isfinite(stock_price) or stock_price<0: raise ValueError("stock price")
    s=case["summary"]
    if s["retain_hp2"]!=base["summary"]["retain_hp2"]: raise ValueError("unmatched CHP")
    delta=fsum((x["import_mwh"]-y["import_mwh"])*x["spot"] for x,y in zip(a,b))
    inventory=s["closing_ch4"]-s["opening_ch4"]
    return dict(technology=s["technology"],retain_hp2=s["retain_hp2"],capacity_mwh=s["capacity_mwh"],
        initial_fill=s["initial_fill"],engine_price=s["engine_price"],hours=len(a),
        incremental_import_mwh=fsum(x["import_mwh"]-y["import_mwh"] for x,y in zip(a,b)),
        incremental_import_eur=delta,ptx_spot_value_eur=fsum(x["ptx"]*x["spot"] for x in a),
        engine_spot_value_eur=fsum(x["engine_mwh"]*x["spot"] for x in a),
        methane_inventory_change_mwh=inventory,methane_inventory_value_eur=inventory*stock_price,
        partial_incremental_cost_eur=delta-inventory*stock_price,
        stock_price_eur_mwh=stock_price,closing_h2_kg=a[-1]["h2"],closing_co2_kg=a[-1]["co2"],
        closing_heat_mwh=a[-1]["thermal"],closing_steam_mwh=a[-1]["steam"],
        unmet_heat_mwh=s["unmet_heat"],unmet_electric_mwh=s["unmet_electric"])

def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("output");p.add_argument("--stock-prices",nargs="+",type=float,default=[50,100,150]);a=p.parse_args()
    cases=json.loads(Path(a.input).read_text())
    bases={c["summary"]["retain_hp2"]:c for c in cases if not c["summary"]["capacity_mwh"]}
    results=[compare(c,bases[c["summary"]["retain_hp2"]],v) for c in cases if c["summary"]["capacity_mwh"] for v in a.stock_prices]
    Path(a.output).write_text(json.dumps(results,indent=2))
    for r in results: print(json.dumps(r))
if __name__=="__main__":main()
