"""Offline hourly report from actual ledger; gaps are not interpolated."""
import argparse, json, html
from pathlib import Path
from math import isfinite

def chart(rows, key, title, unit):
    values=[r.get(key) for r in rows]
    valid=[v for v in values if isinstance(v,(int,float)) and isfinite(v)]
    if not valid: return '<p>'+html.escape(title)+': ei aineistoa</p>'
    lo=min(0,min(valid)); hi=max(0,max(valid))
    if hi==lo: hi=lo+1
    paths=[]; segment=[]
    for i,v in enumerate(values):
        if not isinstance(v,(int,float)) or not isfinite(v):
            if segment: paths.append(segment); segment=[]
            continue
        segment.append(f'{60+900*i/max(1,len(rows)-1):.2f},{20+180*(hi-v)/(hi-lo):.2f}')
    if segment: paths.append(segment)
    lines=''.join('<polyline fill="none" stroke="#237b91" stroke-width="1" points="'+' '.join(p)+'"/>' for p in paths)
    return f'<h3>{html.escape(title)} ({unit})</h3><svg viewBox="0 0 980 240" role="img"><path d="M60 20V200H960" fill="none" stroke="#888"/><text x="2" y="25">{hi:.1f}</text><text x="2" y="200">{lo:.1f}</text>{lines}<text x="60" y="225">{html.escape(rows[0]["timestamp"])}</text><text x="960" y="225" text-anchor="end">{html.escape(rows[-1]["timestamp"])}</text></svg>'

def build(source,output):
    cases=json.loads(source.read_text())
    sections=[]
    for c in cases:
        rows=c["ledger"]; s=c["summary"]
        assert rows and len(rows)==s["hours"]
        fields=[("spot","Sähkön hinta","EUR/MWh"),("import_mwh","Sähkön tuonti","MWh/h"),("ch4","Metaanivarasto","MWh LHV"),("engine_mwh","Moottorivoimala","MWh/h"),("ptx","PtX sähkönkäyttö","MWh/h"),("heat_demand","Lämmöntarve","MWth"),("recovered_heat","Talteen otettavaksi tarjottu lämpö","MWh/h"),("direct_preheat","Suora esilämmitys","MWh/h"),("network_stock_mwh","Verkon lämpöpuskuri","MWh")]
        names=sorted({k for r in rows for k in r.get("heat_by_source",{})})
        rows=[dict(r,**{"source:"+k:r.get("heat_by_source",{}).get(k) for k in names}) for r in rows]
        fields += [("source:"+k,k+" toimitettu lämpö","MWth") for k in names]
        sections.append(f'<section><h2>Varasto {s["capacity_mwh"]/1000:g} GWh</h2>'+''.join(chart(rows,*f) for f in fields)+'</section>')
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text('<!doctype html><html lang="fi"><meta charset="utf-8"><title>Satama tuntiraportti</title><style>body{font:15px system-ui;max-width:1100px;margin:auto;padding:20px}svg{width:100%;height:auto}section{border-top:1px solid #aaa}</style><h1>Satama – tuntiraportti</h1><p>Lähde: '+html.escape(source.name)+' · Mallinnettu toiminta, ei mitattu tuotanto. Puuttuvat pisteet jätetään aukoiksi. Lähdekohtainen lämpö ei sisällä varastoon latausta.</p>'+''.join(sections)+'</html>',encoding="utf-8")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("source",type=Path);p.add_argument("output",type=Path);a=p.parse_args();build(a.source,a.output)
