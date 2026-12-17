"""Kokoaa WEM-välimuistin kuukausisarjoista RP_margin-sarjan lukitun kuvaa.py:n syötemuotoon.

RP_margin = (tarjottu ylös − max(0, aktivoitu)) / tarjottu ylös  (DS 373, DS 342; 15 min), sama kuin WEM § 14.
Käyttö: python3 -I kokoa.py <kk1> [<kk2> ...] > syote.json   (kk = vvvv-kk)
Lukee https://aci-wem-cache.../wem/sarja/<ds>/<kk>.json. Vain vakiokirjasto.
"""
import json, sys, urllib.request
from datetime import datetime, timezone

BASE = "https://aci-wem-cache.ruotsalainen-marko.workers.dev/wem/sarja"
UA = {"User-Agent": "ACI-Geno/1.0 (aethercontinuity.org) wem-seuranta"}

def sarja(ds, kk):
    try:
        with urllib.request.urlopen(urllib.request.Request(f"{BASE}/{ds}/{kk}.json", headers=UA), timeout=60) as r:
            j = json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404: return {}
        raise
    return dict(zip(j["t"], j["v"]))

if __name__ == "__main__":
    kuukaudet = sys.argv[1:]
    data, n_puuttuu = {}, 0
    for kk in kuukaudet:
        up, act = sarja(373, kk), sarja(342, kk)
        for t, u in up.items():
            if t not in act or not u or u <= 0:
                n_puuttuu += 1; continue
            iso = datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            data[iso] = {"margin": round((u - max(0.0, act[t])) / u, 4)}
    json.dump({"_schema": "aci/wem-seuranta-syote/v1", "_content_hash": None,
               "period": f"{kuukaudet[0]}..{kuukaudet[-1]}" if kuukaudet else None,
               "_lahde": f"{BASE}/{{373,342}}/<kk>.json", "_puuttuvat_vartit": n_puuttuu,
               "data": data}, sys.stdout)
