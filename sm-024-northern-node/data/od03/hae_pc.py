import json, urllib.request, urllib.parse, datetime as dt, sys, time, os
B="https://aci-policy-proxy.ruotsalainen-marko.workers.dev/?meri="
def get(loc,a,b):
    q=f"api/port-call/v1/port-calls?locode={loc}&from={a:%Y-%m-%dT%H:%M:%SZ}&to={b:%Y-%m-%dT%H:%M:%SZ}"
    for i in range(4):
        try:
            r=urllib.request.Request(B+urllib.parse.quote(q,safe=''),headers={"User-Agent":"curl/8.5.0"})
            d=json.load(urllib.request.urlopen(r,timeout=120))
            if isinstance(d,dict) and d.get("status")==400: return None
            return d.get("portCalls",[])
        except Exception as e:
            print(" ",e,file=sys.stderr); time.sleep(5*(i+1))
    raise SystemExit("fail")
def fetch(loc,a,b,out):
    r=get(loc,a,b)
    if r is None:
        m=a+(b-a)/2; fetch(loc,a,m,out); fetch(loc,m,b,out); return
    for p in r: out[p["portCallId"]]=p
for loc in sys.argv[1:]:
    out={}
    a=dt.datetime(2025,1,1); end=dt.datetime(2026,3,1)
    while a<end:
        b=min(end,a+dt.timedelta(days=30)); fetch(loc,a,b,out); a=b
    json.dump(list(out.values()),open(f"{loc}_all.json","w"))
    print(loc,len(out),flush=True)
