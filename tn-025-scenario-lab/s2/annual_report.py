"""Annual summary from verified K00 rows; no invented hourly series."""
import argparse, json, html
from pathlib import Path

def build(source, output):
    doc=json.loads(source.read_text())
    rows=doc["rows"]
    keys={(r["mode"],r["capacity_mwh"]):r for r in rows}
    assert len(keys)==len(rows)
    def esc(x): return html.escape(str(x))
    metrics=[("import_mwh","Sähkön tuonti (MWh)"),("peak_import_mw","Tuontihuippu (MW)"),("import_cost_eur","Sähkön hankinta (EUR)"),("closing_ch4","Metaanivarasto (MWh LHV)"),("unmet_electric","Sähkövaje (MWh)"),("unmet_heat","Lämpövaje (MWh)")]
    def fmt(x): return "—" if x is None else f"{x:,.3f}"
    sections=[]
    for cap in sorted({r["capacity_mwh"] for r in rows}):
        a,b=keys["legacy",cap],keys["market",cap]
        assert a["hours"]==b["hours"]==8784
        sections.append(f"<h2>Metaanivarasto {cap/1000:g} GWh</h2><table><tr><th>Mittari</th><th>150 MW</th><th>Ei sitovaa kattoa</th><th>Muutos</th></tr>"+''.join("<tr><td>"+esc(label)+"</td><td>"+fmt(a.get(k))+"</td><td>"+fmt(b.get(k))+"</td><td>"+fmt(None if a.get(k) is None or b.get(k) is None else b[k]-a[k])+"</td></tr>" for k,label in metrics)+"</table>")
    a,b=keys["market",0],keys["market",15000]
    sections.append("<h2>Sataman vaikutus ilman sitovaa kattoa</h2><table><tr><th>Mittari</th><th>Ilman Satamaa</th><th>Satama</th><th>Muutos</th></tr>"+''.join("<tr><td>"+esc(label)+"</td><td>"+fmt(a.get(k))+"</td><td>"+fmt(b.get(k))+"</td><td>"+fmt(None if a.get(k) is None or b.get(k) is None else b[k]-a[k])+"</td></tr>" for k,label in metrics)+"</table>")
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text('<!doctype html><html lang="fi"><meta charset="utf-8"><title>Satama 2024</title><style>body{font:16px system-ui;max-width:950px;margin:40px auto;padding:20px}table{border-collapse:collapse;width:100%}td,th{padding:9px;border-bottom:1px solid #ccc;text-align:right}td:first-child,th:first-child{text-align:left}h2{margin-top:32px}</style><h1>ACI TN-025 Satama – vuosiraportti 2024</h1><p>Kuopio · Mustakorpi 50 MWth · VolagHy 10 MWth · K00.1</p><p>GitHub Actions: '+esc(doc["run_id"])+' · Commit: '+esc(doc["commit"])+'</p>'+''.join(sections)+'<h2>Rajaukset</h2><ul>'+''.join('<li>'+esc(v)+'</li>' for v in doc["limitations"])+'</ul><p>Ei kokonaiskannattavuuslaskelma. Tuntisarjoja ei rekonstruoida vuosiyhteenvedoista.</p></html>',encoding="utf-8")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    build(a.source,a.output)
