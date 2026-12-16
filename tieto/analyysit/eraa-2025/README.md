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

1. **Kivihiili 688 MW markkinoilla 2030: yksiköitä ei voi tunnistaa julkisesta datasta (selvitys 16.12.2026).**
   - Luku on sama ERAA 2025:n konsultaatiota edeltävässä (pre-CfE) ja lopullisessa versiossa, joten se on tullut
     kansallisesta syötteestä (Fingridin PEMMDB) eikä muuttunut kuulemisessa.
   - ERAA:n teknologialuokissa ei ole turvetta. EV:n rekisterissä (22.5.2026) turvetta on 1 172 MW (kaukolämpö-CHP
     718 MW, teollisuus-CHP 454 MW) ja kivihiiltä 840 MW (Meri-Pori 565, Vaskiluoto 2 230, Kymijärvi 1 45).
   - ENTSO-E:n yksikkölista (A71) luettelee kivihiileksi myös suljettuja yksiköitä (Hanasaari, Salmisaari), joten
     sekään ei ratkaise jakoa.
   - **Kaksi selitystä, kumpaakaan ei ole vahvistettu:** (a) jäljellä olevat hiilivoimalat (silloin 2030 luku on
     ristiriidassa lain 416/2019 kanssa, ellei kyse ole reservistä); (b) turve tai sekapolttoaine on luokiteltu
     "Hard coal" -luokkaan (silloin lakiristiriitaa ei ole). Hyppy 44 MW:sta (ERAA 2024) 688 MW:iin ilman uusia
     hiilivoimaloita viittaa luokittelumuutokseen, mutta se on päättely, ei näyttö.
   - Ratkaisu vaatisi ERAA:n polttoaineluokittelun (PEMMDB-ohje) tai Fingridin syötteen. **Ei käytetä johtopäätöksessä.**
2. **Jousto kantaa tuloksen.** Vuonna 2030 akkuja 3,1 GW ja sähköautojen joustoa 2,8 GW. Malmipuro ym. 2026 sai Suomen
   LOLE:ksi 2,6–9,1 h/a juuri sähköautojen joustosta riippuen. Akut ovat 1–2 tunnin resursseja: ne eivät kata
   monipäiväistä jaksoa.
3. **Kulutus alapäässä.** Jos kulutus seuraa KMA:ta (116 TWh), ERAA 2030:n riskitaso on aliarvio.

4. **Huippukulutus alittaa toteutuneen (selvitettävä).** ERAA 2025:n suurin tuntikulutus 36 säävuodesta on 13,7 GW
   (2028) ja 15,2 GW (2030); ERAA 2024:ssä 14,3 GW (2028). Toteutunut: 15 105 MWh/h 7.1.2016 klo 17–18 (−25 °C,
   Fingrid); 15 279 MW 8.1.2026 klo 11–11.15 ja 15 553 MW samana iltana (varttiarvoja; Verkkouutiset, Kaleva 10.1.2026).
   Ero vuoden 2028 oletukseen 1,4–1,8 GW. Mahdolliset syyt: (a) sähkölämmitys on mallinnettu joustoksi eikä
   kulutukseksi (FI 2030: "Power to heat" 4 166 MW varastoluokassa, lisäksi "HP - iDSR"), jolloin malli olettaa
   lämmityskuorman joustavan kovimmalla pakkasella; (b) säävuosien lämpötilavaste on liian loiva. Ratkaistaan ERAA:n
   kulutusmenetelmästä (Annex 2) ennen johtopäätöstä.

Johtopäätös vaatii EVA:n jälkeiset kapasiteetit (ERAA 2025 Annex 5 / Annex 3), ei vain syöttöä.
