# K-PÄÄTÖS — poikkeama 3: P1:n jako, P7/P7s, SMR-variantit ja käyttökulut

**7.12.2026** · kirjattu ennen v0.4-ajoa · koskee [K-PAATOS-ennakkokirjaus-v0.1.md](K-PAATOS-ennakkokirjaus-v0.1.md) §§ 2–4 ja [poikkeamaa 2](K-PAATOS-poikkeama-2.md)

Hypoteeseja H1–H4 ja niiden kumoamisehtoja ei muuteta. Muutokset koskevat strategiajoukkoa ja parametreja.

## 1. Syy

1. P1 ("HP2:n jatko tai modernisointi") niputti kolme eri investointia. Lindholmin mukaan HP2:n korvaaminen samanlaisella CHP-laitoksella maksaa yli 200 M€. Rajattu käyttöiän jatko on eri asia, ja pelkkä lämpökattila on kolmas. v0.3:n tasapainopiste (P1 voittaa alle 89–187 M€:n modernisoinnilla, jos SMR myöhästyy) ei kerro, kumpaa näistä luku tarkoittaa.
2. Satamalle ei ollut ympärivuotista CO2-lähdettä ilman VolagHyta. Biomassakattilan savukaasu on sellainen.
3. SMR:n käyttökulut puuttuivat. Fortumilla on yksinoikeus Steadyn reaktorien käyttö- ja kunnossapitopalveluihin, joten hinta ei synny kilpailussa.
4. P2 ja P3 ajettiin vain yhdellä mitoituksella. v0.3:n mukaan verkko absorboi kolmen moduulin lämmöstä 72 % ja yhden moduulin lämmöstä 100 % (ilman VolagHyta). Take-or-pay-ehdolla tehollinen lämmön hinta oli 1,0–3,3-kertainen sopimushintaan nähden. Mitoitus on siis päätösmuuttuja.

## 2. Strategiat (lisäykset ja jako)

| ID | Strategia | Pääoma rekisteristä |
|---|---|---|
| P0 | HP2 poistuu, ei uutta tuotantoa: HP3, sähkökattila ja nykyiset öljykattilat (362 MWth) ja öljyvarastot | ei pääomaa; nollavertailukohta kaikille |
| P1a | HP2:n rajattu käyttöiän jatko, HP3 jatkaa | `hp2_modernisation_capex_eur` = `?` → tasapainopiste kuten ennen |
| P1b | Uusi biomassa-CHP HP2:n kokoluokassa (70 MWe / 200 MWth) | `hp2_replacement_chp_capex_eur` 200 M€ alarajana; tasapainopiste yläsuuntaan |
| P1c | Biomassalämpökattila 200 MWth, ei sähköä | `biomass_hob_*` (DEA, 0,38–0,52 M€/MWth) |
| P7 | P1c ja Satama (elektrolyysi, metanointi, varasto, moottorit); CO2 kattilan savukaasusta ympäri vuoden | P1c + Sataman rekisterierät |
| P6o | Moottorit (DF) nykyisellä öljyvarastolla, ei LNG-säiliötä | moottorit |
| P6c | P1c ja P6 (ostokaasu, varasto, moottorit, ei PtX:ää) | P1c + P6 |
| P7s | P7 ja SMR palveluna (P3) | P7 + ostovelvoite |

Vanha P1 poistuu, ja sen v0.3-tulokset siirtyvät P1a:lle.

P7s:ssä kattila on kesällä seis, jos SMR kattaa kuorman. Kesän CO2 tulee silloin puskurivarastosta tai ostetaan (`kiuruvesi_co2_t_per_y`, `biogas_co2_lcoc_eur_t`). Molemmat raportoidaan, eikä kumpaakaan valita jälkikäteen.

## 3. SMR-variantit

Kumpikin ajetaan sekä P2:lle (oma) että P3:lle (palvelu).

| Variantti | Mitoitus | Ostoehto (P3) | Pääoma (P2) |
|---|---|---|---|
| SMR-150 | 3 × 50 MW | take-or-pay koko tuotannosta | `smr_foak_capex_eur` + sarjamoduuli |
| SMR-50 | 1 × 50 MW | joustava: maksetaan vain absorboidusta lämmöstä | `smr_series_capex_eur` alarajana; ensimmäisen laitoksen lisä raportoidaan tasapainopisteenä |

## 4. SMR:n käyttökulut

`smr_om_eur_mwh` (H): perusarvo 25 €/MWh, alaraja 19 ja yläraja 50 €/MWh. Erä kattaa käytön, kunnossapidon, polttoaineen ja jätehuollon.

- **Johdettu toimittajan omasta luvusta.** Steadyn mukaan LDR-50-lämpö maksaa alle 40 €/MWh pääoma mukaan lukien. Kuopion kahden reaktorin laitos maksaa toimittajan arvion mukaan 200 M€. Pääoman annuiteetti on 40 vuoden käyttöiällä, 800 GWh:n vuosituotannolla ja korolla 3–8 % 10,8–21,0 €/MWh. Käytölle jää siis 19–29 €/MWh, jos toimittajan luku pitää.
- **Yläraja on yhden myyjän sopimushinta**, 2 × perusarvo. Luku on hypoteesi, ei havainto, ja siksi mittari 1 raportoi lisäksi tasapainopisteen eli käyttökulun, jolla SMR-strategia menettää paremmuutensa kussakin tilassa.
- **HaaS-hinnan alaraja (P3)** on poikkeaman 2 sääntöä tarkentaen pääoman annuiteetti plus `smr_om_eur_mwh`, kun aiemmin se oli pelkkä annuiteetti. Yläraja säilyy ennallaan.

## 5. Ulkoisen lämmön hinta

`external_heat_price_eur_mwh` säilyy `?`:nä. Kuopion Energian julkinen lämmön ostohinnasto on talvella 31,03, keväällä ja syksyllä 26,22 sekä kesällä 14,98 €/MWh (alv 0). Se kirjataan O-luokkaan, mutta se on voimassa vain alle 1 MW:n toimittajille. VolagHyn ja Mustakorven perustapauksena sen käyttö on hypoteesi. Mittari 1 raportoi ulkoisen lämmön tasapainohinnan kuten ennenkin, ja hinnasto näytetään sen vertailukohtana.

## 6. Hintavuodet

DEA:n luvut ovat vuoden 2020 hintoja, eikä niitä indeksoida. Harha on alaspäin, eli se suosii P1c:tä ja P7:ää. Se kirjataan tulosraporttiin.

## 7. Hypoteesien arviointi laajennetulla joukolla

H2–H4 arvioidaan kahdesti:

- alkuperäisellä joukolla, jossa P1 = P1a, eli v0.3:n joukolla
- laajennetulla joukolla, johon kuuluvat P1a–c, P7, P7s ja SMR-variantit

Jos ratkaisu eroaa joukkojen välillä, molemmat raportoidaan, eikä kumpaakaan valita jälkikäteen. Laajennus ei näin voi kääntää lukittua tulosta huomaamatta.

## 8. Lämpövirrat, joita v0.3 ei laskenut

1. **PtX-lämpö.** Elektrolyysin matalalämpö ja metanoinnin reaktiolämpö ovat pakkotuotantoa aina, kun elektrolyysi ajaa. Määrät johdetaan rekisterin ketjuhyötysuhteesta (`ely_low_grade_heat_per_el`, `methanation_heat_per_el`), ei S2:n kennomallista: S2:n PEM-ajopiste (1,558 V) antaa lämmöksi vain 6,5 % sähköstä, mikä ei sovi yhteen rekisterin ketjuhyötysuhteen 0,505 kanssa (se vastaa noin 61 %:n vetyhyötysuhdetta). Ristiriita kirjataan S2:n avoimeksi kohdaksi. Matalalämpö kelpaa verkkoon vain lämpöpumpun kautta tai silloin, kun menolämpötila on lämmönlähteen lämpötilaa matalampi. Lämpöpumpun sähkö lasketaan.
2. **Moottorien sähköhinnan mukainen ajo.** Moottorit ajavat myös silloin, kun FI-tuntihinta ylittää niiden rajakustannuksen (polttoaine, päästöoikeus ja muuttuva käyttö), lämmön tarpeesta riippumatta. Lämpö menee verkkoon, jos verkossa on tilaa, ja muuten se hukataan lauhdutusjäähdyttimellä. Lämmön tarpeen mukainen ajo säilyy ennallaan.
3. **Käyttämätön lämpö** raportoidaan lähteittäin (SMR, VolagHy, Mustakorpi, PtX, moottorit) ja kuukausittain, samoin lauhdutusjäähdyttimen tarvittava teho (MW) kussakin strategiassa ja tilassa. Jäähdyttimen pääoma on `?` ja raportoidaan tasapainopisteenä.

## 8b. Moottorien rahoitus

Moottoreista raportoidaan mittarit 1 ja 4 kahdesti: omistajan pääomana ja kolmannen osapuolen rahoittamina. Kolmas osapuoli voi olla Fingridin reservimarkkina, tehoreservi tai muu varmuusmaksaja. Lisäksi raportoidaan tasapainopiste `engine_third_party_capacity_payment_eur_kw_y` eli vuosimaksu €/kW, jolla moottorit ovat omistajalle kustannusneutraalit. Kapasiteettimekanismin päästöraja (`capacity_mechanism_co2_limit_g_kwh`) tarkistetaan kullekin polttoaineelle. Jos öljykäyttö ylittää rajan, P6o ei ole kelpoinen kapasiteettimaksuihin, ja tämä raportoidaan.

## 9. Hakkeen hinta

Hakkeen hinta ei piikannut kuten sähkö, vaan nousi tasaisesti ja jäi uudelle tasolle: noin 23 €/MWh vuonna 2021, huippu 39,8 vuoden 2025 toisella neljänneksellä ja 37,6 vuoden 2026 toisella neljänneksellä (Tilastokeskus 12gb). Riski on siis pysyvä tasosiirto, ei tilapäinen piikki. Mittari 1 ajetaan P1a–c:lle, P6c:lle, P7:lle ja P7s:lle kolmella hakkeen hinnalla:

- `woodchip_eur_mwh_2021` (O): tuontikatkoa edeltänyt taso
- vuosien 2024 ja 2025 keskiarvo (poikkeama 2)
- `woodchip_stress_eur_mwh` (H): sama suhteellinen tasosiirto toistuu

P7:n ja P7s:n erotus kolmella hinnalla on SMR:n arvo hintasuojana.

Logistiikkaa ei pidetä P1c:n riskinä. Tontilla on runkopuuvarasto (`haapaniemi_log_yard_mwh`, 13–26 GWh, H), joka on samaa suuruusluokkaa kuin Sataman kaasuvarasto (`satama_storage_mwh` 15 GWh). Mittari 3 ja polttoaineomavaraisuus lasketaan P0:lle, P1a–c:lle, P6c:lle ja P7:lle sen kanssa ja ilman sitä. Varaston käyttönopeutta rajaa haketus (`haapaniemi_chipping_mw`, `?`). Vesikuljetus Kumpusaaren kautta pysyy skenaariona ([S1-Satama-Kumpusaari-logistiikka](S1-Satama-Kumpusaari-logistiikka.md)), eikä sitä mallinneta tässä. Haapaniemen hankintaketju ja -sopimukset ovat käytössä, ja 200 MWth:n kattila polttaa vähemmän kuin HP2 (`hp2_rated_fuel_mw` 280).

## 9b. Laskentasäännöt v0.4 (korjaukset v0.3:een, kirjattu ennen ajoa)

1. **Fossiilisten polttoaineiden päästöoikeus kaikille.** v0.3 laski päästöoikeuden vain P6:n ostokaasulle. v0.4:ssä ostettu fossiilinen kaasu (P4, P6, P6c, P7, P7s) ja kevyt polttoöljy (varakattilat, P6o) maksavat päästöoikeuden (`natural_gas_co2_t_per_mwh`, `lfo_co2_t_per_mwh`). Oma PtX-metaani ja puu eivät maksa. v0.3:n vinouma suosi varakattiloita ja P4:ää.
2. **Öljyn vero.** `lfo_eur_mwh_*` sisältää lämmityksen valmisteverot. Sähköntuotantoon käytetystä öljystä vero vähennetään (`lfo_heat_tax_eur_mwh`).
3. **SMR:n pääoma variantin mukaan.**
   - SMR-150: alaraja 3 × `smr_series_capex_eur` (low), yläraja `smr_foak_capex_eur` (high) + `smr_series_capex_eur` (high).
   - SMR-50: alaraja `smr_series_capex_eur` (low), yläraja `smr_foak_capex_eur` (high) / 2.
   - HaaS-hinta (P3, P5, P7s) on pääoman annuiteetti tuotettua MWh:ta kohden plus `smr_om_eur_mwh` samassa kulmassa. P2:n (oma) käyttökulu lasketaan koko käytettävissä olevalle energialle, koska kulu on pääosin kiinteä.
4. **P1b ja P1c annuiteetti** lasketaan `chp_lifetime_y`:llä (H 25 v). P1b:n kiinteät käyttökulut puuttuvat ja kirjataan puuttuviksi.
5. **Moottorien sähköajon kustannukset.** Sähköajon polttoaine, päästöoikeus ja muuttuva käyttö kohdistetaan menetelmässä A lämmölle sähkön hyvityksen kanssa. Menetelmässä B ne kohdistetaan lämmölle vain verkkoon menneeltä lämmön osuudelta. Hukattu lämpö ei kanna lämmön kustannusta.
6. **PtX:n ajotunnit** valitaan kahdessa vaiheessa: ensin ajo ilman PtX-lämpöä, josta saadaan moottorien polttoaine. Sitten elektrolyysille valitaan halvimmat tunnit, joilla oma metaani kattaa polttoaineen kapasiteetin rajoissa. Lopuksi ajetaan uudelleen PtX-lämmön kanssa. Toisen ajon muutos moottorien polttoaineessa ei palaa ensimmäiseen vaiheeseen, ja tämä kirjataan rajaukseksi.

## 10. Rekisterilisäykset (29)

`ke_heat_purchase_{winter,shoulder,summer}_eur_mwh` (O) · `steady_heat_cost_claim_eur_mwh` (A) · `steady_kuopio_plant_capex_eur` (A) · `smr_om_eur_mwh` (H) · `hp2_replacement_chp_capex_eur` (A) · `dea_wood_chp_large_capex_eur_per_mwe` (A) · `biomass_hob_{capex,fom,vom,eff}` (A) · `p1c_hob_mwth` (H) · `woodchip_eur_mwh_2021` (O) · `woodchip_stress_eur_mwh` (H) · `capacity_mechanism_co2_limit_g_kwh` (O) · `engine_third_party_capacity_payment_eur_kw_y` (?) · `haapaniemi_log_yard_mwh` (H) · `haapaniemi_chipping_mw` (?) · `lfo_heat_tax_eur_mwh` (O) · `lfo_co2_t_per_mwh`, `natural_gas_co2_t_per_mwh` (A) · `ely_low_grade_heat_per_el`, `methanation_heat_per_el`, `ptx_low_grade_source_c`, `dh_supply_return_{winter,summer}_c`, `heat_exchanger_approach_c`, `chp_lifetime_y` (H). Lähteet ovat kunkin rekisteririvin `source`-kentässä.
