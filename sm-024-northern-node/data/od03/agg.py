import json, collections, re
PORTS=["FIOUL","FIKEM","FITOR","FIRAA","FIKOK","FIHKO","FIHEL"]
KEYS={"Finnlines":"finnlines","Transfennica":"transfennica","Tallink":"tallink","Wallenius":"wallenius","DFDS":"dfds","CMA CGM/Containerships":"cma cgm|containerships","X-Press Feeders":"x-press|xpress","Unifeeder":"unifeeder","Eckerö":"ecker","Viking":"viking","Wasaline":"wasaline|kvarken","MSC":"^msc|mediterranean shipping","Maersk":"maersk","Mann Lines":"mann lines","Spliethoff":"spliethoff","Wagenborg":"wagenborg","Bore":"bore ","Hapag":"hapag","Grimaldi":"grimaldi"}
def ata(p):
    t=[d.get("ata") for d in p.get("portAreaDetails") or [] if d.get("ata")]
    return min(t) if t else None
res={}
for L in PORTS:
    pc=[p for p in json.load(open(f"{L}_all.json")) if (ata(p) or "")[:4]=="2025"]
    foreign=[p for p in pc if not p.get("domesticTrafficArrival")]
    ops=collections.Counter()
    for p in foreign:
        names={a["name"].strip() for a in p.get("agentInfo") or [] if a["role"]==2}
        for n in names or {"(ei tietoa)"}: ops[n]+=1
    lines={}
    for k,rx in KEYS.items():
        n=sum(1 for p in foreign if any(re.search(rx,a["name"].lower()) for a in p.get("agentInfo") or [] if a["role"]==2))
        if n: lines[k]=n
    res[L]={"calls":len(pc),"foreign":len(foreign),"top":ops.most_common(8),"lines":lines}
    print(f"\n== {L}: kaikki {len(pc)}, ulkomailta {len(foreign)}")
    print("  nimetyt linjat:",lines)
    for n,c in ops.most_common(8): print(f"   {c:5d} {n}")
json.dump(res,open("linjat-2025.json","w"),ensure_ascii=False,indent=1)
