"""Conditional service comparator, not a capacity entitlement or dispatch model."""
import json
from capex import annualize

def screen(own_fraction, hours=168, power=73.736, efficiency=.502, fuel_mwh=24266.6667,
           engine_eur_kw=1000, terminal_eur_m3=4000, rate=.05, years=20):
    if not 0<=own_fraction<=1 or hours<=0 or power<=0 or not 0<efficiency<=1 or fuel_mwh<0:
        raise ValueError("invalid scenario")
    own=power*own_fraction
    contracted=power-own
    required=power*hours/efficiency
    own_stock=fuel_mwh*own_fraction
    shared_stock=fuel_mwh-own_stock
    avoided=annualize(contracted*1000*engine_eur_kw+shared_stock/13.89/.45/.85*terminal_eur_m3,rate,years)
    return dict(own_mw=own,contracted_mw=contracted,own_stock_mwh=own_stock,
        contracted_stock_mwh=shared_stock,required_fuel_mwh=required,
        fuel_shortfall_mwh=max(0,required-fuel_mwh),
        avoided_partial_capital_eur_year=avoided,
        capital_only_service_ceiling_eur_kw_year=avoided/(contracted*1000) if contracted else None,
        requires_ve2=contracted>0,contract_confirmed=False,
        excludes=["fuel price","heat value","variable service charges","network","N-1","common cause","liquefaction","ownership and crisis rights"],
        source="https://www.ymparisto.fi/fi/osallistu-ja-vaikuta/ymparistovaikutusten-arviointi/mustakorven-datakeskus-kuopio")
if __name__=="__main__":
    print(json.dumps([screen(f,hours=h) for f in (0,.5,1) for h in (24,72,168,336,753)],indent=2))
