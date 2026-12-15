"""ENTSO-E A71 (asennettu kapasiteetti yksiköittäin, >= 100 MW) Suomelle aci-entsoe-proxyn kautta.

Käyttö: python3 hae.py VUOSI [VUOSI ...] > tilannekuva.json
Vain vakiokirjasto, oma User-Agent, 3 s väli. Neljännesvuosittainen tilannekuva; vertailu: vertaa.py.
"""
import json, sys, time, urllib.request, datetime

EP = "https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev/installed-capacity-per-unit"
UA = "ACI-Geno/1.0 (aethercontinuity.org)"

def hae(vuosi):
    url = f"{EP}?bzn=FI&year={vuosi}"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

if __name__ == "__main__":
    out = {"lahde": "ENTSO-E Transparency Platform A71 (14.1.B) aci-entsoe-proxyn kautta",
           "haettu_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "huom": "Vain >= 100 MW yksiköt. Puuttuminen ei tarkoita nollaa.", "vuodet": {}}
    for i, v in enumerate(sys.argv[1:]):
        if i: time.sleep(3)
        out["vuodet"][v] = hae(v)
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
