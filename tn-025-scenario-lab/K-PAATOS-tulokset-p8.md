# K-PÄÄTÖS — poikkeama 8: tulokset

**8.12.2026** · [poikkeama 8](K-PAATOS-poikkeama-8.md), lukittu yhdistämällä #74 ennen ajoa · ajo `k_paatos/v08.py` (main 5946bf0) · tulokset `k_paatos/tulokset/k-paatos-p8.json` · parametrien SHA256 `6af9f96a…2783`

**Herkkyysajo, ei lukittu tulos.** Tila M0–V0, menetelmä A, 144 tapausta: 2 kokoa × 2 vuotta × 2 kulmaa × biogeeninen ETS 0/1 × 3 kaasutasoa × 3 PtX-kynnystä.

## 1. Varaston tase toimii

- Lämpövajetta, varmuuspohjan käyttöä ja öljylämpöä ei ole yhdessäkään tapauksessa.
- Varasto päätyy vuoden aikana varmuuspohjaan (50 %) kaikissa tapauksissa. Pohjan yläpuolinen kaasu käytetään siis kokonaan.
- Pelkkää sähköajoa ei käytännössä ole: Satamassa 0–216 MWh, Light 1:ssä 0. Pohjan yläpuolinen kaasu menee lämpöön.

## 2. Havainnot

1. **E-metaanin hinta ei ole ongelma, määrä on.** Halvimpien tuntien sähköllä varaston keskihinta on 11–25 €/MWh CH₄, kun ostokaasu päästöoikeuksineen maksaa noin 65–75 €/MWh. Light 1 tuottaa kuitenkin vain noin 4,4–17,7 GWh metaania vuodessa (10 MW × 0,505 × 880–3 510 h). Moottorit polttavat 6,9–20 GWh. P6c:ssä samat moottorit polttavat ostokaasua 2–33 GWh. Ero syntyy siitä, ettei P7 voi ajaa moottoreita sähkön hintapiikeissä niin paljon kuin rajoittamattomalla ostokaasulla.
2. **Light 1 ei saavuta P6c:tä 60 %:n avustuksellakaan.** Option hinta (P7 − P6c) M€/v:

   | Kaasun hinta | 0 % avustus | 60 % avustus |
   |---|---|---|
   | ajovuosi 2024/2025 | 2,1–4,7 | 0,7–2,1 |
   | 2022 keskiarvo | 1,6–4,5 | 0,1–1,9 |
   | 2022 kallein kuukausi | 1,5–4,5 | 0,0–1,8 |

   Satama-koossa 0 %:lla 2,9–9,9 ja 60 %:lla −0,1…+4,6 M€/v. 60 %:n avustuksella P7 on P6c:tä halvempi vain 2 tapauksessa 144:stä.
   Poikkeaman 6 tulos (Light 1 noin kustannusneutraali 60 %:lla) oli liian optimistinen: siinä moottorit eivät olleet sidottuja tuotettuun metaaniin.
3. **Parasta tai P0:aa vastaan kääntöpistettä ei ole** (s* −2,2…−0,4). Tulos on sama kuin poikkeamassa 6.
4. **Kaasun hintastressi toimii nyt oikeaan suuntaan, mutta vaikutus on pieni.** P7 ei osta kaasua, joten sen hinta ei muutu. P6c kallistuu 0,2–1,5 €/MWh, koska kalliilla kaasulla sen moottorit ajavat vähemmän. Option hinta laskee 0,3–0,8 M€/v. Vuoden 2022 kalleimmankaan kuukauden hinta ei käännä tulosta.
5. **Korkeampi PtX-kynnys on parempi.** Kynnyksellä q = 40 % option hinta on pienin jokaisessa tapauksessa. Lisätunnit maksavat enemmän, mutta lisämetaani korvaa kalliimpaa lämpöä. Tämä viittaa siihen, että Light 1:ssä on elektrolyysiä liian vähän moottoriin nähden, tai että moottori on mitoitettu varmuudelle eikä taloudelliselle ajolle.

## 3. Mitä tämä tarkoittaa

- Light 1:n hinta kotimaisesta, fossiilittomasta varmuudesta on ostokaasuun verrattuna noin 0–2 M€ vuodessa 60 %:n avustuksella ja 1,5–4,7 M€ ilman. Pilotin perustelu on varmuus ja oppiminen, ei kustannussäästö. Raha, jolla tämä ero katetaan, pitää nimetä: avustus, huoltovarmuusmaksu tai kapasiteettikorvaus.
- Pitkän tuontikriisin arvo (LNG-täydennys 0) ei näy tässä ajossa. Se on K-TALVI:n kysymys.
- Mitoitus on seuraava kysymys: elektrolyysin ja moottorin suhde sekä varmuuspohjan koko. Molemmat ovat tässä kiinteitä valintoja.

## 4. Rajaukset

Sääntöpohjainen ajo, vuositason kynnys, varmuuspohja 50 % (H). Nesteytyksen, vastaanoton ja CO₂-puskurin pääoma puuttuu. E-metaanille oletetaan kaasuvero. Alkuvaraston arvo käyttää vuoden hintajakaumaa.
