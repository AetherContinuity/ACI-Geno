"""Tiukkojen jaksojen rakenne RP_margin-sarjasta: kesto, palautuminen, toistettavuus.

Lukittu menetelma (16.12.2026, ennen talven 2026-27 dataa). Muutos = uusi tiedosto.

Syote: WEM:n lukittu kalibrointitiedosto (aci/wem-rp-calibration/v2), 15 min.
Tapahtuma = yhtajaksoiset vartit, joilla RP_margin < raja. Rajat ovat kalibroinnin
omat vyohykerajat (0,6 / 0,4 / 0,2 / 0,05), eivat tata analyysia varten valittuja.
Vuorokausi = Europe/Helsinki.

Mittarit rajaa kohden:
  kesto      yhtajaksoisen tapahtuman pituus (h); osuus <= 2 h ja <= 4 h
  vrk_tunnit tapahtumatunnit samana vuorokautena
  palautuminen saman vuorokauden perakkaisten tapahtumien valinen aika (h)
  toistuvuus pisin perakkaisten tapahtumapaivien putki

Kaytto: python3 -I kuvaa.py <rp-margin-tiedosto.json> [odotettu_hash] > tulos.json
"""
import json, sys
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

RAJAT = (0.6, 0.4, 0.2, 0.05)
Q = timedelta(minutes=15)
HKI = ZoneInfo("Europe/Helsinki")


def lue(polku, odotettu):
    d = json.load(open(polku, encoding="utf-8"))
    if odotettu and d.get("_content_hash") != odotettu:
        sys.exit(f"hash {d.get('_content_hash')} != {odotettu}")
    pts = []
    for k, v in d["data"].items():
        if v.get("margin") is None:
            continue
        pts.append((datetime.fromisoformat(k.replace("Z", "+00:00")), v["margin"]))
    pts.sort()
    return d, pts


def tapahtumat(pts, raja):
    runs, cur = [], None
    for t, m in pts:
        if m < raja:
            if cur and t - cur["loppu"] == Q:
                cur["loppu"] = t; cur["n"] += 1; cur["min"] = min(cur["min"], m)
            else:
                if cur: runs.append(cur)
                cur = {"alku": t, "loppu": t, "n": 1, "min": m}
        elif cur:
            runs.append(cur); cur = None
    if cur: runs.append(cur)
    return runs


def kuvaa(pts, raja):
    runs = tapahtumat(pts, raja)
    if not runs:
        return {"raja": raja, "tapahtumia": 0}
    kestot = sorted(r["n"] * 0.25 for r in runs)
    n = len(kestot)
    pv = {}
    for r in runs:
        t = r["alku"]
        for _ in range(r["n"]):
            p = t.astimezone(HKI).date().isoformat(); pv[p] = pv.get(p, 0) + 0.25; t += Q
    paivat = sorted(pv)
    putket, s = [], 1
    for a, b in zip(paivat, paivat[1:]):
        if (datetime.fromisoformat(b) - datetime.fromisoformat(a)).days == 1: s += 1
        else: putket.append(s); s = 1
    putket.append(s)
    valit = [round((b["alku"] - a["loppu"] - Q).total_seconds() / 3600, 2)
             for a, b in zip(runs, runs[1:])
             if a["alku"].astimezone(HKI).date() == b["alku"].astimezone(HKI).date()]
    pisimmat = sorted(runs, key=lambda r: -r["n"])[:5]
    return {
        "raja": raja,
        "tapahtumia": n,
        "tunteja_yht": sum(kestot),
        "kesto_h": {"max": kestot[-1], "mediaani": kestot[n // 2],
                     "osuus_enint_2h": round(sum(x <= 2 for x in kestot) / n, 3),
                     "osuus_enint_4h": round(sum(x <= 4 for x in kestot) / n, 3)},
        "pisimmat": [{"alku_hki": r["alku"].astimezone(HKI).strftime("%Y-%m-%d %H:%M"),
                      "kesto_h": r["n"] * 0.25, "min_margin": round(r["min"], 3)} for r in pisimmat],
        "paivia": len(paivat),
        "vrk_tunnit_max": max(pv.values()),
        "vrk_tunnit_top5": sorted(pv.items(), key=lambda x: -x[1])[:5],
        "palautuminen_h": {"n": len(valit), "min": min(valit) if valit else None,
                            "max": max(valit) if valit else None},
        "pisin_perakkaisten_paivien_putki": max(putket),
    }


if __name__ == "__main__":
    d, pts = lue(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    out = {
        "_schema": "aci/tiukat-jaksot/v1",
        "_syote": {"tiedosto": "aethercontinuity.github.io:tools/data/rp-margin-talvi-2025-2026.json",
                   "content_hash": d.get("_content_hash"), "jakso": d.get("period"), "n": len(pts)},
        "_huom": "RP_margin mittaa saatoreservin (mFRR) jaljella olevaa korjauskykya, ei energiavajetta. "
                 "Tuonnilla katettu monipaivainen niukkuus ei nay tassa mittarissa.",
        "rajat": [kuvaa(pts, r) for r in RAJAT],
    }
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
