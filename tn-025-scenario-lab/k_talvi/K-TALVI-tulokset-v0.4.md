# K-TALVI v0.4 — tulokset (pitkä LNG-katko)

**8.12.2026** · ennakkokirjaus [v0.4](../K-TALVI-ennakkokirjaus-v0.4.md), lukittu yhdistämällä #85 ennen ajoa · ajo `k_paatos/v12.py` (main d9fb7db) · [JSON](../k_paatos/tulokset/k-talvi-v0.4.json) · parametrien SHA256 `a68445b7…8648`

Yksi moottori (18,4 MWe), 5 GWh:n varasto täytenä 1.1., varmuuspohja 50 %, L1-laukaisija 200 €/MWh. Yli 200 €/MWh:n tunteja oli 187 (hinta 2024) ja 149 (hinta 2025).

## T7 kumoutuu

Moottorisähkö yli 200 €/MWh:n tunneilla, LNG poikki (MWh):

| Hinta, kulma | Oma 10 MW | P6c | Suhde |
|---|---|---|---|
| 2024 low | 3 447 | 2 012 | 1,71 |
| 2024 high | 3 447 | 2 252 | 1,53 |
| 2025 low | 2 747 | 1 533 | 1,79 |
| 2025 high | 2 747 | 1 865 | **1,47** |

Suhde jää yhdessä yhdistelmässä alle 1,5:n ja kaikissa alle 2:n. Ero on todellinen, mutta pienempi kuin hypoteesi oletti.

## Havainnot

1. **LNG-katkossa P6c palvelee 55–68 % kalleimmista tunneista** (110/187, 123/187, 84/149 ja 102/149). Varasto on tyhjä 2 226–5 899 tuntia vuodessa. Oma PtX ja hankeyhtiö palvelevat kaikki 187 tai 149 tuntia, eikä niiden varasto tyhjene koskaan (minimi 1,5–2,8 GWh).
2. **P6c:n täysi alkuvarasto kattaa talven alun.** Varasto on täynnä 1.1., ja tammi–helmikuun kalliit tunnit ehtivät käyttää sen. Siksi suhde jää alle kahden. Jos katko alkaisi syksyllä, kun varastoa on jo kulutettu, tai jatkuisi toiselle talvelle, ero kasvaisi. Kalenterivuoden malli ei ajanut kumpaakaan.
3. **Lämpövajetta tai öljylämpöä ei synny missään tapauksessa.** Lämmön varmuus tulee puusta (HP3 ja hakekattila), ei kaasusta. Kaasuvaraston varmuusarvo on sähköä kalleimpina tunteina, ei lämpöä.
4. **Hankeyhtiö antaa saman varmuuden kuin oma PtX.** Kun LNG on poikki, myös hankeyhtiö palvelee kaikki kalleimmat tunnit. Normaalitilassa LNG täyttää varaston ensin, eikä hankeyhtiön kaasua tarvita.
5. **Kalleimpien tuntien sähkömäärä on pieni:** enintään 3 447 MWh vuodessa, eli yhden moottorin täysi teho kyseisinä tunteina. Ero P6c:hen LNG-katkossa on 0,9–1,4 GWh sähköä vuodessa.

## Mitä tämä tarkoittaa

Oman tai hankeyhtiön PtX:n varmuusarvo on todellinen mutta rajattu. Pitkässä LNG-katkossa se pitää moottorin käytettävissä jokaisena kalliina tuntina, kun ostokaasuratkaisu menettää noin kolmanneksen niistä. Kyse on noin 1 GWh:sta sähköä vuodessa kalleimpina tunteina. Lämmön varmuus ei riipu kaasusta lainkaan. Jos tämä ero arvotetaan, hankeyhtiö tuottaa sen ilman Kuopion Energian omaa PtX-investointia (poikkeama 10).

## Rajaukset

Kalenterivuosi: katko alkaa täydellä varastolla tammikuussa. Hankeyhtiön tuotanto oletetaan Kuopion Energian käyttöön aina, kun varastossa on tilaa. Yksi moottori ja 5 GWh. Kustannuksia ei raportoida. Sää 2024, kysyntä mallinnettu.
