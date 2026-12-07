# K-PÄÄTÖS v0.2 — tulokset

**7.12.2026** · ennakkokirjaus [#50](../K-PAATOS-ennakkokirjaus-v0.1.md), [poikkeama 1](../K-PAATOS-poikkeama-1.md) · ajo `k_paatos/run_k_paatos.py` · parametrikuva SHA256 `6514cde5…3292` ([JSON](tulokset/k-paatos-v0.2.json)) · korvaa [v0.1:n](K-PAATOS-tulokset-v0.1.md), joka säilytetään vertailuksi

## Muutokset v0.1:een

1. **Kysyntä sovitettu ilmoitettuun huippuun.** Kaukolämmön huipputeho 300 MW (Kuopion Energia, S0-balances) ja vuosienergia 1 015,6 GWh täsmäävät, kun perusteho on 58,3 MW ja kerroin 4,685 MW/°C. v0.1:ssä perusteho oli kiinteä 35 MW ja huippu 375 MW.
2. **Moottoreiden polttoaine kohdistetaan** kylmimmän viikon suurimman tuonnin tunneille, ja moottorit ovat ajojärjestyksessä CHP:n jälkeen ja ennen sähkökattilaa. v0.1:ssä ne ajettiin ikkunan alusta ja ennen CHP:tä, jolloin ne syrjäyttivät HP3:n sähköä.
3. **Sataman pääomat Mission 010 -lähteistä** (M010-013…020): moottorit 895–2 500 €/kW, ALK/PEM-elektrolyysi 1 900–2 300 €/kW, metanointi 400–1 500 €/kW CH₄, CO₂-talteenotto 18–43 M€ (skaalausherkkyys), LNG-säiliö 2 000–8 000 €/m³, metanolisäiliö 0,02 M€/GWh.

## Hypoteesit

| | v0.2 | Ratkaisu (ennallaan v0.1:stä) |
|---|---|---|
| H1 optiokonflikti | 10/30 yhdistelmää (33 %) | **kumoutuu** |
| H2 ei dominoivaa | P1 paras mittarilla 2 kaikissa 24 tilassa, P5b mittarilla 4; mittarilla 3 kaikki 0 | **vahvistuu mittareilla 2–4**; mittari 1 laskematta |
| H3 kesäkuorman kilpailu | ottamatta 58 % (SMR etusijalla) / 99,5 % (VolagHy etusijalla) | **vahvistuu** |
| H4 riskinjako | P5a:n ostovelvoitteen alaraja 225–1 080 M€, P5b 0 | **vahvistuu mittarilla 4** |

H1:n raja: lupavuonna 2030 konflikti vaatii yli 5 vuoden läpimenoajan, vuonna 2033 yli 2 vuoden.

## Havainnot

1. **SMR:n koko ja sopimusmuoto ratkaisevat.** Verkko ottaa SMR:n lämmöstä vuodessa:

   | Moduuleja | SMR etusijalla | VolagHy etusijalla |
   |---|---|---|
   | 1 (50 MW) | 100 % | 59 % |
   | 2 (100 MW) | 86 % | 41 % |
   | 3 (150 MW) | 72 % | 30 % |

   Take-or-pay-sopimuksessa hyödynnetyn lämmön todellinen hinta on 1,0–3,3-kertainen sopimushintaan nähden. Yksi moduuli ilman VolagHyta on ainoa yhdistelmä, jossa kaikki lämpö menee käyttöön.

2. **SMR:n myöhästyminen tarkoittaa varakattiloita.** Ilman hankkeita ja SMR:ää vuonna 2036 P2:n lämmöstä 58 GWh/v (5,7 %) jää varakattiloiden varaan, P4/P6: 16 GWh/v, P1: 0.

3. **Huoltovarmuus nojaa kattilaluetteloon.** N-1 ilman varakattiloita (ei hankkeita, ei SMR:ää): P1 58 GWh, P4/P6 179 GWh, P2/P3/P5 492 GWh. Ennakkokirjattu N-1 varakattiloiden kanssa on kaikille 0.

4. **Keskittymä.** SMR Sorsasalossa ja VolagHy toteutuu: 98,7 % kaupungin lämmöstä kulkee järvenpohjakäytävän kautta. Pelkkä VolagHy: 60 %.

5. **Haapaniemen CO₂ kesällä.** VolagHyn toteutuessa HP3 polttaa kesä–elokuussa 241 tuntia 2 208:sta (v0.1: 46). Halvan kesäsähkön PtX jää suurimmaksi osaksi ilman Haapaniemen savukaasuja.

6. **Tuontihuippu.** Mustakorpi ja VolagHy nostavat kylmimmän viikon tuontihuippua noin 750–775 MW. Strategioiden ero on 104–130 MW (P1 vs. P2). P4/P6:n 15 GWh riittää moottoreille 136 tunniksi 168:sta: viikon keskimääräinen tuonti laskee 45 MW, huippu 22 MW.

## Mittari 4 (M€)

| | Pääoma | Ostovelvoite NA, alaraja | Puuttuu |
|---|---|---|---|
| P1 | ? | – | modernisointi; tasapainopiste P2:ta vastaan 200–360 |
| P2 | 200–360 | – | laajuus varmentamatta |
| P3, P5a | 0 | 225–1 080 | käyttö, polttoaine, kate |
| P4 | 117–271 | – | nesteytyslaitos, H₂-puskuri, pinon vaihto, liitynnät |
| P4b | 50–139 | – | metanolin hinta, moottoreiden metanolikelpoisuus |
| P5b | 0 | 0 | varakapasiteetti oletettu olemassa olevaksi |
| P6 | 55–161 | – | vastaanotto, ensitäyttö |

P4:n ja P6:n ero on oma PtX-ketju: elektrolyysi 38–46, metanointi 6–21 ja CO₂-talteenotto 18–43 M€, yhteensä 62–110 M€ ilman nesteytystä. Sillä summalla ostetaan polttoaineen tuotanto, ei lisää varmuutta: kylmimmän viikon tuonti on P4:ssä ja P6:ssa sama, koska molemmilla on sama varasto ja samat moottorit.

## Rajaukset

Ei sähkön hintaa eikä muuttuvia kuluja (mittari 1). Kysyntä on mallinnettu, huippu sovitettu ilmoitettuun 300 MW:iin, mutta tuntiprofiilia ei ole mitattu. Kiinteä ansiojärjestys, VolagHyn lämpö tasainen 73 MW, ei lämpövarastoa, hankkeiden kuormat nimellisinä. Pääomat ovat herkkyysvälejä eri toimitusrajoista ja hintavuosilta, eivät tarjouksia. HP3:n jatkuminen on oletus.
