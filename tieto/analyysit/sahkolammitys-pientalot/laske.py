#!/usr/bin/env python3
"""Sähkölämmitteiset asutut pientalot väkeä menettävissä kunnissa. Syöte: syote.json (hae: laske.py --hae)."""
import json, sys, datetime, hashlib
from hae import call, q
T = {
 "15er": ("StatFin/raku/15er.px", lambda k: q(alue_23_20260101=k, rakennus_6_20180101=["0110_0111"], timeperiod_y=["2025"], rak_valm_v_10_20210101=["SSS"], polttoaineet_12_20260101=["SSS", "01", "02_03_05", "04", "07_08", "09", "99"], contentscode=["rakennus_lkm"])),
 "15f6": ("StatFin/raku/15f6.px", lambda k: q(alue_23_20260101=k, talotyyppi_4_20210101=["1"], rak_valm_v_10_20210101=["SSS"], asunnon_kaytolo_3_20190101=["SSS", "1", "0"], timeperiod_y=["2025"], contentscode=["asunto_lkm"])),
 "15fi": ("StatFin/asku/15fi.px", lambda k: q(alue_23_20260101=k, talotyyppi_4_20210101=["1"], timeperiod_y=["2025"], asuntokuntakoko_3_20190101=["SSS", "1"], sukupuoli_15_20190101=["SSS"], ikaryhma_27_20220101=["SSS", "60-"], contentscode=["asku-Lkm"])),
 "11ra": ("StatFin/vaerak/11ra.px", lambda k: q(alue_23_20260101=k, contentscode=["vaerak-vaesto", "vaesto_yli64_p"], timeperiod_y=["2015", "2025"])),
 "118w": ("StatFin/tjt/118w.px", lambda k: q(alue_23_20260101=k, contentscode=["asuntok", "tjt-kturaha_med"], timeperiod_y=["2025"])),
 "14ww": ("StatFin/tjt/14ww.px", lambda k: q(alue_23_20260101=k, contentscode=["rpt_aste"], timeperiod_y=["2025"])),
}
def hae():
    m = call("StatFin/raku/15er.px"); v = m["variables"][0]; k = v["values"]
    out = {"haettu_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "kunnat": dict(zip(k, v["valueTexts"])), "taulut": {}}
    for n, (p, f) in T.items():
        b = f(k); out["taulut"][n] = {"polku": p, "kysely": b, "vastaus": call(p, b)}
    json.dump(out, open("syote.json", "w"), ensure_ascii=False)
def taulu(js):
    ids, size = js["id"], js["size"]; keys = [sorted(js["dimension"][i]["category"]["index"], key=js["dimension"][i]["category"]["index"].get) for i in ids]
    d = {}
    for n, x in enumerate(js["value"]):
        idx = []
        for s in reversed(size): idx.append(n % s); n //= s
        d[tuple(keys[i][j] for i, j in enumerate(reversed(idx)) if size[i] > 1)] = x
    return d
if __name__ == "__main__":
    if "--hae" in sys.argv: hae()
    S = json.load(open("syote.json")); N = S["kunnat"]; t = {n: taulu(x["vastaus"]) for n, x in S["taulut"].items()}
    if "--avaimet" in sys.argv:
        for n in t: print(n, list(t[n].items())[:8]); 
        sys.exit()
    R = {}
    for k in N:
        B = t["15er"][(k, "SSS")]; E = t["15er"][(k, "04")] or 0
        A, H = t["15f6"][(k, "SSS")], t["15f6"][(k, "1")]
        p0, p1 = t["11ra"][(k, "vaerak-vaesto", "2015")], t["11ra"][(k, "vaerak-vaesto", "2025")]
        R[k] = dict(n=N[k], B=B, E=E, A=A, H=H, est=H * E / B, muutos=p1 / p0 - 1, vaki=p1,
                    v60=t["15fi"][(k, "SSS", "60-")], yks60=t["15fi"][(k, "1", "60-")], kaikki=t["15fi"][(k, "SSS", "SSS")],
                    puu=t["15er"][(k, "07_08")], med=t["118w"].get((k, "tjt-kturaha_med")), rpt=t["14ww"].get((k,)), lkm=t["118w"].get((k, "asuntok")))
    def summa(L, nimi):
        s = lambda f: sum(R[k][f] or 0 for k in L)
        w = lambda f: sum((R[k][f] or 0) * R[k]["est"] for k in L if R[k][f]) / sum(R[k]["est"] for k in L if R[k][f])
        print(f"{nimi}: kuntia {len(L)}, väkeä {s('vaki'):,}, pientaloasuntoja {s('A'):,}, asuttuja {s('H'):,} ({s('H')/s('A'):.0%}), sähkölämm. rakennuksia {s('E'):,} ({s('E')/s('B'):.0%}), puu {s('puu')/s('B'):.0%}, "
              f"ARVIO asuttuja sähkölämm. {s('est'):,.0f}, vanhin 60+ {s('v60')/s('kaikki'):.0%}, yksin 60+ {s('yks60')/s('kaikki'):.0%}, "
              f"mediaanitulo (kuntien, painotettu) {w('med'):,.0f}, pienitul. {w('rpt'):.1f} %")
    k = [x for x in R if x != "SSS"]
    print("tarkistus koko maa:", {a: (R["SSS"][a], sum(R[x][a] or 0 for x in k)) for a in ("B", "E", "H", "vaki")})
    print("SSS med", R["SSS"]["med"], R["SSS"]["rpt"])
    summa(k, "koko maa")
    for r in (0, -.05, -.10, -.15): summa([x for x in k if R[x]["muutos"] <= r], f"väki muuttunut <= {r:.0%} 2015-2025")
    PS = "Iisalmi Joroinen Kaavi Keitele Kiuruvesi Kuopio Lapinlahti Leppävirta Pielavesi Rautalampi Rautavaara Siilinjärvi Sonkajärvi Suonenjoki Tervo Tuusniemi Varkaus Vesanto Vieremä".split()
    P = [x for x in k if N[x] in PS]; summa(P, "Pohjois-Savo"); summa([x for x in P if R[x]["muutos"] <= -.10], "Pohjois-Savo, <= -10 %")
    for x in sorted(P, key=lambda x: R[x]["muutos"]): r = R[x]; print(f"  {r['n']:<14}{r['muutos']:7.1%} asuttu {r['H']:6} sähkö-osuus {r['E']/r['B']:.0%} arvio {r['est']:6.0f} med {r['med']} pt {r['rpt']}")
