#!/usr/bin/env python3
"""FMI Savilahti hourly observations; sequential WFS slices, no interpolation."""
from __future__ import annotations
import argparse, csv, hashlib, json, math, os, re, sys, time
import urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone

BASE="https://opendata.fmi.fi/wfs"
SID="101586"
PARAM="TA_PT1H_AVG"
UA="ACI-Geno-TN025-FMI/1.0"
AID=re.compile(r"[a-z0-9][a-z0-9_-]{0,63}")

def now():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00","Z")

def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":UA})
    try:
        with urllib.request.urlopen(req,timeout=120) as r: return r.status,r.read()
    except urllib.error.HTTPError as e: return e.code,e.read()

def query(**p): return BASE+"?"+urllib.parse.urlencode(p)
def station_url():
    return query(service="WFS",version="2.0.0",request="getFeature",storedquery_id="fmi::ef::stations")
def observation_url(a,b):
    # TA_PT1H_AVG is labelled by hour end; output is indexed by hour start.
    return query(service="WFS",version="2.0.0",request="getFeature",
        storedquery_id="fmi::observations::weather::hourly::simple",fmisid=SID,
        parameters=PARAM,starttime=(a+timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        endtime=b.strftime("%Y-%m-%dT%H:%M:%SZ"))
def lname(tag): return tag.rsplit("}",1)[-1]

def verify_station(raw):
    try: root=ET.fromstring(raw)
    except ET.ParseError: raise ValueError("asematietojen XML ei jäsenny") from None
    found=[]
    for node in root.iter():
        if lname(node.tag)!="EnvironmentalMonitoringFacility": continue
        ids=[(x.text or "").strip() for x in node.iter() if lname(x.tag)=="identifier"]
        names=[(x.text or "").strip() for x in node.iter() if lname(x.tag)=="name"]
        if any(x==SID or x.rstrip("/").endswith("/"+SID) for x in ids) and any("savilahti" in n.casefold().replace(" ","") for n in names):
            found.append({"fmisid":SID,"nimi":next(n for n in names if "sav" in n.casefold())})
    if len(found)!=1: raise ValueError("FMI-asemarekisteri ei vahvistanut yksikäsitteisesti asemaa 101586")
    return found[0]

def parse_observations(raw):
    try: root=ET.fromstring(raw)
    except ET.ParseError: raise ValueError("havaintovastauksen XML ei jäsenny") from None
    elems=[x for x in root.iter() if lname(x.tag)=="BsWfsElement"]
    if not elems:
        if lname(root.tag)=="FeatureCollection": return {}
        raise ValueError("havaintovastauksesta puuttuvat BsWfsElement-rivit")
    out={}
    seen=set()
    for el in elems:
        f={lname(x.tag):(x.text or "").strip() for x in el}
        if f.get("ParameterName") and f["ParameterName"]!=PARAM: raise ValueError("vastauksessa väärä suure")
        stamp=f.get("Time")
        if not stamp: raise ValueError("havaintoriviltä puuttuu aikaleima")
        try: t=datetime.strptime(stamp,"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        except ValueError: raise ValueError("havaintorivin aikaleima ei ole UTC-tuntileima") from None
        if t.minute or t.second or t.microsecond: raise ValueError("havaintorivin aikaleima ei ole tasatunti")
        # A timestamp identifies a source row even when its value is missing.
        # Reject duplicates before interpreting the value, including NaN/empty rows.
        if t in seen: raise ValueError("havaintovastauksessa kaksoisaikaleima")
        seen.add(t)
        value=f.get("ParameterValue")
        if value in (None,"","NaN","nan","NULL"): continue
        try: v=float(value)
        except ValueError: raise ValueError("havaintorivin lämpötila ei ole numero") from None
        if not math.isfinite(v): continue
        t-=timedelta(hours=1)
        out[t]=v
    return out

def hours(a,b):
    out=[]
    while a<b: out.append(a); a+=timedelta(hours=1)
    return out

class AcquisitionError(RuntimeError):
    def __init__(self,msg,attempts,data=None,station=None):
        super().__init__(msg)
        self.attempts=attempts
        self.data=data or {}
        self.station=station

def fetch_series(start,end,fetch=get,pause=.5):
    a=datetime.combine(start,datetime.min.time(),timezone.utc)
    b=datetime.combine(end,datetime.min.time(),timezone.utc)
    if b<=a: raise ValueError("virheellinen aikaväli")
    attempts=[]
    def request(url,kind,lo=None,hi=None):
        t0=now()
        try: status,body=fetch(url)
        except Exception:
            t1=now(); x={"http_tila":None,"alku":t0,"loppu":t1,"runko":"lahde_virhe","luokka":kind}
            if lo is not None: x.update(jakso_alku=lo.isoformat(),jakso_loppu=hi.isoformat())
            attempts.append(x); raise AcquisitionError("FMI-verkkopyyntö epäonnistui",attempts) from None
        t1=now(); x={"http_tila":status,"alku":t0,"loppu":t1,"runko":"ok" if 200<=status<300 else "lahde_virhe","luokka":kind}
        if lo is not None: x.update(jakso_alku=lo.isoformat(),jakso_loppu=hi.isoformat())
        attempts.append(x)
        if not 200<=status<300: raise AcquisitionError("FMI palautti HTTP-virheen",attempts)
        return body
    try: station=verify_station(request(station_url(),"asema"))
    except ValueError as e:
        if attempts: attempts[-1]["runko"]="epailyttava"
        raise AcquisitionError(str(e),attempts) from None
    data={}
    cur=a
    while cur<b:
        end=min(cur+timedelta(days=7),b)
        try:
            part=parse_observations(request(observation_url(cur,end),"havainto",cur,end))
        except AcquisitionError as e:
            raise AcquisitionError(str(e),attempts,data.copy(),station) from None
        except ValueError as e:
            if attempts: attempts[-1]["runko"]="epailyttava"
            raise AcquisitionError(str(e),attempts,data.copy(),station) from None
        for t,v in part.items():
            if not cur<=t<end or t in data:
                attempts[-1]["runko"]="epailyttava"
                raise AcquisitionError("FMI-palautteen aikaraja tai yksikäsitteisyysvirhe",attempts)
            data[t]=v
        cur=end
        if cur<b and pause: time.sleep(pause)
    expected=hours(a,b)
    return station,data,[t for t in expected if t not in data],attempts

def write_outputs(root,aid,start,end,station,data,missing,attempts,run_id,run_attempt,pr):
    sy=os.path.join(root,"tieto","syotteet"); os.makedirs(sy,exist_ok=True)
    if any(os.path.exists(os.path.join(sy,aid+s)) for s in (".csv",".json")): raise FileExistsError("aineisto_id on jo käytössä")
    a=datetime.combine(start,datetime.min.time(),timezone.utc); b=datetime.combine(end,datetime.min.time(),timezone.utc)
    expected=hours(a,b); complete=not missing and len(data)==len(expected)
    hid=f"actions:{run_id}:{run_attempt}"; csvsha=manifestsha=None
    if complete:
        raw=("aika_utc,lampotila_c\n"+"".join(f"{t.strftime('%Y-%m-%dT%H:%M:%SZ')},{repr(data[t])}\n" for t in expected)).encode()
        csvsha=hashlib.sha256(raw).hexdigest()
        with open(os.path.join(sy,aid+".csv"),"xb") as f: f.write(raw)
        full_year=start==date(start.year,1,1) and end==date(start.year+1,1,1)
        manifest={
          "skeema":"tn025-syote/1","aineisto_id":aid,"haku_id":hid,"data":aid+".csv","sha256":csvsha,
          "suure":"ulkolampotila","yksikko":"°C","aikaleima":"UTC","vali_sekuntia":3600,
          "alku_utc":a.strftime("%Y-%m-%dT%H:%M:%SZ"),"loppu_utc":b.strftime("%Y-%m-%dT%H:%M:%SZ"),
          "rivit":len(data),"kattavuus":"kalibrointivuosi" if full_year else "jatkuva-vali",
          "provenienssi":{"luokka":"O","aineistolaji":"havainto",
            "kuvaus":"Ilmatieteen laitoksen Kuopio Savilahden aseman TA_PT1H_AVG-tunnin keskiarvo; asemarekisteri vahvistettu samalla ajolla.",
            "lahde_url":"https://opendata.fmi.fi/wfs",
            "paikannin":f"FMI fmisid {SID}; {station['nimi']}; TA_PT1H_AVG; tunnin loppuleima siirretty tunnin alkuun",
            "epavarmuus":"Aseman mittaus ei yksin osoita koko Kuopion kaukolämpöalueen lämpötilan edustavuutta. Havaintorivit eivät toista fmisid-tunnistetta; asema vahvistettiin erillisestä FMI-asemarekisteristä ja fmisid välitettiin joka havaintopyyntöön.",
            "korvaa_paikallisen_havainnon":False},
          "rekisteri_viite":"tn-025-scenario-lab/S0-S1-aineistorekisteri.md#3",
          "julkaisu":{"luokka":"julkinen","lahdeviite":f"Ilmatieteen laitos, avoin data: Kuopio Savilahti (fmisid {SID}), {PARAM}.",
            "lisenssi":"CC BY 4.0; lähde ja asema attribuoitu."}}
        mraw=(json.dumps(manifest,ensure_ascii=False,indent=1)+"\n").encode()
        with open(os.path.join(sy,aid+".json"),"xb") as f: f.write(mraw)
        manifestsha=hashlib.sha256(mraw).hexdigest()
    else:
        d=os.path.join(root,"fmi-diagnostiikka"); os.makedirs(d,exist_ok=True)
        with open(os.path.join(d,aid+"-osittainen.csv"),"x",encoding="utf-8",newline="") as f:
            w=csv.writer(f,lineterminator="\n"); w.writerow(["aika_utc","lampotila_c"])
            for t in sorted(data): w.writerow([t.strftime("%Y-%m-%dT%H:%M:%SZ"),repr(data[t])])
    report={"aineisto_id":aid,"lahde":"FMI WFS","asema":station,"fmisid":SID,"suure":PARAM,"yksikko":"°C",
      "alku_utc":a.strftime("%Y-%m-%dT%H:%M:%SZ"),"loppu_utc":b.strftime("%Y-%m-%dT%H:%M:%SZ"),
      "odotetut_tunnit":len(expected),"saadyt_havainnot":len(data),
      "puuttuvat_tunnit":[t.strftime("%Y-%m-%dT%H:%M:%SZ") for t in missing],"puuttuvia":len(missing),
      "kalibrointivuosi_hyvaksyttavissa":complete,
      "pyyntojaksot":[{"alku":x.get("jakso_alku"),"loppu":x.get("jakso_loppu")} for x in attempts if x["luokka"]=="havainto"],
      "aikaleimasaanto":"FMI:n tunnin loppuun leimattu keskiarvo siirretty tunnin alkuun; UTC.",
      "csv_sha256":csvsha,"manifesti_sha256":manifestsha}
    d=os.path.join(root,"fmi-diagnostiikka"); os.makedirs(d,exist_ok=True)
    with open(os.path.join(d,aid+"-raportti.json"),"w",encoding="utf-8") as f: json.dump(report,f,ensure_ascii=False,indent=2); f.write("\n")
    logged=[]
    for i,x in enumerate(attempts,1):
        runko=x.get("runko","ok")
        logged.append({"jarjestys":i,"alku_utc":x["alku"],"loppu_utc":x["loppu"],"http_tila":x["http_tila"],
                       "runko":runko,"virhe_luokka":None if runko=="ok" else "muu"})
    failure=any(x.get("runko") not in (None,"ok") for x in attempts)
    row={"skeema":"tn025-haku/1","haku_id":hid,"alku_utc":attempts[0]["alku"],"loppu_utc":attempts[-1]["loppu"],
      "ymparisto":"actions","tekija":"tieto-fmi-savilahti-workflow","laji":"julkinen-haku",
      "tarkoitus":"Kuopio Savilahden FMI-asemahavaintojen erillinen keruu TN-025:n lämpötilakalibroinnin aineistotarkastukseen.",
      "kohde":{"lahde":"Ilmatieteen laitos WFS","proxy":None},
      "pyynto":{"menetelma":"GET","reitti":"/wfs","parametrit":{"asemarekisteri":"fmi::ef::stations",
        "storedquery_id":"fmi::observations::weather::hourly::simple","fmisid":SID,"parameters":PARAM,
        "start":a.strftime("%Y-%m-%dT%H:%M:%SZ"),"end":b.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "jaksot":report["pyyntojaksot"]},"post_runko":None},
      "yritykset":logged,"tila":"virhe" if failure else ("ok" if complete else "tyhja"),"raskas":False,
      "valmis_haku":{"tarkistettu":True,"viitteet":["ogas3:tools/itameri_lampotila.py"],
        "perustelu":"OGAS3:n tallennettu Savilahden sarja alkaa lokakuusta 2025 eikä kata vuotta 2024; tässä haetaan vuoden 2024 havaintosarja."},
      "uudelleenhaku":None,
      "tulos":({"tyyppi":"repo-polku","paikannin":f"tieto/syotteet/{aid}.csv","sha256":csvsha,"manifesti_sha256":manifestsha}
        if complete else {"tyyppi":"ei-julkaistu","paikannin":None,"sha256":None,"manifesti_sha256":None}),
      "opas_viite":f"PROXYOPAS.md#fmi-wfs@{os.environ.get('GITHUB_SHA','unknown')[:12]}",
      "kuivaharjoitus":False,"ajotodiste":{"actions_run_id":run_id,"actions_run_attempt":int(run_attempt),"pr":pr,"ehdokas_sha256":None},
      "ihmistarkastus":{"tarkistaja":None,"aika_utc":None,"runko_ja_ansat":None,"julkaisu_ja_salaisuus":None}}
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
    from validoi_tieto import ehdokas_tiiviste
    row["ajotodiste"]["ehdokas_sha256"]=ehdokas_tiiviste(row)
    os.makedirs(os.path.join(root,"tieto","loki"),exist_ok=True)
    with open(os.path.join(root,"tieto","loki","haut.jsonl"),"a",encoding="utf-8") as f: f.write(json.dumps(row,ensure_ascii=False)+"\n")
    print(f"FMI-haku: {'täydellinen' if complete else 'puutteellinen'}; havaintoja={len(data)}; puuttuvia={len(missing)}")
    print(f"haku_id={hid}"); print(f"csv_sha256={csvsha or 'ei-julkaistua-csv:tä'}")
    print(f"manifesti_sha256={manifestsha or 'ei-manifestia'}")
    if not complete: raise RuntimeError("FMI-sarja ei ole aukoton; kalibrointivuotta ei hyväksytä")

def main(argv=None):
    ap=argparse.ArgumentParser()
    ap.add_argument("--alku",default="2024-01-01"); ap.add_argument("--loppu",default="2025-01-01")
    ap.add_argument("--aineisto-id",default="kuopio-savilahti-fmi-2024"); ap.add_argument("--pr",default=None)
    ap.add_argument("--repo-juuri",default="."); a=ap.parse_args(argv)
    if not AID.fullmatch(a.aineisto_id): print("VIRHE: virheellinen aineisto_id",file=sys.stderr); return 2
    try: start,end=date.fromisoformat(a.alku),date.fromisoformat(a.loppu)
    except ValueError: print("VIRHE: päivät muodossa YYYY-MM-DD",file=sys.stderr); return 2
    if start!=date(2024,1,1) or end!=date(2025,1,1):
        print("VIRHE: ensimmäinen toteutus rajattu vuoden 2024 kalenterivuoteen",file=sys.stderr); return 2
    rid,att=os.environ.get("GITHUB_RUN_ID"),os.environ.get("GITHUB_RUN_ATTEMPT")
    if not rid or not att: print("VIRHE: työkalu on tarkoitettu GitHub Actions -ajoon",file=sys.stderr); return 2
    sy=os.path.join(os.path.abspath(a.repo_juuri),"tieto","syotteet")
    if any(os.path.exists(os.path.join(sy,a.aineisto_id+x)) for x in (".csv",".json")):
        print("VIRHE: aineisto_id on jo käytössä; hakua ei tehty",file=sys.stderr); return 2
    try:
        station,data,missing,attempts=fetch_series(start,end)
        write_outputs(os.path.abspath(a.repo_juuri),a.aineisto_id,start,end,station,data,missing,attempts,rid,att,a.pr)
        return 0
    except AcquisitionError as exc:
        attempts=exc.attempts or [{"http_tila":None,"alku":now(),"loppu":now(),"luokka":"havainto","runko":"lahde_virhe"}]
        partial=exc.data
        expected=hours(datetime(2024,1,1,tzinfo=timezone.utc),datetime(2025,1,1,tzinfo=timezone.utc))
        missing=[t for t in expected if t not in partial]
        station=exc.station or {"fmisid":SID,"nimi":"ei vahvistettu"}
        try: write_outputs(os.path.abspath(a.repo_juuri),a.aineisto_id,start,end,station,partial,missing,attempts,rid,att,a.pr)
        except Exception: pass
        print(f"VIRHE: FMI-keruu keskeytyi ({type(exc).__name__})",file=sys.stderr); return 1
    except Exception as exc:
        print(f"VIRHE: FMI-keruu keskeytyi ({type(exc).__name__})",file=sys.stderr); return 1

if __name__=="__main__": sys.exit(main())
