"""Pohjois-Savon asunto- ja väestöaineisto StatFinistä (jatko 15:n pyyntö, Marko + ChatGPT 15.12.2026).
Vain aineiston nouto; ei laskentaa eikä tulkintaa. aci-pxweb-proxy, GET metatiedot ensin, sitten rajattu POST.
Aluejako: taulukoiden oma (alue_23_20260101 = vuoden 2026 aluejako, kiinteä koko sarjalle). Vain vakiokirjasto."""
import json, sys, time, hashlib, urllib.request, urllib.parse, datetime as dt

P = "https://aci-pxweb-proxy.ruotsalainen-marko.workers.dev/"
UA = {"User-Agent": "aci-geno-tutkimus/1", "Content-Type": "application/json"}
loki = []

def pyynto(polku, runko=None):
    url = P + "?" + urllib.parse.urlencode({"up": "statfin", "p": "StatFin/" + polku})
    for i in range(3):
        t0 = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        try:
            req = urllib.request.Request(url, data=json.dumps(runko).encode() if runko else None, headers=UA,
                                         method="POST" if runko else "GET")
            with urllib.request.urlopen(req, timeout=90) as r:
                b, st = r.read(), r.status
        except Exception as e:
            b, st = str(e).encode(), getattr(e, "code", None)
        ok = st == 200 and b[:1] == b"{"
        loki.append({"url": url, "menetelma": "POST" if runko else "GET", "runko": runko, "alku_utc": t0, "http": st, "ok": ok})
        time.sleep(2.5)
        if ok:
            return json.loads(b)
        time.sleep(8 * (i + 1))
    raise SystemExit("epäonnistui: " + url)

def q(**valinnat):
    return {"query": [{"code": k, "selection": {"filter": "item" if v != "*" else "all", "values": v if v != "*" else ["*"]}}
                      for k, v in valinnat.items()], "response": {"format": "json-stat2"}}

ALUE = ["SSS", "MK11", "KU297"]
TAULUT = {
    "vaerak/11ra": dict(alue_23_20260101=ALUE, contentscode=["vaerak-vaesto"], timeperiod_y="*"),
    "asku/15gq": dict(alue_23_20260101=["SSS", "MK11"], hallintaperuste_14_20120101=["SSS"],
                      contentscode=["asku-Lkm", "asku-asuntovaestoa"], timeperiod_y="*"),
    "raku/156f": dict(rakennusvaihe_1_20250101="*", alue_23_20260101=["SSS", "MK11"], timeperiod_m="*",
                      rakennus_6_20180101=["SSS"], contentscode=["raku-uusiAsuntoLkm"]),
    "raku/15f6": dict(alue_23_20260101="*", talotyyppi_4_20210101=["SSS"], rak_valm_v_10_20210101=["SSS"],
                      asunnon_kaytolo_3_20190101="*", timeperiod_y="*", contentscode=["asunto_lkm"]),
    "asku/15fh": dict(alue_23_20260101=["SSS", "KU297"], talotyyppi_4_20210101=["SSS"], timeperiod_y="*",
                      asuntokuntakoko_3_20190101="*", huoneluku_2_20190101=["SSS"], contentscode=["asku-Lkm"]),
    "ashi/13mx": dict(timeperiod_y="*", kunta_1_20150101=["297"], talotyyppi_5_20111209="*", contentscode="*"),
}

if __name__ == "__main__":
    out = {}
    for t, val in TAULUT.items():
        meta = pyynto(t + ".px")
        data = pyynto(t + ".px", q(**val))
        out[t] = {"metatiedot": meta, "kysely": val, "data": data}
    raw = json.dumps(out, ensure_ascii=False, sort_keys=True)
    json.dump({"lahde": "Tilastokeskus StatFin (CC BY 4.0) aci-pxweb-proxyn kautta", "haettu_utc":
               dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "sha256": hashlib.sha256(raw.encode()).hexdigest(),
               "taulut": out}, open(sys.argv[1], "w"), ensure_ascii=False)
    json.dump(loki, open(sys.argv[2], "w"), ensure_ascii=False, indent=0)
    for t, v in out.items():
        print(t, v["data"].get("size"), "epäonn." if not v["data"].get("value") else "")
    print(sum(1 for x in loki if not x["ok"]), "epäonnistunutta /", len(loki))
