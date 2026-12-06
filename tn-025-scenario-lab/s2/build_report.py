"""Generate a local, dependency-free research report; never infer missing metrics."""
import argparse
import csv
import hashlib
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = ("hours","technology","engine_policy","engine_units","retain_hp2","capacity_mwh","electric_growth","stress_hours","opening_ch4","stress_opening_ch4","stress_min_ch4","closing_ch4","engine_mwh","ptx","import_mwh","unmet_heat","unmet_electric","stress_unmet_mwh")
def esc(v):
    return html.escape(str(v), quote=True)
def fmt(v):
    if v is None: return "—"
    if isinstance(v,float): return f"{v:,.2f}"
    return str(v)
def build(out):
    out.mkdir(parents=True,exist_ok=True)
    sections=[]
    index=[]
    for p in sorted(ROOT.glob("verified-*.json")):
        raw=p.read_bytes()
        doc=json.loads(raw)
        groups=doc.get("records") or [doc]
        for group in groups:
            rows=group.get("rows") or group.get("results") or group.get("cases") or [r for log in group.get("logs",[]) for r in log.get("rows",[])]
            if not rows: continue
            run=group.get("run_id",group.get("run"))
            sha=group.get("head_sha",group.get("commit"))
            fields=[k for k in FIELDS if any(k in r for r in rows)]
            fields+=sorted(set().union(*(r.keys() for r in rows))-set(fields))
            name=f"{p.stem}-{run}"
            with (out/(name+".csv")).open("w",encoding="utf-8",newline="") as f:
                w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
            index.append(dict(source=p.name,sha256=hashlib.sha256(raw).hexdigest(),run=run,commit=sha,rows=len(rows),csv=name+".csv"))
            caveats=group.get("limitations",doc.get("limitations",[]))
            if doc.get("scope"): caveats=[doc["scope"],*caveats]
            sections.append(f'<section><h2>{esc(p.stem)} · {esc(run)}</h2><p>Commit: {esc(sha)} · {len(rows)} cases · <a href="{esc(name)}.csv">CSV</a></p><ul>'+''.join(f'<li>{esc(c)}</li>' for c in caveats)+'</ul><div class="scroll"><table><thead><tr>'+''.join(f'<th>{esc(k)}</th>' for k in fields)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{esc(fmt(r.get(k)))}</td>' for k in fields)+'</tr>' for r in rows)+'</tbody></table></div></section>')
    assert index,"No archived results"
    (out/"manifest.json").write_text(json.dumps(index,indent=2),encoding="utf-8")
    (out/"index.html").write_text('<!doctype html><html lang="fi"><meta charset="utf-8"><title>ACI TN-025 Satama – tulosarkisto</title><style>body{font:15px system-ui;max-width:1200px;margin:40px auto;padding:0 20px;color:#172c3a}section{margin:32px 0}.scroll{overflow:auto;max-height:520px}table{border-collapse:collapse;white-space:nowrap}td,th{padding:7px 10px;border-bottom:1px solid #ddd;text-align:right}th{position:sticky;top:0;background:#e8eef2}a{color:#175b85}@media print{.scroll{max-height:none;overflow:visible}table{font-size:7px}}</style><h1>ACI TN-025 Satama – tulosarkisto</h1><p>Tutkimusluonnos. Eri kokeet eivät ole automaattisesti vertailukelpoisia. Puuttuva arvo ei tarkoita nollaa. Energia MWh, ellei kenttä ilmoita muuta. <a href="manifest.json">Provenienssi</a></p><input id="q" placeholder="Suodata taulukoiden rivejä" aria-label="Suodata"><script>document.getElementById("q").oninput=function(){let q=this.value.toLowerCase();document.querySelectorAll("tbody tr").forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(q))}</script>'+''.join(sections)+'</html>',encoding="utf-8")
    print("Archived groups:",len(index),"rows:",sum(x["rows"] for x in index))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);build(p.parse_args().out)
