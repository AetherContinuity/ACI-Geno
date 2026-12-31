"""SE1:n kuukausitase (kulutus, tuotanto, siirto Suomeen) ENTSO-E:stä aci-entsoe-proxyn kautta.

Sarjat: A65 toteutunut kulutus, A75 toteutunut tuotanto (kaikki lajit, kulutussuunta vähennetään),
A11 fyysinen virta SE1->FI ja FI->SE1. Varttiarvot -> tuntikeskiarvot -> kuukausikeskiteho.
Ylijäämä = tuotanto - kulutus. Ajat UTC. Kuukaudet 2025-01 alkaen; kuluva kuukausi merkitään kesken.
Valmiita kuukausia ei haeta uudelleen, jos vanha tulos annetaan. Puuttuvat tunnit näkyvät kentässä n.
Käyttö: python3 -I se1_tase.py [vanha.json] [--tunnit tunnit.csv.gz] > se1-tase.json
"""
import calendar, csv, gzip, io, json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

PROXY = "https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev"
SARJAT = {"kulutus": ("/load?bzn=SE1", None),
          "tuotanto": ("/generation-by-type?bzn=SE1", None),
          "fi_vienti": ("/cross-border-flow?from=SE1&to=FI", "SE1_to_FI"),
          "fi_tuonti": ("/cross-border-flow?from=FI&to=SE1", "FI_to_SE1")}
TUNTIA = {"PT15M": .25, "PT30M": .5, "PT60M": 1, "PT1H": 1}
Z = "%Y-%m-%dT%H:%M:%SZ"


def hae(polku):
    for i in range(5):
        try:
            r = urllib.request.Request(PROXY + polku, headers={"User-Agent": "curl/8"})
            return json.loads(urllib.request.urlopen(r, timeout=110).read())
        except Exception as e:
            virhe = e
            time.sleep(5 * (i + 1))
    raise RuntimeError(f"{polku}: {virhe}")


def tunnit(nimi, alku, loppu):
    """Tuntikeskiarvot {'YYYY-MM-DDTHH': MW}. Haku enintään 15 vrk kerrallaan."""
    polku, avain = SARJAT[nimi]
    pisteet = {}
    while alku < loppu:
        n = min(alku + timedelta(days=15), loppu)
        d = hae(f"{polku}&periodStart={alku.strftime(Z)}&periodEnd={n.strftime(Z)}")
        for s in (d.get(avain) or {} if avain else d).get("series", []):
            merkki = -1 if s.get("direction") not in (None, "generation") else 1
            for p in s["points"]:
                if p["quantity"] is None or not alku.strftime(Z)[:19] <= p["timestamp"][:19] < n.strftime(Z)[:19]:
                    continue
                a = pisteet.setdefault(p["timestamp"], [0, TUNTIA[p["resolution"]]])
                a[0] += merkki * p["quantity"]
        alku = n
    h = {}
    for t, (v, w) in pisteet.items():
        a = h.setdefault(t[:13], [0, 0])
        a[0] += v * w
        a[1] += w
    return {t: a[0] / a[1] for t, a in h.items()}


def rivi(kk, d, kesken):
    """Kuukausirivi tunneista, joilta kaikki neljä sarjaa on saatu."""
    t = sorted(set.intersection(*(set(d[k]) for k in SARJAT)))
    t = [x for x in t if x.startswith(kk)]
    if not t:
        return None
    ka = lambda f: round(sum(map(f, t)) / len(t), 1)
    netto = lambda x: d["fi_vienti"][x] - d["fi_tuonti"][x]
    y, m = map(int, kk.split("-"))
    return {"kk": kk, "n": len(t), "tunteja_kuukaudessa": calendar.monthrange(y, m)[1] * 24, "kesken": kesken,
            "kulutus_mw": ka(lambda x: d["kulutus"][x]), "tuotanto_mw": ka(lambda x: d["tuotanto"][x]),
            "ylijaama_mw": ka(lambda x: d["tuotanto"][x] - d["kulutus"][x]), "netto_fi_mw": ka(netto),
            "fi_tuontituntien_osuus": round(sum(netto(x) > 0 for x in t) / len(t), 4)}


def vuosi(rivit):
    """Vuosisummat vain, jos kaikki 12 kuukautta on mukana."""
    ulos = {}
    for v in sorted({r["kk"][:4] for r in rivit}):
        r = [x for x in rivit if x["kk"].startswith(v)]
        if len(r) < 12:
            continue
        n = sum(x["n"] for x in r)
        twh = lambda k: round(sum(x[k] * x["n"] for x in r) / 1e6, 2)
        ulos[v] = {"n": n, "kesken": any(x["kesken"] for x in r), "kulutus_twh": twh("kulutus_mw"), "tuotanto_twh": twh("tuotanto_mw"),
                   "ylijaama_twh": twh("ylijaama_mw"), "netto_fi_twh": twh("netto_fi_mw"),
                   "fi_tuontituntien_osuus": round(sum(x["fi_tuontituntien_osuus"] * x["n"] for x in r) / n, 4)}
    return ulos


def main(argv):
    tuntitiedosto = None
    if "--tunnit" in argv:
        i = argv.index("--tunnit")
        tuntitiedosto = argv[i + 1]
        del argv[i:i + 2]
    vanhat = {}
    if argv and os.path.exists(argv[0]):
        vanhat = {r["kk"]: r for r in json.load(open(argv[0], encoding="utf-8"))["kuukaudet"] if not r["kesken"]}
    nyt = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0) - timedelta(hours=3)
    rivit, kaikki = [], {k: {} for k in SARJAT}
    y, m = 2025, 1
    with ThreadPoolExecutor(4) as pool:
        while (alku := datetime(y, m, 1, tzinfo=timezone.utc)) < nyt:
            kk = f"{y}-{m:02d}"
            y, m = (y + 1, 1) if m == 12 else (y, m + 1)
            loppu = datetime(y, m, 1, tzinfo=timezone.utc)
            if kk in vanhat:
                rivit.append(vanhat[kk])
                continue
            tulos = list(pool.map(lambda k: tunnit(k, alku, min(loppu, nyt)), SARJAT))
            d = dict(zip(SARJAT, tulos))
            r = rivi(kk, d, loppu > nyt)
            if r:
                rivit.append(r)
            for k in SARJAT:
                kaikki[k].update(d[k])
            print(kk, r and r["n"], file=sys.stderr, flush=True)
    if tuntitiedosto:
        s = io.StringIO()
        w = csv.writer(s, lineterminator="\n")
        w.writerow(["tunti_utc", *(f"{k}_mw" for k in SARJAT)])
        for t in sorted(set().union(*kaikki.values())):
            w.writerow([t, *("" if t not in kaikki[k] else round(kaikki[k][t], 1) for k in SARJAT)])
        with open(tuntitiedosto, "wb") as f, gzip.GzipFile(fileobj=f, mode="wb", mtime=0, filename="") as g:
            g.write(s.getvalue().encode())
    json.dump({"_schema": "aci/wem-se1-tase/v1", "haettu_utc": datetime.now(timezone.utc).strftime(Z),
               "lahde": "ENTSO-E Transparency Platform (A65, A75, A11) / aci-entsoe-proxy",
               "huom": "Siirto on fyysinen virta; KMA 2025:n tuntiosuus on kauppavirta. Ylijäämä = tuotanto - kulutus.",
               "vuodet": vuosi(rivit), "kuukaudet": rivit}, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
