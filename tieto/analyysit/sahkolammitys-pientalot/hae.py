#!/usr/bin/env python3
"""Hakee StatFin-taulut sähkölämmitteisten pientalojen laskentaan aci-pxweb-proxyn kautta. Vain standardikirjasto."""
import json, urllib.request, urllib.parse, datetime
B = "https://aci-pxweb-proxy.ruotsalainen-marko.workers.dev/"
def call(p, body=None):
    u = B + "?" + urllib.parse.urlencode(dict(up="statfin", p=p))
    r = urllib.request.Request(u, data=json.dumps(body).encode() if body else None,
                               headers={"Content-Type": "application/json", "User-Agent": "curl/8"})
    return json.load(urllib.request.urlopen(r, timeout=120))
def q(**k): return {"query": [{"code": a, "selection": {"filter": "item", "values": b}} for a, b in k.items()], "response": {"format": "json-stat2"}}
if __name__ == "__main__":
    import sys
    for p in ("raku/15er", "raku/15f6", "vaerak/11ra"):
        m = call(f"StatFin/{p}.px")
        print(p, m["title"][:160])
        for v in m["variables"]: print("  ", v["code"], len(v["values"]), list(zip(v["values"], v["valueTexts"]))[:22])
