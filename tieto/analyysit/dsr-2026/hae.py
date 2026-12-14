"""Hakee DSR-testin syötteet: Fingrid DS 124 (kulutus, 15 min) ja ENTSO-E day-ahead FI.
Jakso 2025-12-01..2026-03-01 UTC. Vain vakiokirjasto. PROXYOPAS: size<=380, 1,8 s väli, backoff 6–8 s, 3 yritystä,
429 tulee HTTP 200 -rungossa.
HUOM: proxy hylkää urllibin oletus-User-Agentin (403), joten oma User-Agent asetetaan."""
import json, sys, time, urllib.request, urllib.parse, datetime as dt, hashlib

FG = "https://aci-fingrid-proxy.ruotsalainen-marko.workers.dev/api"
EP = "https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev"
ALKU = dt.datetime(2025, 12, 1, tzinfo=dt.timezone.utc)
LOPPU = dt.datetime(2026, 3, 1, tzinfo=dt.timezone.utc)
loki = []

def get(url):
    for yritys in range(3):
        t0 = dt.datetime.now(dt.timezone.utc)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "aci-geno-tutkimus/1"}), timeout=60) as r:
                b = r.read(); st = r.status
        except Exception as e:
            b, st = str(e).encode(), getattr(e, "code", None)
        ok = st == 200 and b"returned 429" not in b and b[:1] in (b"{", b"[")
        loki.append({"url": url, "alku_utc": t0.isoformat(timespec="seconds"), "http": st, "ok": ok, "tavua": len(b)})
        if ok:
            time.sleep(1.9); return json.loads(b)
        time.sleep(7)
    raise RuntimeError("haku epäonnistui: " + url)

def fingrid(ds):
    out = {}
    t = ALKU
    while t < LOPPU:
        t2 = min(t + dt.timedelta(minutes=15 * 380), LOPPU)
        q = urllib.parse.urlencode({"ds": ds, "start": t.strftime("%Y-%m-%dT%H:%M:%SZ"),
                                    "end": t2.strftime("%Y-%m-%dT%H:%M:%SZ"), "size": 380})
        d = get(FG + "?" + q)
        rows = d.get("data", d) if isinstance(d, dict) else d
        for r in rows:
            out[r["startTime"]] = r["value"]
        t = t2
    return out

def hinta():
    out = {}
    t = ALKU
    while t < LOPPU:
        t2 = min(t + dt.timedelta(days=31), LOPPU)
        q = urllib.parse.urlencode({"bzn": "FI", "periodStart": t.strftime("%Y-%m-%dT%H:%MZ"),
                                    "periodEnd": t2.strftime("%Y-%m-%dT%H:%MZ")})
        d = get(EP + "/day-ahead-price?" + q)
        for s in d.get("series", []):
            for p in s.get("points", []):
                out[p["timestamp"].replace(".000Z", "Z")] = p.get("quantity")
        t = t2
    return out

if __name__ == "__main__":
    tulos = {"lahde": "Fingrid Open Data DS 124 (CC BY 4.0) aci-fingrid-proxyn kautta; ENTSO-E A44 FI aci-entsoe-proxyn kautta",
             "jakso_utc": [ALKU.isoformat(), LOPPU.isoformat()],
             "kulutus_mw_15min": fingrid(124), "hinta_eur_mwh": hinta()}
    tulos["haettu_utc"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    raw = json.dumps(tulos, ensure_ascii=False, sort_keys=True).encode()
    tulos["sha256"] = hashlib.sha256(raw).hexdigest()
    json.dump(tulos, open(sys.argv[1], "w"), ensure_ascii=False)
    json.dump(loki, open(sys.argv[2], "w"), ensure_ascii=False, indent=0)
    print(len(tulos["kulutus_mw_15min"]), len(tulos["hinta_eur_mwh"]), sum(1 for x in loki if not x["ok"]), "virhettä")
