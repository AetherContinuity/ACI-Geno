"""Kattoiko SE1:n oma ylijäämä viennin Suomeen talvitunteina? Staattinen laskelma, ei ennuste.

Tunnit: tammi-, helmi- ja joulukuu 2026, kun nettovirta SE1->FI > 1 500 MW. Lisäkuorma tasaisena (TWh/v).
Laskelma ei salli vesivoiman lisäajoa eikä erottele läpikulkua SE2:sta.
Käyttö: python3 -I se1_kattavuus.py se1-tunnit-2025-2026.csv.gz
"""
import csv, gzip, sys

r = []
for x in csv.DictReader(gzip.open(sys.argv[1], "rt")):
    if x["tunti_utc"][:7] in ("2026-01", "2026-02", "2026-12") and all(x.values()):
        n = float(x["fi_vienti_mw"]) - float(x["fi_tuonti_mw"])
        if n > 1500:
            r.append((float(x["tuotanto_mw"]) - float(x["kulutus_mw"]), n))
print("tunteja", len(r))
for twh in (0, 5, 10):
    lisa = twh * 1e6 / 8760
    print(f"+{twh} TWh/v ({lisa:.0f} MW): ylijäämä kattaa {sum(b - lisa >= n for b, n in r) / len(r):.0%}")
