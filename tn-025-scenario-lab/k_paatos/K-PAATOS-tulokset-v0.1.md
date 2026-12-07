# K-PÄÄTÖS v0.1 — tulokset

**7.12.2026** · ennakkokirjaus [#50](../K-PAATOS-ennakkokirjaus-v0.1.md), [poikkeama 1](../K-PAATOS-poikkeama-1.md) · ajo `k_paatos/run_k_paatos.py` · parametrikuva SHA256 `0e85c01a…4f9a` ([tulokset JSON](tulokset/k-paatos-v0.1.json))

Seulontamalli rakennevuodelle 2036 (HP2 poistunut paitsi P1:ssä). 24 hanketilaa × 8 strategiaa × 2 säävuotta. Ei sähkön hintaa eikä muuttuvia kuluja, joten **mittari 1 on laskematta**; pääomaosa on mittarissa 4.

## Hypoteesit

| | Tulos | Ratkaisu |
|---|---|---|
| H1 optiokonflikti | konflikti 10/30 yhdistelmässä (33 %) | **kumoutuu** (raja oli > 50 %) |
| H2 ei dominoivaa | P1 paras mittarilla 2 kaikissa tiloissa, P5b paras mittarilla 4; mittarilla 3 kaikki tasan | **vahvistuu mittareilla 2–4**; mittari 1 laskematta |
| H3 kesäkuorman kilpailu | 150 MWth SMR + VolagHy: kesä–elokuussa 73 % SMR:n lämmöstä jää ottamatta SMR:n etusijalla, 99,9 % VolagHyn etusijalla | **vahvistuu** |
| H4 riskinjako | SMR-tiloissa P5a:n ostovelvoitteen alaraja 225–1 080 M€, P5b:n 0 | **vahvistuu mittarilla 4**; mittari 1 laskematta |

**H1:n raja.** Konflikti syntyy, jos HP2:n poistumisvuosi (2035) miinus modernisoinnin läpimenoaika on aikaisempi kuin SMR:n rakentamislupavuosi. Esimerkiksi jos lupa tulee 2030, konflikti syntyy vasta yli 5 vuoden läpimenoajalla; jos 2033, jo yli 2 vuodella. Tarkistettava toimittajalta: HP2:n modernisoinnin läpimenoaika.

## Havainnot, jotka eivät olleet hypoteeseja

1. **150 MWth SMR tuottaa enemmän lämpöä kuin Kuopio käyttää.** Kolme moduulia × 400 GWh = 1,2 TWh, kun mallin vuosikysyntä on 1,016 TWh. Verkko ottaa SMR:n lämmöstä vuodessa:

   | Moduuleja | SMR etusijalla | VolagHy etusijalla |
   |---|---|---|
   | 1 (50 MW) | 93 % | 57 % |
   | 2 (100 MW) | 78 % | 44 % |
   | 3 (150 MW) | 67 % | 33 % |

   Take-or-pay-sopimuksessa (P3, P5a) kaupunki maksaa koko tuotannosta. Hyödynnetyn lämmön todellinen hinta on siis 1,1–3,1-kertainen sopimushintaan nähden.

2. **SMR:n myöhästyminen tarkoittaa öljykattiloita.** Ilman VolagHyta ja Mustakorpea, jos SMR ei ole käytössä 2036 (myöhässä tai ei lainkaan), P2:n lämmöstä 110 GWh/v (11 %) jää varakattiloiden varaan; valtaosa niistä on öljykattiloita, joiden polttoainevarastoja ei tunneta. P4/P6: 46 GWh/v. P1: 0,2 GWh/v.

3. **N-1 ilman varakattiloita erottelee strategiat**, ennakkokirjattu N-1 (varakattilat mukana) ei. Esimerkki ilman hankkeita, SMR:ttä: P1 110 GWh, P4/P6 252 GWh, P2/P3/P5 548 GWh. Kaikkien strategioiden huoltovarmuus nojaa 362 MW:n kattilaluetteloon, jonka toimitusvarmuutta ei ole tarkistettu.

4. **Lämpö keskittyy Kallaveden pohjaan** (poikkeama 1). Jos SMR on Sorsasalossa ja VolagHy toteutuu, 96 % kaupungin lämmöstä kulkee Sorsasalon–Haapaniemen järvenpohjakäytävän kautta; pelkällä VolagHylla 54 %.

5. **Haapaniemen CO₂ katoaa kesällä** (poikkeama 1). Jos VolagHy toteutuu, HP3 polttaa kesä–elokuussa 46 tuntia 2 208:sta, joten P4:n halvan kesäsähkön PtX jää ilman Haapaniemen savukaasuja. Ilman VolagHyta HP3 käy koko kesän.

6. **Talven tuontihuippu määräytyy hankkeista, ei strategiasta.** Mustakorpi ja VolagHy yhdessä nostavat kylmimmän viikon tuontihuippua noin 700–750 MW. Strategioiden ero on 70–113 MW (P1 vs. P2). P4:n ja P6:n moottorit laskevat huippua vain noin 8 MW, koska malli ajaa ne ikkunan alusta ja 15 GWh:n polttoaine on käytetty ennen huipputuntia; polttoainetta säästävä ajotapa on seuraavan version asia.

## Mittari 4 (M€)

| | Pääoma | Ostovelvoitteen NA, alaraja | Puuttuu |
|---|---|---|---|
| P1 | ? | – | modernisointi; tasapainopiste P2:ta vastaan 200–360 M€ |
| P2 | 200–360 (FOAK) | – | laajuus varmentamatta |
| P3, P5a | 0 | 225–1 080 | käyttö, polttoaine, kate |
| P4 | ≥ 33–83 (moottorit) | – | elektrolyysi, metanointi, CO₂-talteenotto, varasto |
| P4b | ≥ 33–83 | – | metanolisäiliö, metanolin hinta |
| P5b | 0 | 0 | varakapasiteetti oletettu olemassa olevaksi |
| P6 | ≥ 33–83 | – | varasto |

HaaS-hinnan alaraja (myyjän pääomakustannus, 5 %, 40 v): FOAK 29–52 €/MWh, sarjamoduuli 11–22 €/MWh.

## Rajaukset

Kysyntä on mallinnettu 2024-kalibroinnista, ja sen huippu 375 MW ylittää Haapaniemen ilmoitetun 300 MW:n huipputehon; huipputunnit ovat siis todennäköisesti yliarvioituja. Lämmön ajojärjestys on kiinteä ansiojärjestys, ei markkinaohjaus. VolagHyn lämpö on tasainen 73 MW ilman tuntiprofiilia. Lämpövarasto ja verkostopuskuri puuttuvat. Hankkeiden sähkökuormat ovat nimellisiä. Talvi 2025–26 kattaa vain loka–huhtikuun, joten H3 ja vuositason luvut ovat vain 2024-säällä. HP3:n jatkuminen kaikissa strategioissa on oletus.

## Mitä tarvitaan mittariin 1

Sähkön tuntihinta rakennevuodelle (ei ennustetta, vaan historialliset sarjat skenaarioina), polttoaineiden ja päästöoikeuden hinnat, sekä P4:n, P4b:n ja P6:n puuttuvat pääomat. Ilman näitä H2 ja H4 jäävät mittarin 1 osalta auki.
