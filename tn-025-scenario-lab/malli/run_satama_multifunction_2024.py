"""Historical price screening, not integrated dispatch; perfect foresight bound."""
import csv, hashlib, json, sys
from pathlib import Path
from datetime import datetime
from run_s1_manifest import _read_hourly_inputs
from demand.temperature_demand import calibrate_demand, calculate_demand
from s1_synthesis import REACTIONS
from s1_satama_control import charging_fraction

path=Path(sys.argv[1])
digest=hashlib.sha256(path.read_bytes()).hexdigest()
assert digest=="71c57ef1011f11b8c41d6a4a1e7c814f7e6ad7b61330b54b97466633742477b1"
with path.open() as f:
    prices=[(datetime.fromisoformat(r["timestamp_utc"]),float(r["price_eur_mwh"])) for r in csv.DictReader(f)]
inputs=_read_hourly_inputs(Path("tieto/syotteet/kuopio-savilahti-fmi-2024.csv"))
assert len(inputs)==8784 and [p.step.start_utc for p in inputs]==[t for t,v in prices]
points=calculate_demand(inputs,calibrate_demand(inputs,heat_annual_mwh=1015600,heat_base_mw=35,electricity_annual_mwh=606700,electricity_temperature_share=.3,balance_temperature_c=17))
# December 18-31 UTC stress, hypothetical obligation, not observed shortage.
n=len(prices)-336
results=[]
for product,lhv in (("CH4",13.89),("CH3OH",5.53)):
    h,c,p,w=REACTIONS[product]
    target=50*336*1000/(lhv*.5)
    for capacity in (10,15,20,30):
        rate=capacity*1000/52*p/h
        hours=target/rate
        for mode in ("flat","price","price_heat","causal_20","causal_40","causal_60"):
            for heat_value in (0,20,40):
                if mode!="price_heat" and heat_value!=0: continue
                schedule=[0.]*n
                if hours>n:
                    schedule=[1.]*n
                elif mode=="flat":
                    schedule=[hours/n]*n
                elif mode.startswith("causal_"):
                    accumulated=0.
                    for i in range(n):
                        schedule[i]=charging_fraction(price=prices[i][1],threshold=float(mode.split("_")[1]),remaining_hours=n-i,stock_kg=accumulated,target_kg=target,rate_kg_h=rate,capacity_kg=target)
                        accumulated=min(target,accumulated+rate*schedule[i])
                else:
                    order=sorted(range(n),key=lambda i:(capacity+rate*.0005)*prices[i][1]-(min(capacity*.15,points[i].heat_demand_mwth)*heat_value if mode=="price_heat" else 0))
                    left=hours
                    for i in order:
                        schedule[i]=min(1.,left)
                        left-=schedule[i]
                        if left<=0: break
                stock=cost=energy=heat=0.
                for i,fraction in enumerate(schedule):
                    kg=rate*fraction
                    stock+=kg
                    e=capacity*fraction+kg*.0005
                    energy+=e
                    cost+=e*prices[i][1]
                    heat+=min(capacity*.15*fraction,points[i].heat_demand_mwth)
                peak_stock=stock
                delivered=0.
                for i in range(n,len(prices)):
                    burn=min(stock,target/336)
                    stock-=burn
                    delivered+=burn*lhv*.5/1000
                    heat+=min(burn*lhv*.35/1000,points[i].heat_demand_mwth)
                results.append(dict(product=product,capacity_mw=capacity,mode=mode,heat_value=heat_value,electricity_mwh=energy,electricity_cost_eur=cost,heat_potential_mwh=heat,co2_t=peak_stock*c/p/1000,peak_stock_t=peak_stock/1000,closing_t=stock/1000,delivered_mwh=delivered,unmet_mwh=max(0,16800-delivered),heat_credit_eur=heat*heat_value))
Path(sys.argv[2]).write_text(json.dumps(dict(price_sha256=digest,results=results,limitations="Price and price_heat use perfect foresight; causal modes use current price and known deadline, fixed illustrative thresholds, no forecast; modeled demand calibrated to annual totals, not measured hourly heat. Heat demand cap is upper bound, not dispatch displacement. No minimum load, thermal dynamics, capture/compression, storage loss, grid constraints, actual reserve or subsidies. Equal target stock, zero terminal target; infeasible cases reported."),indent=2))
