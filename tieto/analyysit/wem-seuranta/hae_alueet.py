"""Hakee alueiden kulutuksen (SE2–SE4, FI), Suomen tuulivoiman ja kuuden pisteen lämpötilan peräkkäin.

Yksi pyyntö kerrallaan, tauko pyyntöjen välissä. Ei ajeta kuun ensimmäisenä UTC-vuorokautena (sääntö S-04).
ENTSO-E enintään 15 vrk kerrallaan, lämpötila yksi vuosi kerrallaan. Ajat UTC.
Käyttö: python3 -I hae_alueet.py ulos.csv.gz loki.json
"""
import csv, gzip, io, json, sys, time, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone

ENTSOE = "https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev"
NVE = "https://aci-nve-proxy.ruotsalainen-marko.workers.dev"
SARJAT = [("se2_mw", "/load", "SE2"), ("se3_mw", "/load", "SE3"), ("se4_mw", "/load", "SE4"), ("fi_mw", "/load", "FI"),
          ("fi_tuuli_mw", "/wind-generation", "FI")]
PISTEET = {"lulea": (65.58, 22.15), "kiruna": (67.86, 20.23), "helsinki": (60.17, 24.94), "tampere": (61.5, 23.76),
           "oulu": (65.01, 25.47), "kuopio": (62.89, 27.68)}
TUNTIA = {"PT15M": .25, "PT30M": .5, "PT60M": 1, "PT1H": 1}
Z = "%Y-%m-%dT%H:%M:%SZ"
VUODET = (2025, 2026)
nyt = lambda: datetime.now(timezone.utc).strftime(Z)


def hae(url, virheet):
    for i in range(5):
        try:
            r = urllib.request.Request(url, headers={"User-Agent": "aci-geno-tutkimus/1"})
            d = json.loads(urllib.request.urlopen(r, timeout=110).read())
            if not isinstance(d, dict) or d.get("error"):
                raise ValueError(f"rungon virhe: {str(d)[:200]}")
            time.sleep(1)
            return d
        except Exception as e:
            virheet.append({"aika_utc": nyt(), "http": getattr(e, "code", None), "virhe": str(e)[:200]})
            time.sleep(6 * (i + 1))
    raise RuntimeError(f"{url}: {virheet[-1]}")


def main(ulos, lokiin):
    if datetime.now(timezone.utc).day == 1:
        sys.exit("Kuun 1. UTC-vuorokausi: raskaita hakuja ei tehdä (S-04).")
    data, loki = {}, []
    for nimi, reitti, alue in SARJAT:
        alku, virheet, n, w, pyyntoja = nyt(), [], {}, {}, 0
        a, loppu = datetime(VUODET[0], 1, 1), datetime(VUODET[-1] + 1, 1, 1)
        while a < loppu:
            b = min(a + timedelta(days=15), loppu)
            d = hae(f"{ENTSOE}{reitti}?bzn={alue}&periodStart={a.strftime(Z)}&periodEnd={b.strftime(Z)}", virheet)
            pyyntoja += 1
            osa = {}
            for s in d.get("series", []):
                merkki = -1 if s.get("direction") not in (None, "generation") else 1
                for p in s["points"]:
                    if p["quantity"] is None or not a.strftime(Z)[:19] <= p["timestamp"][:19] < b.strftime(Z)[:19]:
                        continue
                    o = osa.setdefault(p["timestamp"], [0, TUNTIA[p["resolution"]]])
                    o[0] += merkki * p["quantity"]
            for t, (v, h) in osa.items():
                n[t[:13]] = n.get(t[:13], 0) + v * h
                w[t[:13]] = w.get(t[:13], 0) + h
            a = b
        data[nimi] = {t: n[t] / w[t] for t in n}
        loki.append({"sarja": nimi, "reitti": reitti, "bzn": alue, "alku_utc": alku, "loppu_utc": nyt(), "pyyntoja": pyyntoja,
                     "tunteja": len(n), "virheet": virheet})
        print(loki[-1], file=sys.stderr, flush=True)
    for nimi, (lat, lng) in PISTEET.items():
        s = data.setdefault(f"t_{nimi}_c", {})
        for v in VUODET:
            alku, virheet = nyt(), []
            d = hae(f"{NVE}/era5/hourly?lat={lat}&lng={lng}&start={v}-01-01&end={v}-12-31", virheet)
            arvot = {t[:13]: x for t, x in zip(d["time"], d["temperature_2m"]) if x is not None}
            s.update(arvot)
            loki.append({"sarja": f"t_{nimi}_c", "reitti": "/era5/hourly", "lat": lat, "lng": lng, "start": f"{v}-01-01", "end": f"{v}-12-31",
                         "alku_utc": alku, "loppu_utc": nyt(), "pyyntoja": 1, "tunteja": len(arvot), "viimeinen": max(arvot), "virheet": virheet})
            print(loki[-1], file=sys.stderr, flush=True)
    s = io.StringIO()
    k = csv.writer(s, lineterminator="\n")
    k.writerow(["tunti_utc", *data])
    for t in sorted(set().union(*data.values())):
        k.writerow([t, *("" if t not in v else round(v[t], 1) for v in data.values())])
    with open(ulos, "wb") as f, gzip.GzipFile(fileobj=f, mode="wb", mtime=0, filename="") as g:
        g.write(s.getvalue().encode())
    json.dump(loki, open(lokiin, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(*sys.argv[1:3])
