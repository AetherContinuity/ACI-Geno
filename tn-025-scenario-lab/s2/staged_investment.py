"""Capital-only screening; unequal service, no profitability ranking."""
from financing import staged

def screen(price=750, rate=.05, expansion_premium=.10):
    if price<=0 or rate<0 or expansion_premium<0:
        raise ValueError("invalid assumptions")
    unit=18434*price
    paths={"upfront":[(0,3*unit)],"staged":[(0,unit),(3,unit*(1+expansion_premium)),(6,unit*(1+expansion_premium))],"stop_after_one":[(0,unit)],"deferred":[(3,3*unit)]}
    return {name:dict(outlays=items,nominal_eur=sum(v for _,v in items),pv_eur=staged(items,rate),initial_eur=sum(v for y,v in items if y==0),scope="engine investment only; not equal service") for name,items in paths.items()}

if __name__=="__main__":
    import json
    print(json.dumps({str(p):screen(p) for p in (400,600,800,1000,1500)},indent=2))
