# K-TALVI v0.2 — tulokset (ei tuontirajaa)

**7.12.2026** · ennakkokirjaus [v0.2](../K-TALVI-ennakkokirjaus-v0.2.md) · S2-ajaja Actions-ajossa 47807725374 · yhteisvarastomalli `k_talvi/pool.py` · [JSON](tulokset/k-talvi-v0.2.json)

Havaittu tuontijakso 17.1.2026 alkaen 753 h, ei tuontirajaa eikä hintalattiaa. Fingridin pulatila (DS 336) oli koko jakson 0. Kuopion nettotuonti jaksolla ilman Satamaa 55 071 MWh. Hinta oli vähintään 100 €/MWh (S2:n moottoreiden aktivointihinta) 608 tunnissa 753:sta.

## Hypoteesit

**T3 kumoutuu.** S2-ajajalla (SG, 50 GWh, ei täydennystä) moottorit tuottivat jaksolla:

| Ohjaus | Moottorisähkö MWh | Varasto jakson alussa |
|---|---|---|
| hinta | 10 034 | 15,0 GWh |
| varanto | 3 304 | 26,6 GWh |
| ennakoiva | 3 304 | 41,6 GWh |
| vaje | 0 | 50,0 GWh |

Suhde varanto / hinta = 0,33 (kumoamisraja < 1,5). Varanto-ohjaus säästää polttoaineen, mutta ei käytä sitä: ilman tuontirajaa S2:ssa ei synny hätätilaa, ja varanto-ohjaus pitää 50 %:n tavoitteen koskemattomana. Vajeohjaus ei käynnistä moottoreita lainkaan, koska vajetta ei ole.

**T4 ratkaisematon.** Varanto-ohjauksella moottorit eivät käy 80 %:a jakson tunneista millään haetulla omalla kapasiteetilla (enintään 1 TWh) eivätkä DF-moottoreilla 10 GWh:n öljyllä. Syy on sama kuin T3:ssa: varantotavoitteen yläpuolinen osuus on jakson alussa vain 3 % kapasiteetista, ja hintaportti sallii enintään 608 tuntia (81 %).

## Yhteisvarasto (hintaohjaus, 50 GWh oma CH₄)

| Moottori | LNG-rekkoja / vrk | Öljy | Moottorisähkö MWh | Käyntitunnit | Tuonnin vähennys |
|---|---|---|---|---|---|
| SG | 0 | – | 10 478 | 95 | 19 % |
| SG | 3 | – | 23 184 | 608 | 42 % |
| DF | 0 | 10 GWh | 14 519 | 118 | 26 % |
| DF | 3 | 10 GWh | 26 701 | 608 | 48 % |

Ikkunamalli tuottaa S2-ajajan tapauksille 10 478 / 3 748 MWh (S2: 10 034 / 3 304), ero 4–13 %, koska moottorien minimikuormaa ja käynnistysrajoja ei mallinneta.

## Havainnot

1. **Ilman keinotekoista rajaa jakso ei ollut varmuustilanne vaan hintatilanne.** Pulatilaa ei ollut, ja Satama toimii hintaohjattuna tuottajana.
2. **Varantosääntö ja hätätila on suunniteltava yhdessä.** S2:n varanto-ohjaus vapauttaa varaston vain hätätilassa. Jos hätätilan laukaisija on tuontiraja, jota ei ole, varasto ei koskaan palvele. Tarvitaan todellinen laukaisija (esim. Fingridin pulatila tai hintaraja), muuten 50 % varastosta on kuollutta pääomaa.
3. **Ostotäydennys ratkaisee keston, öljy lyhyet huiput.** Kolme LNG-rekkaa vuorokaudessa (0,84 GWh/vrk) pitää moottorit käynnissä kaikki 608 tuntia osateholla; 10 GWh öljyä lisää noin 30 täyden tehon tuntia.
4. **Suurin tuontitunti jäi kattamatta.** Jakson suurin tuonti (105 MW) osui yöhön 2.2.2026 klo 02 Suomen aikaa, jolloin hinta oli 94 €/MWh, alle aktivointihinnan. Tuontihuippu ei laske missään yhdistelmässä.
5. **Öljy on käytetty loppuun kaikissa DF-tapauksissa**, eli varakattiloille ei jää niiden omaa varastoa, jos sama öljy on molempien käytössä.

## Rajaukset

Ikkunamalli ei ole S2:n tuntimalli (ei minimikuormaa, ei käynnistysrajoja, lämpöä ei mallinneta). Oma CH₄ on hinnoittelematon (PtX-kustannus on K-PÄÄTÖKSESSÄ). LNG-rekan koko, DF-hyötysuhteet ja öljyvaraston koko ovat hypoteeseja. Kysyntä ja sähkönkulutuksen +25 % S2:n mukaan.
