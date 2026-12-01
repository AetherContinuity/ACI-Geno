import json, urllib.request, sys
P="https://aci-pxweb-proxy.ruotsalainen-marko.workers.dev/?p=StatFin/uvliik/"
PORTS=["FIOUL","FIKEM","FITOR","FIRAA","FIKOK","FIHEL","FIHKO","FIKTK","FIRAU","FITKU"]
def q(t, sel):
    body={"query":[{"code":c,"selection":{"filter":"item","values":v}} for c,v in sel.items()],"response":{"format":"json-stat2"}}
    r=urllib.request.Request(P+t+".px",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","User-Agent":"curl/8.5.0"})
    d=json.load(urllib.request.urlopen(r,timeout=120))
    ids=d["id"]; size=d["size"]; val=d["value"]
    cats=[sorted(d["dimension"][i]["category"]["index"].items(), key=lambda x:x[1]) for i in ids]
    labels=[d["dimension"][i]["category"].get("label",{}) for i in ids]
    out=[]
    import itertools
    for n,combo in enumerate(itertools.product(*[[c for c,_ in cs] for cs in cats])):
        out.append(dict(zip(ids,combo))|{"v":val[n]})
    return out, labels
yrs=["2019","2023","2024","2025"]
a,_=q("12it",{"satama_2_20200101":PORTS,"tavaralaji_20_20200101":["SSS","002","003","004","005","006","007","015"],"suunta_10_20200101":["SSS","001","000"],"timeperiod_y":yrs,"contentscode":["uvliik-tonn"]})
b,_=q("12iz",{"satama_2_20200101":PORTS,"suunta_10_20200101":["SSS"],"liikennetyyppi_2_20200101":["SSS"],"timeperiod_y":yrs,"contentscode":["uvliik-tonn","teut"]})
c,lab=q("12ix",{"satama_2_20200101":PORTS,"ajoneuvolaji_40_20200101":["015","016"],"suunta_10_20200101":["SSS"],"timeperiod_y":yrs,"contentscode":["uvliik-maar","uvliik-tonn"]})
json.dump({"12it":a,"12iz":b,"12ix":c},open("satamat.json","w"))
print(len(a),len(b),len(c)); print(lab)
