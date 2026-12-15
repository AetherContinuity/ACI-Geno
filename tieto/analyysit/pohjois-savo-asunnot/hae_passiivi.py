"""Täydennys StatFinin passiivitietokannasta (Markon pyyntö 15.12.2026) + luokitusavaimen tarkistus.
Taulut: asas 115a (1990–2024), 116a (1985–2024), 116f (2024), 006 (2017); tarkistusta varten vaerak 11ra (väkiluku 2024–2025,
kaikki kunnat ja maakunnat). Raakavastaukset (json-stat2, sisältää alaviitteet `note`/`extension`) ja metatiedot sellaisenaan.
Ei laskentaa eikä tulkintaa. Vain vakiokirjasto."""
import json, sys, time, hashlib, urllib.request, urllib.parse, datetime as dt, csv, os

P = "https://aci-pxweb-proxy.ruotsalainen-marko.workers.dev/"
UA = {"User-Agent": "aci-geno-tutkimus/1", "Content-Type": "application/json"}
D = os.path.dirname(os.path.abspath(__file__))
loki = []

def pyynto(polku, runko=None):
    url = P + "?" + urllib.parse.urlencode({"up": "statfin", "p": polku})
    for i in range(3):
        t0 = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        try:
            req = urllib.request.Request(url, data=json.dumps(runko).encode() if runko else None, headers=UA,
                                         method="POST" if runko else "GET")
            with urllib.request.urlopen(req, timeout=120) as r:
                b, st = r.read(), r.status
        except Exception as e:
            b, st = str(e).encode(), getattr(e, "code", None)
        ok = st == 200 and b[:1] == b"{"
        loki.append({"url": url, "menetelma": "POST" if runko else "GET", "runko": runko, "alku_utc": t0, "http": st, "ok": ok})
        time.sleep(2.5)
        if ok:
            return json.loads(b)
        time.sleep(8 * (i + 1))
    raise SystemExit("epäonnistui: " + url + " " + b[:200].decode(errors="replace"))

def q(**valinnat):
    return {"query": [{"code": k, "selection": {"filter": "all" if v == "*" else "item", "values": ["*"] if v == "*" else v}}
                      for k, v in valinnat.items()], "response": {"format": "json-stat2"}}

avain = list(csv.DictReader(open(os.path.join(D, "luokitusavain-kunta-maakunta-2026.csv")), delimiter=";"))
PS = ["KU" + r["kunta"] for r in avain if r["maakunta"] == "11"]
A = "StatFin_Passiivi/asas/"
TAULUT = {
    A + "statfinpas_asas_pxt_115a_2024.px": {"Vuosi": "*", "Alue": ["SSS", "MK11"] + PS, "Tiedot": "*"},
    A + "statfinpas_asas_pxt_116a_2024.px": {"Vuosi": "*", "Talotyyppi": "*", "Alue": ["SSS"] + PS, "Asuntokunnan koko": "*", "Tiedot": "*"},
    A + "statfinpas_asas_pxt_116f_2024.px": {"Alue": "*", "Talotyyppi": "*", "Rakennusvuosi": ["SSS"], "Asunnon käytössäolo": "*",
                                             "Vuosi": "*", "Tiedot": "*"},
    A + "statfinpas_asas_pxt_006_201700.px": {"Alue": "*", "Asunnon kaytössäolo": "*", "Talotyyppi": "*", "Rakennusvuosi": ["S"], "Tiedot": "*"},
    "StatFin/vaerak/11ra.px": {"alue_23_20260101": "*", "contentscode": ["vaerak-vaesto"], "timeperiod_y": ["2024", "2025"]},
}

if __name__ == "__main__":
    out = {}
    for t, val in TAULUT.items():
        out[t] = {"metatiedot": pyynto(t), "kysely": val}
        out[t]["data"] = pyynto(t, q(**val))
        print(t.split("/")[-1], out[t]["data"].get("size"), "huom:", bool(out[t]["data"].get("note")), flush=True)
    raw = json.dumps(out, ensure_ascii=False, sort_keys=True)
    json.dump({"lahde": "Tilastokeskus StatFin ja StatFin_Passiivi (CC BY 4.0) aci-pxweb-proxyn kautta",
               "haettu_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
               "sha256": hashlib.sha256(raw.encode()).hexdigest(), "taulut": out},
              open(sys.argv[1], "w"), ensure_ascii=False)
    json.dump(loki, open(sys.argv[2], "w"), ensure_ascii=False, indent=0)
    print(sum(1 for x in loki if not x["ok"]), "epäonnistunutta /", len(loki))
