"""Illustrative PtX charging experiment, not calibrated equipment or dispatch forecast."""
import csv,json,sys
from pathlib import Path
from s1_electrochemistry import Cell,plant_point
from s1_mass_storage import MassStorage
from s1_synthesis import Synthesis
from s1_chemical_storage import ChemicalStorage
# Reuse actual E02 chronology; synthetic equipment and source profile.
rows=json.loads(Path(sys.argv[1]).read_text())["rows"]
series=[r for r in rows if r["mode"]=="D0_B_exit"]
assert len(series)==8784
cell=Cell("PEM",12000,1,333,1.23,1.48,.00012,.08,.001,.98,500,2000)
p=plant_point(cell,2000,temperature_k=333,rectifier_efficiency=.96,auxiliary_mw=.5,heat_available_mw=0)
reactor=Synthesis("CH4",1000,.3,.5,1)
ledger=[]; summaries=[]
for h_hours,c_hours in ((h,c) for h in (4,12,24,72) for c in (4,12,24,72)):
 for threshold in (50,100,200):
    h=MassStorage("H2","illustrative",p["hydrogen_kg_h"]*h_hours,0,p["hydrogen_kg_h"],1000,0,.5,0,0)
    c=MassStorage("CO2","illustrative",3000*c_hours,0,3000,3000,0,.1,0,0)
    m=ChemicalStorage("methane",24266.6667,0,0,100,145)
    hs=cs=ms=0.; totals=dict(hydrogen_kg=0.,co2_kg=0.,methane_kg=0.,electricity_mwh=0.,electricity_cost_eur=0.,reaction_heat_mwh=0.,rejected_co2_kg=0.)
    for i,r in enumerate(series):
        price=r["spot"]
        # capture availability is illustrative 16h/day, not measured.
        incoming_c=3000 if i%24<16 else 0
        incoming_h=p["hydrogen_kg_h"] if price<=threshold and h.capacity_kg-hs>=p["hydrogen_kg_h"] else 0
        # first charge buffers, then react using available mass.
        hc=h.step(opening_kg=hs,incoming_kg=incoming_h,requested_kg=0,duration_h=1)
        cc=c.step(opening_kg=cs,incoming_kg=incoming_c,requested_kg=0,duration_h=1)
        s=reactor.step(hydrogen_kg=min(hc["closing_kg"],h.discharge_kg_h),co2_kg=min(cc["closing_kg"],c.discharge_kg_h),product_headroom_kg=min(m.capacity_mwh-ms,m.charge_limit_mw)/.0139,requested_kg=1000,duration_h=1)
        hd=h.step(opening_kg=hc["closing_kg"],incoming_kg=0,requested_kg=s["hydrogen_used_kg"],duration_h=1)
        cd=c.step(opening_kg=cc["closing_kg"],incoming_kg=0,requested_kg=s["co2_used_kg"],duration_h=1)
        hs=hd["closing_kg"];cs=cd["closing_kg"]
        fuel=s["produced_kg"]*.0139
        md=m.step(opening_mwh=ms,production_mwh=fuel,delivery_mwh=0,requested_fuel_mwh=0,duration_h=1)
        ms=md["closing_mwh"]
        assert abs(md["accepted_mwh"]-fuel)<1e-7
        assert abs(hd["supplied_kg"]-s["hydrogen_used_kg"])<1e-7
        assert abs(cd["supplied_kg"]-s["co2_used_kg"])<1e-7
        electricity=(p["ac_mw"] if incoming_h else 0)+hc["auxiliary_mwh"]+cc["auxiliary_mwh"]+hd["auxiliary_mwh"]+cd["auxiliary_mwh"]+s["auxiliary_mwh"]
        vals=dict(hydrogen_kg=incoming_h,co2_kg=cc["accepted_kg"],methane_kg=s["produced_kg"],electricity_mwh=electricity,electricity_cost_eur=electricity*price,reaction_heat_mwh=s["reaction_heat_mwh"],rejected_co2_kg=cc["rejected_kg"])
        for k,v in vals.items():totals[k]+=v
        ledger.append(dict(h_hours=h_hours,c_hours=c_hours,threshold=threshold,hour=i,timestamp=r["timestamp"],spot=price,h2_stock_kg=hs,co2_stock_kg=cs,ch4_stock_mwh=ms,**vals))
    result=dict(h_hours=h_hours,c_hours=c_hours,threshold=threshold,closing_h2_kg=hs,closing_co2_kg=cs,closing_ch4_mwh=ms,**totals)
    result['capex_proxy_eur']={str(k):h.capacity_kg*k+c.capacity_kg*8.5 for k in (200,600,900)}
    summaries.append(result);print(json.dumps(result))
Path(sys.argv[2]).write_text(json.dumps(dict(summary=summaries,hourly=ledger),indent=2))
