"""Talven kulutushuippu ja SE1-siirto samalla vartilla WEM-välimuistin kuukausisarjoista.

Talvi = loka–maaliskuu. Huippu = suurin DS 124 -varttiarvo; siirto = DS 60 samalla vartilla
(Fingridin etumerkki: negatiivinen = tuonti Suomeen; WEM § 12). Aurora Line -kapasiteetti 1 900 MW (WEM § 12).
Käyttö: python3 -I huipputunti.py <talvi esim. 2026-2027> > huipputunti-talvi-<talvi>.json
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kokoa import sarja

talvi = sys.argv[1]
a, b = (int(x) for x in talvi.split("-"))
kk = [f"{a}-{m:02d}" for m in (10, 11, 12)] + [f"{b}-{m:02d}" for m in (1, 2, 3)]
kul, se1, mukana = {}, {}, []
for k in kk:
    c = sarja(124, k)
    if c: mukana.append(k)
    kul.update(c); se1.update(sarja(60, k))
if not kul:
    sys.exit("ei kulutusdataa")
t = max(kul, key=kul.get)
from datetime import datetime, timezone
json.dump({"_schema": "aci/wem-huipputunti/v1", "talvi": talvi, "kuukaudet_datassa": mukana,
           "huippu_utc": datetime.fromtimestamp(t, timezone.utc).isoformat(), "kulutus_mw": kul[t],
           "se1_siirto_mw": se1.get(t), "se1_tuonti_mw": -se1[t] if se1.get(t) is not None else None,
           "aurora_kapasiteetti_mw": 1900, "lahde": "aci-wem-cache /wem/sarja (DS 124, DS 60; 15 min keskiarvot)"},
          sys.stdout, ensure_ascii=False, indent=1)
