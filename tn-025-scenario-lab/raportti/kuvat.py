"""Raportin kuvat SVG:nä kokeiden tulostiedostoista (vain vakiokirjasto).

Käyttö: python3 kuvat.py   (kirjoittaa kuvat/-hakemistoon)
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent / "experiments"
OUT = HERE / "kuvat"
W, H, ML, MR, MT, MB = 900, 400, 70, 300, 46, 56
VARIT = ["#1f5fa8", "#d9822b", "#3a9a4a", "#b03a48", "#6b5ca5", "#7a7a7a"]


def lue(nimi):
    return json.loads((EXP / nimi).read_text(encoding="utf-8"))


def annuiteetti(r, n):
    return r / (1 - (1 + r) ** -n)


R = 0.05
# FlexTool 4.8.0 laskee investoinnin annuiteetin vuoden alun maksuina: r/(1-(1+r)^-n)·(1+r)^(off-1),
# discount_offset_investment off = 0 (oletus). Rajat lasketaan samalla tekijällä kuin ajon kokonaiskulu.
FLEX_OFF = 0.0


def flex_annuiteetti(r, n):
    return annuiteetti(r, n) * (1 + r) ** (FLEX_OFF - 1)


_REK = None


def rek(pid, variant="value"):
    global _REK
    if _REK is None:
        _REK = {q["id"]: q for q in json.loads((HERE.parent / "parametrit" / "rekisteri-v0.1.json")
                                               .read_text(encoding="utf-8"))["parameters"]}
    return _REK[pid][variant]


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;")


def fi(x, d=1):
    return f"{x:.{d}f}".replace(".", ",").replace("-", "−")


class Kuva:
    def __init__(self, otsikko, xnimi, ynimi, xmin, xmax, ymin, ymax, xtikit, ytikit):
        self.o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
                  'font-family="Helvetica,Arial,sans-serif" font-size="12">',
                  '<rect width="100%" height="100%" fill="white"/>',
                  f'<text x="{ML}" y="24" font-size="15" font-weight="bold">{esc(otsikko)}</text>']
        self.x0, self.x1, self.y0, self.y1 = xmin, xmax, ymin, ymax
        pw, ph = W - ML - MR, H - MT - MB
        for t in ytikit:
            y = self.Y(t)
            self.o.append(f'<line x1="{ML}" x2="{ML + pw}" y1="{y:.1f}" y2="{y:.1f}" stroke="#e3e3e3"/>')
            self.o.append(f'<text x="{ML - 6}" y="{y + 4:.1f}" text-anchor="end">{esc(fi(t, 0) if t == int(t) else fi(t))}</text>')
        for t, lab in xtikit:
            x = self.X(t)
            self.o.append(f'<text x="{x:.1f}" y="{MT + ph + 18}" text-anchor="middle">{esc(lab)}</text>')
        self.o.append(f'<line x1="{ML}" x2="{ML}" y1="{MT}" y2="{MT + ph}" stroke="#555"/>')
        self.o.append(f'<line x1="{ML}" x2="{ML + pw}" y1="{self.Y(max(ymin, min(0, ymax)) if ymin < 0 else ymin):.1f}" '
                      f'y2="{self.Y(max(ymin, min(0, ymax)) if ymin < 0 else ymin):.1f}" stroke="#555"/>')
        self.o.append(f'<text x="{ML + pw / 2}" y="{H - 12}" text-anchor="middle">{esc(xnimi)}</text>')
        self.o.append(f'<text x="16" y="{MT + ph / 2}" text-anchor="middle" transform="rotate(-90 16 {MT + ph / 2})">{esc(ynimi)}</text>')
        self.selite = 0

    def X(self, v):
        return ML + (v - self.x0) / (self.x1 - self.x0) * (W - ML - MR)

    def Y(self, v):
        return MT + (self.y1 - v) / (self.y1 - self.y0) * (H - MT - MB)

    def legenda(self, vari, teksti, viiva=True):
        y = MT + 8 + self.selite * 20
        x = W - MR + 14
        if viiva:
            self.o.append(f'<line x1="{x}" x2="{x + 22}" y1="{y}" y2="{y}" stroke="{vari}" stroke-width="3"/>')
        else:
            self.o.append(f'<rect x="{x}" y="{y - 7}" width="22" height="14" fill="{vari}"/>')
        self.o.append(f'<text x="{x + 28}" y="{y + 4}">{esc(teksti)}</text>')
        self.selite += 1

    def viiva(self, pts, vari, teksti, katko=False):
        d = " ".join(f"{self.X(x):.1f},{self.Y(y):.1f}" for x, y in pts)
        dash = ' stroke-dasharray="6 4"' if katko else ""
        self.o.append(f'<polyline points="{d}" fill="none" stroke="{vari}" stroke-width="2.5"{dash}/>')
        for x, y in pts:
            self.o.append(f'<circle cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="3.5" fill="{vari}"/>')
        self.legenda(vari, teksti)

    def kaista(self, y0, y1, vari, teksti):
        pw = W - ML - MR
        self.o.append(f'<rect x="{ML}" y="{self.Y(y1):.1f}" width="{pw}" height="{self.Y(y0) - self.Y(y1):.1f}" '
                      f'fill="{vari}" opacity="0.18"/>')
        self.legenda(vari, teksti, viiva=False)

    def pylvas(self, x, leveys, arvo, vari, nimi=None, arvoteksti=True):
        y0, y1 = self.Y(0), self.Y(arvo)
        self.o.append(f'<rect x="{self.X(x) - leveys / 2:.1f}" y="{min(y0, y1):.1f}" width="{leveys}" '
                      f'height="{abs(y0 - y1):.1f}" fill="{vari}"/>')
        if arvoteksti:
            self.o.append(f'<text x="{self.X(x):.1f}" y="{min(y0, y1) - 5:.1f}" text-anchor="middle">{esc(fi(arvo))}</text>')

    def tallenna(self, nimi):
        OUT.mkdir(exist_ok=True)
        (OUT / nimi).write_text("\n".join(self.o + ["</svg>"]) + "\n", encoding="utf-8")


def k1_varasto():
    """Varaston nettohyöty koon mukaan, uusi louhinta, korko 5 %, 40 v."""
    capex = 3.33e6 * annuiteetti(0.05, 40)
    oma = {r["gwh"]: r for r in lue("S1-buffer-size-2024-result.json")["series"]["smr0_loss1e-05"]["rows"]}
    kus = {r["gwh"]: r for r in lue("S1-buffer-size-cost-rule-2024-result.json")["series"]["smr0_loss1e-05"]["rows"]}
    ft = lue("S1-flextool-vertailu-2024-result.json")["skenaariot"]

    def ftk(s):
        k = ft[s]["kustannukset_meur_v"]
        return k["commodity_cost"] + k["commodity_sales"] + k["other operational"]
    base = ftk("koko_0.8")
    koot = [0.8, 2.5, 6, 12.5, 30]
    k = Kuva("Kuva 1. Lämpövaraston nettohyöty koon mukaan (uusi louhinta, ei SMR:ää, ei VolagHyta)",
             "varaston koko, GWh", "M€ vuodessa", 0, 31, -4.5, 1.5,
             [(x, fi(x, 1).rstrip("0").rstrip(",")) for x in koot], [-4, -3, -2, -1, 0, 1])
    k.viiva([(g, oma[g]["net_eur"]["high_base"] / 1e6) for g in koot], VARIT[0], "oma malli, vanha kattilasääntö")
    k.viiva([(g, kus[g]["net_eur"]["high_base"] / 1e6) for g in koot], VARIT[1], "oma malli, kustannussääntö")
    k.viiva([(g, base - ftk(f"koko_{g:g}") - (g - 0.8) * capex / 1e6) for g in koot], VARIT[2],
            "FlexTool-optimi", katko=True)
    k.tallenna("kuva1-varasto.svg")


def k2_ohjaus():
    oma = lue("S1-buffer-size-2024-result.json")["series"]["smr0_loss1e-05"]["rows"][0]["opex_eur"] / 1e6
    kus = lue("S1-buffer-size-cost-rule-2024-result.json")["series"]["smr0_loss1e-05"]["rows"][0]["opex_eur"] / 1e6
    f = lue("S1-flextool-vertailu-2024-result.json")["skenaariot"]["koko_0.8"]["kustannukset_meur_v"]
    opt = f["commodity_cost"] + f["commodity_sales"] + f["other operational"]
    k = Kuva("Kuva 2. Käyttökulu ohjaustavan mukaan (varasto 0,8 GWh)", "", "M€ vuodessa", 0, 4, 0, 36,
             [(1, "vanha kattilasääntö"), (2, "kustannussääntö"), (3, "optimi (FlexTool)")], [0, 10, 20, 30])
    for i, (v, c) in enumerate([(oma, VARIT[0]), (kus, VARIT[1]), (opt, VARIT[2])], 1):
        k.pylvas(i, 70, v, c)
    k.tallenna("kuva2-ohjaus.svg")


def k3_hukka():
    vh = lue("S1-flextool-volaghy-2024-result.json")["skenaariot"]
    smr = lue("S1-flextool-smr-ptx-2024-result.json")["skenaariot"]
    sw = lue("S1-buffer-sweep-2024-result.json")["report"]["B"]["cases"]
    H = 8784
    sarjat = [
        ("SMR 95 MW, oma malli", sw["0.8"]["smr_rejected_mwhth"] / 1e3, VARIT[0]),
        ("SMR 95 MW + 90 GWh, oma malli", sw["90"]["smr_rejected_mwhth"] / 1e3, VARIT[0]),
        ("SMR 95 MW, optimi", 95 * H / 1e3 - smr["v0.8_s95_p0"]["lampo_mwh"]["smr:heat"] / 1e3, VARIT[2]),
        ("VolagHy, optimi", 640 - vh["vh15_v0.8_s0"]["lampo_mwh"]["volaghy:heat"] / 1e3, VARIT[3]),
        ("SMR 95 + VolagHy, optimi", 95 * H / 1e3 - vh["vh15_v0.8_s95"]["lampo_mwh"]["smr:heat"] / 1e3
         + 640 - vh["vh15_v0.8_s95"]["lampo_mwh"]["volaghy:heat"] / 1e3, VARIT[4]),
    ]
    k = Kuva("Kuva 3. Käyttämätön lämpö tasaisista lähteistä", "", "GWh vuodessa", 0, 6, 0, 700,
             [(i, str(i)) for i in range(1, 6)], [0, 200, 400, 600])
    for i, (nimi, v, c) in enumerate(sarjat, 1):
        k.pylvas(i, 56, v, c)
        k.legenda(c, f"{i}: {nimi}", viiva=False)
    k.tallenna("kuva3-hukka.svg")


def k4_ptx():
    a = lue("S1-flextool-rfnbo-2024-result.json")["skenaariot"]
    b = lue("S1-flextool-rfnbo-hinnat-2024-result.json")["skenaariot"]
    c = lue("S1-flextool-smr-ptx-2024-result.json")["skenaariot"]
    base = a["koko_0.8"]["kayttokulu_meur_v"]

    def kate(d, s):
        return base - d[s]["kayttokulu_meur_v"]
    ii = [(70.5, kate(a, "v0.8_s0_pkaasu")), (100, kate(c, "v0.8_s0_p100")), (140, kate(a, "v0.8_s0_p140")),
          (200, kate(a, "v0.8_s0_p200")), (255, kate(b, "v0.8_s0_p255"))]
    i1 = [(140, kate(a, "v0.8_s0_p140_tI")), (200, kate(a, "v0.8_s0_p200_tI")), (255, kate(b, "v0.8_s0_p255_tI"))]
    k = Kuva("Kuva 5. PtX (20 MWe): käyttökate e-metaanin arvon mukaan", "e-metaanin arvo, €/MWh", "M€ vuodessa",
             50, 270, 0, 16, [(70.5, "70 oma"), (100, "100"), (140, "140"), (200, "200"), (255, "255")],
             [0, 4, 8, 12, 16])
    el_mw = 20.0
    ch4_mw = el_mw * rek("ptx_chain_eff_ch4_per_el")
    af = annuiteetti(R, rek("asset_lifetime_y"))
    inv = [el_mw * 1e3 * rek("electrolysis_capex_eur_per_kw", v) + ch4_mw * 1e3 * rek("methanation_capex_eur_per_kw_ch4", v)
           for v in ("low", "high")]
    ilman = [x * af / 1e6 for x in inv]
    kanssa = [(x + rek("co2_capture_capex_eur", v)) * af / 1e6 for x, v in zip(inv, ("low", "high"))]
    k.kaista(*ilman, VARIT[5], "annuiteetti ilman talteenottoa")
    k.kaista(*kanssa, VARIT[3], "annuiteetti talteenoton kanssa")
    k.viiva(ii, VARIT[0], "veroluokka II")
    k.viiva(i1, VARIT[1], "veroluokka I", katko=True)
    k.tallenna("kuva5-ptx.svg")


def smr_rajat():
    """Yhden LDR-50:n kannattavuusraja M€/reaktori (alin, ylin) käyttökululla 25 ja 19 €/MWh FlexTool-ajoista."""
    b = lue("S1-flextool-smr-suotuisa-2024-result.json")["skenaariot"]
    b.update(lue("S1-flextool-smr-hp2-2024-result.json")["skenaariot"])
    per_eur = flex_annuiteetti(R, rek("smr_lifetime_y")) / 1e6       # M€/v per investoitu €
    om_lisa = rek("smr_om_eur_mwh", "value") - rek("smr_om_eur_mwh", "low")
    out = {}
    for nimi, smr, ilman in (("nollaluok", "smr50_nollaluok", "ilman_smr_nollaluok"),
                             ("puu_ets", "smr50_suotuisa", "ilman_smr_puu_ets"),
                             ("hp2_nollaluok", "smr50_hp2_nollaluok", "ilman_smr_hp2_nollaluok"),
                             ("hp2_puu_ets", "smr50_hp2_puu_ets", "ilman_smr_hp2_puu_ets")):
        saasto = b[ilman]["kokonaiskulu_meur_v"] - b[smr]["kokonaiskulu_meur_v"]
        lampo = b[smr]["lampo_mwh"]["smr:heat"]
        raja = [(rek("smr_series_capex_eur", "low") + (saasto - d * lampo / 1e6) / per_eur) / 1e6 for d in (om_lisa, 0)]
        out[nimi] = (round(raja[0]), round(raja[1]))
    return out


def k5_smr():
    rj = smr_rajat()
    k = Kuva("Kuva 4. Yhden LDR-50:n kannattavuusraja (ei VolagHyta)", "", "M€ / reaktori",
             0, 7, 0, 380, [(1, "A"), (2, "B"), (3, "C"), (4, "D"), (5.4, "sarja"), (6.4, "FOAK")], [0, 100, 200, 300])
    sarja = (round(rek("smr_series_capex_eur", "low") / 1e6), round(rek("smr_series_capex_eur", "high") / 1e6))
    foak = (round(rek("smr_foak_capex_eur", "low") / 1e6), round(rek("smr_foak_capex_eur", "high") / 1e6))
    pylvaat = ((1, rj["hp2_nollaluok"], VARIT[4], "A: HP2 jatkaa, puu nollaluokiteltu"),
               (2, rj["nollaluok"], VARIT[0], "B: HP2 suljettu, puu nollaluokiteltu"),
               (3, rj["hp2_puu_ets"], VARIT[2], "C: HP2 jatkaa, puu päästökaupassa"),
               (4, rj["puu_ets"], VARIT[1], "D: HP2 suljettu, puu päästökaupassa"),
               (5.4, sarja, VARIT[5], "rekisteri: sarjayksikkö"),
               (6.4, foak, VARIT[3], "rekisteri: ensimmäinen laitos"))
    for x, (lo, hi), c, nimi in pylvaat:
        y0, y1 = k.Y(lo), k.Y(hi)
        k.o.append(f'<rect x="{k.X(x) - 22:.1f}" y="{y1:.1f}" width="44" height="{y0 - y1:.1f}" fill="{c}" opacity="0.85"/>')
        k.o.append(f'<text x="{k.X(x):.1f}" y="{y1 - 5:.1f}" text-anchor="middle">{lo}–{hi}</text>')
        k.legenda(c, nimi, viiva=False)
    k.tallenna("kuva4-smr.svg")


if __name__ == "__main__":
    k1_varasto(); k2_ohjaus(); k3_hukka(); k4_ptx(); k5_smr()
    print("ok", sorted(p.name for p in OUT.glob("*.svg")))
