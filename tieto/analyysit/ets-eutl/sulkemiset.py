"""Päästökaupan laitokset, joiden toiminta on loppunut: sellu ja paperi sekä yli 20 MW polttolaitokset.

Syöte: EUTL-paketin FI-poiminta (fi-installations.csv, fi-compliance.csv; poimi.py).
Loppuminen = lupa peruttu TAI viimeinen vuosi, jolla todennettu päästö > 0, on ennen viimeistä raportoitua vuotta.
Huippupäästö kertoo laitoksen mittakaavan (t CO2, fossiilinen; biopolttoaine ei näy).
Käyttö: python3 -I sulkemiset.py <hakemisto> > sulkemiset-fi.json
"""
import csv, json, sys
from collections import defaultdict

h = sys.argv[1]
inst = {r["id"]: r for r in csv.DictReader(open(f"{h}/fi-installations.csv", encoding="utf-8"))}
ver = defaultdict(dict)
for r in csv.DictReader(open(f"{h}/fi-compliance.csv", encoding="utf-8")):
    try:
        ver[r["installation_id"]][int(r["year"])] = float(r["verified"]) if r["verified"] else None
    except ValueError:
        pass
VIIMEINEN = max(y for v in ver.values() for y, x in v.items() if x is not None)

def luokka(a):
    a = a.lower()
    if "pulp" in a or "paper" in a: return "sellu ja paperi"
    if "combustion" in a: return "poltto"
    return None

out = []
for i, r in inst.items():
    lk = luokka(r["activity_name"])
    if not lk: continue
    v = ver.get(i, {})
    pos = [y for y, x in v.items() if x and x > 0]
    viim = max(pos) if pos else None
    loppui = bool(r["permit_revocation_date"]) or (viim is not None and viim < VIIMEINEN)
    if not loppui: continue
    out.append({"id": i, "nimi": r["name"], "paikkakunta": r["city"], "luokka": lk,
                "viimeinen_paastovuosi": viim, "lupa_peruttu": r["permit_revocation_date"][:10] or None,
                "huippupaasto_t": max((x for x in v.values() if x), default=None)})
out.sort(key=lambda x: (x["viimeinen_paastovuosi"] or 0, x["nimi"]))
json.dump({"lahde": f"{h}/fi-installations.csv, fi-compliance.csv", "viimeinen_raportoitu_vuosi": VIIMEINEN,
           "n": len(out), "laitokset": out}, sys.stdout, ensure_ascii=False, indent=1)
