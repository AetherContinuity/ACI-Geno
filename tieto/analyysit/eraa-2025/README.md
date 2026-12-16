# ERAA 2025: Suomen kulutus- ja kapasiteettioletukset

**Haettu 16.12.2026** ENTSO-E:n ERAA 2025 modelling data -sivulta (Dashboard Raw Data, zip sha256 45e16e95…).
`poimi.py` poimii FI00-rivit → `fi-oletukset.json`. Nämä ovat syöteoletuksia (National Trends), eivät taloudellisen
elinkelpoisuusarvion (EVA) jälkeisiä kapasiteetteja.

## Kulutus (keskiarvo säävuosista)

| | 2028 | 2030 | 2033 | 2035 |
|---|---|---|---|---|
| ERAA 2025, TWh | 93,5 | 106,3 | 122,3 | 129,4 |
| ERAA 2025, huippu GW (max) | 13,7 | 15,2 | 17,2 | 18,2 |
| ERAA 2024, TWh | 96,3 | 105,6 | – | 118,7 |

Vertailu 2030: KMA 2025 116 TWh; Fingrid Q3/2024 106–123 TWh. **ERAA 2025 on vaihteluvälin alapäässä**, noin 10 TWh
alle KMA:n.

## Kapasiteetti, MW ("Available on market")

| | 2028 | 2030 | 2033 | 2035 |
|---|---|---|---|---|
| Kivihiili | 688 | 688 | 458 | 240 |
| Maakaasu | 1 265 | 1 148 | 1 023 | 964 |
| Biopolttoaine | 1 308 | 1 228 | 1 228 | 1 178 |
| Akut | 1 911 | 3 111 | 4 111 | 4 711 |
| Kulutusjousto (DSR) | 1 332 | 1 679 | 2 132 | 2 490 |
| Sähköautojen implisiittinen jousto | 1 543 | 2 825 | 5 446 | 7 715 |

ERAA 2024 kivihiili: 170 (2028), 44 (2030), 0 (2035).

## Havainnot (selvitettävä, ei vielä johtopäätöksiä)

1. **Kivihiili 688 MW markkinoilla 2030.** Laki 416/2019 kieltää hiilen energiakäytön 1.5.2029 alkaen. Poikkeuksia ovat
   vakavat häiriötilanteet ja tehoreserviin hyväksytyt laitokset, mutta ERAA:n maakommentin mukaan reserviin ei ole
   sopimuskapasiteettia. Kivihiili myös kasvoi ERAA 2024:stä (44 MW 2030) ERAA 2025:een (688 MW). Selvitettävä:
   Meri-Porin paluu, polttoaineluokittelu (monipolttoainelaitos?) ja EVA:n jälkeinen tila.
2. **Jousto kantaa tuloksen.** Vuonna 2030 akkuja 3,1 GW ja sähköautojen joustoa 2,8 GW. Malmipuro ym. 2026 sai Suomen
   LOLE:ksi 2,6–9,1 h/a juuri sähköautojen joustosta riippuen. Akut ovat 1–2 tunnin resursseja: ne eivät kata
   monipäiväistä jaksoa.
3. **Kulutus alapäässä.** Jos kulutus seuraa KMA:ta (116 TWh), ERAA 2030:n riskitaso on aliarvio.

Johtopäätös vaatii EVA:n jälkeiset kapasiteetit (ERAA 2025 Annex 5 / Annex 3), ei vain syöttöä.
