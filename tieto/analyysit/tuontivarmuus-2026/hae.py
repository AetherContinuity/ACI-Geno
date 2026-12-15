"""Tuontivarmuus, vaihe 1: hakee talven 2025-2026 rajavirrat, naapurien hinnat ja kulutuksen.
Jakso 2025-12-01..2026-03-01 UTC (sama kuin dsr-2026, jonka FI-kulutus ja -hinta käytetään sellaisenaan).
Vain aci-entsoe-proxy (ei Fingrid-avainta). Vain vakiokirjasto, oma User-Agent, 2 s väli, 3 yritystä."""
import json, sys, time, urllib.request, urllib.parse, datetime as dt, hashlib

EP = "https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev"
IKKUNAT = [("2025-12-01T00:00Z", "2026-01-01T00:00Z"), ("2026-01-01T00:00Z", "2026-02-01T00:00Z"),
           ("2026-02-01T00:00Z", "2026-03-01T00:00Z")]
RAJAT = ["SE1", "SE3", "EE", "NO4"]          # FI:n naapurit
HINNAT = ["SE1", "SE3", "SE4", "EE", "LT"]
KULUTUS = ["SE1", "SE3", "EE", "LV", "LT"]
loki = []

def get(polku, params):
    url = EP + polku + "?" + urllib.parse.urlencode(params)
    for _ in range(3):
        t0 = dt.datetime.now(dt.timezone.utc)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "aci-geno-tutkimus/1"}), timeout=90) as r:
                b, st = r.read(), r.status
        except Exception as e:
            b, st = str(e).encode(), getattr(e, "code", None)
        ok = st == 200 and b[:1] == b"{" and b'"error"' not in b[:200]
        loki.append({"url": url, "alku_utc": t0.isoformat(timespec="seconds"), "http": st, "ok": ok, "tavua": len(b)})
        if ok:
            time.sleep(2); return json.loads(b)
        time.sleep(8)
    raise RuntimeError("haku epäonnistui: " + url + " " + b[:300].decode(errors="replace"))

def pisteet(series, kentta="quantity"):
    out = {}
    for s in series or []:
        for p in s.get("points", []):
            out[p["timestamp"].replace(".000Z", "Z")] = p.get(kentta, p.get("quantity"))
    return out

def main():
    d = {"virrat_mw": {}, "hinta_eur_mwh": {}, "kulutus_mw": {}}
    for a, b in IKKUNAT:
        for n in RAJAT:
            r = get("/cross-border-flow", {"from": n, "to": "FI", "periodStart": a, "periodEnd": b})
            for suunta in (f"{n}_to_FI", f"FI_to_{n}"):
                d["virrat_mw"].setdefault(suunta, {}).update(pisteet(r.get(suunta, {}).get("series")))
        for z in HINNAT:
            r = get("/day-ahead-price", {"bzn": z, "periodStart": a, "periodEnd": b})
            d["hinta_eur_mwh"].setdefault(z, {}).update(pisteet(r.get("series")))
        for z in KULUTUS:
            r = get("/load", {"bzn": z, "periodStart": a, "periodEnd": b})
            d["kulutus_mw"].setdefault(z, {}).update(pisteet(r.get("series")))
    tulos = {"lahde": "ENTSO-E Transparency Platform (A11, A44, A65 A16) aci-entsoe-proxyn kautta",
             "jakso_utc": [IKKUNAT[0][0], IKKUNAT[-1][1]], **d,
             "haettu_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    tulos["sha256"] = hashlib.sha256(json.dumps(d, sort_keys=True).encode()).hexdigest()
    json.dump(tulos, open(sys.argv[1], "w"), ensure_ascii=False)
    json.dump(loki, open(sys.argv[2], "w"), ensure_ascii=False, indent=0)
    for k, v in d.items():
        print(k, {z: len(x) for z, x in v.items()})
    print(sum(1 for x in loki if not x["ok"]), "epäonnistunutta yritystä /", len(loki))

if __name__ == "__main__":
    main()
