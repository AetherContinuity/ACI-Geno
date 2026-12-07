# K-PÄÄTÖS — poikkeama 5: arvausskenaario kahdelle puuttuvalle hinnalle

**7.12.2026** · kirjattu ennen ajoa · koskee [poikkeaman 2](K-PAATOS-poikkeama-2.md) puuttuvien hintojen sääntöä ja [poikkeaman 3](K-PAATOS-poikkeama-3.md) P1a:ta

Hypoteeseja H1–H4, niiden kumoamisehtoja ja lukittuja ratkaisuja ei muuteta. Puuttuva hinta pysyy lukitussa laskennassa `?`:nä ja raportoidaan osasummana tai tasapainopisteenä. Tämä poikkeama lisää erillisen **arvausskenaarion**, joka raportoidaan lukittujen tulosten rinnalla ja merkitään arvaukseksi.

## 1. Syy

Puolessa maailmantiloista (VolagHy rakentuu) lämmön hinnan vertailu jää osasummaksi, koska VolagHyn lämmön hinta puuttuu. P1a:n (HP2:n jatko) hintaa ei ole lainkaan. Molemmat luvut ovat sopimus- tai yhtiötietoa, jota julkisista lähteistä ei saa. Ilman arvausta malli ei kerro, kumpaan suuntaan nämä puolet tiloista kallistuvat.

## 2. Arvaukset (rekisterissä luokka H)

| Parametri | Perusarvo | Väli | Peruste |
|---|---|---|---|
| `volaghy_heat_price_guess_eur_mwh` | 15 €/MWh | 5–25 | Kuopion Energian verkko ulottuu Sorsasaloon, joten ostajia on käytännössä yksi. Myyjän vaihtoehto on jäähdyttää lämpö pois, mikä maksaa vähän. Yläraja on Kuopion Energian alle 1 MW:n ostohinnaston keskiarvo tasaisella profiililla (24,6 €/MWh). Suuri toimittaja saa tätä vähemmän. |
| `hp2_life_extension_capex_eur` | 50 M€ | 30–80 | Rajattu käyttöiän jatko on 15–40 % uuden vastaavan CHP:n hinnasta. Uuden hinta on DEA:n mukaan 182 M€ (2020 hinnoin) ja Lindholmin mukaan yli 200 M€. |
| `hp2_life_extension_years` | 10 v | — | Jatko 2035 → 2045. |
| `hp2_fixed_om_eur_y` | ? | — | Ei julkista tietoa. Puuttuu P1a:sta edelleen, mikä suosii P1a:ta. |

## 2b. Lisäykset samaan arvausskenaarioon (7.12.2026 klo 19.40, ennen ajoa)

| Parametri | Arvo | Peruste |
|---|---|---|
| `cal30_unit_mwth`, `cal30_kuopio_modules` | 30 MWth, 3 kpl (S) | Calogena CAL-30 on toinen toimittajaehdokas, ja se esiteltiin Kuopion Energian yleisötilaisuudessa 5.10.2026. Hintaa ei ole julkaistu (`cal30_capex_eur` = ?), joten Calogenaa ei ajeta omana strategianaan. |
| `smr_om_two_supplier_high_eur_mwh` | 35 €/MWh (H) | Jos toimittajia on kaksi, Fortumin yksinoikeus ei määrää hintaa. Herkkyys: SMR-strategiat lasketaan myös käyttökulun ylärajalla 35 eikä 50 €/MWh. |
| `heat_demand_erosion_share` | 10 % (0–20 %) (H) | Taloyhtiöt siirtyvät maalämpöön, mukaan lukien kaupungin oma Niiralan Kulma. Kysyntä ja huippukysyntä skaalataan alaspäin. |

| `heat_demand_climate_energy_share` | 10 % (H) | Ilmaston lämpeneminen vähentää vuosienergiaa mutta ei kylmimmän jakson huippua. Tuntikysyntä muunnetaan muotoon h' = h − k·(H − h), jossa H on huippu. Huippu säilyy, ja vuosienergia laskee 10 %. |

**Polttamisesta luopumisen hinta.** Kuopion Energia pyrkii eroon polttavasta tekniikasta. Raportoidaan kussakin tilassa ja kulmassa:

- erotus M1(P2-150 tai P3-150, halvempi) − min(M1(P0), M1(P1a, arvaus), M1(P1c))
- kunkin strategian polttamalla tuotetun lämmön osuus (CHP, hakekattila, varakattilat ja moottorit).

## 3. Laskenta

- **VolagHy-tilat:** VolagHystä verkkoon menevä lämpö hinnoitellaan kulmittain: halvassa kulmassa 5 €/MWh, kalliissa 25 €/MWh. Perusarvo 15 €/MWh raportoidaan erikseen.
- **P1a:** pääoman annuiteetti lasketaan 10 vuodelle kulmittain: 30 M€ halvassa ja 80 M€ kalliissa kulmassa.
- **Mustakorven lämmön hinta** pysyy avoimena, joten Mustakorpi-tilat jäävät osasummiksi myös arvausskenaariossa.
- **Kysynnän muutokset:** maalämpö 0 %, 10 % ja 20 % (energia ja huippu laskevat samassa suhteessa) sekä ilmasto 10 % (energia laskee, huippu säilyy). Muut arvaukset pidetään perusarvoissa.
- **H2 ja H4** arvioidaan arvausskenaariossa samalla välisäännöllä kuin lukitut tulokset. Tulos raportoidaan erikseen otsikolla "arvausskenaario", eikä se korvaa lukittua ratkaisua.

## 4. Mitä tämä ei muuta

Lukitut ratkaisut, v0.4:n mittari 1 ja v0.5:n mittari 2 pysyvät sellaisinaan. Jos arvausskenaario kääntää jonkin johtopäätöksen, se raportoidaan arvausriippuvaisena, ja käännön aiheuttava arvaus nimetään.
