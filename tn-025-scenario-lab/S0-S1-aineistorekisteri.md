# TN-025 — S0–S1 lähtöaineistorekisteri

**Tila:** kehitysluonnos 0.1  
**Päiväys:** 2026-12-02  
**Haara:** `s0-tarkistus`  
**Tarkoitus:** kirjata, mitä S0–S1-vertailun aikasarjoista on julkisesti saatavilla, mitä ne mittaavat ja mitä ei voi päätellä niiden perusteella.

## 1. Johtopäätös aineistohausta

Julkinen aineisto riittää Suomen sähköjärjestelmän ulkoisten olosuhteiden kuvaamiseen varsin hyvin. Fingrid julkaisee tuotantoa, kulutusta, rajasiirtoja ja pohjois–etelä-siirtoa 15 minuutin tai sitä tiheämmällä resoluutiolla. Sääaineistoa saa Ilmatieteen laitoksen avoimesta rajapinnasta. Sähkön markkinahinnat saa Nord Poolin/ENTSO-E:n aineistoista.

Sen sijaan julkisista lähteistä ei löytynyt Kuopion Energian Haapaniemen tuntikohtaista tuotantoa, Kuopion kaukolämmön tuntikuormaa, sähkökattilan käyttöprofiilia eikä lämpöakun lataus-/purkutietoja. Yhtiön julkiset tunnusluvut ja Energiateollisuuden kaukolämpötilastot ovat vuositasoisia tai alueellisia koonteja. Ne eivät korvaa tuntiaineistoa.

Tästä seuraa tärkeä rajaus: E0–E3:n sää- ja sähkömarkkinatilanteet voidaan rakentaa julkisista aikasarjoista, mutta Kuopion paikallisen lämpöjärjestelmän numeerinen simulointi edellyttää toimijalta saatavia käyttöaineistoja tai erikseen merkittyä mallinnettua lämpökuormaa.

## 2. Julkiset aikasarjat — ensisijainen lähde

| Aineisto | Lähde / tunniste | Resoluutio | Käyttö TN-025:ssa | Rajoite |
|---|---|---:|---|---|
| Suomen sähkönkulutus | Fingrid dataset 124 | 15 min | E0–E3:n valtakunnallinen sähkökuorma | Kulutus lasketaan tuotanto + tuonti − vienti; osa tuotannosta arvioidaan |
| Suomen sähköntuotanto | Fingrid dataset 74 | 15 min | Tuotantotilanne ja vähätuulisten jaksojen konteksti | Pieni osa mittaamattomasta tuotannosta arvioidaan |
| Suomen sähkönkulutus, reaaliaikainen | Fingrid dataset 193 | 3 min | Lyhyen aikavälin tarkistus | Ei ensisijainen historiallisten 15 min sarjojen rinnalla |
| FI–SE1 kaupallinen siirto | Fingrid dataset 31 | 15 min | Pohjois-Ruotsin rajasiirto; tuonnin/viennin ja kapasiteettitilanteen tarkastelu | Kaupallinen virta, ei sama asia kuin mitattu fyysinen virta |
| FI–EE kaupallinen siirto | Fingrid dataset 140 | 15 min | Viron rajasiirto | Kaupallinen virta |
| Suomen pohjois–etelä-leikkaus P1 | Fingrid dataset 30 | 1 min | Suomen sisäisen siirtotilanteen konteksti | Ei Kuopion paikallinen liittymä- tai siirtoraja |
| Suomen alueellinen sää | Ilmatieteen laitoksen avoin data | havaintoasemasta riippuva | E1:n kylmäjaksojen ja E3:n kesäolosuhteiden valinta | Asema ja havaintojen edustavuus on dokumentoitava |
| FI-vuorokausimarkkinan hinta | Nord Pool / ENTSO-E | 15 min 1.10.2025 alkaen; aiemmin 60 min | E0/E3:n hintatilanne, jouston taloudellinen konteksti | Markkinahinta ei ole paikallinen siirtohinta eikä yksittäisen toimijan toteutunut sähkönhankintahinta |

### 2.1 Fingridin aineistojen tulkintasäännöt

- Fingridin dataset 124 on 15 minuutin sähkönkulutusarvio; kulutus määritellään tuotannon ja rajasiirtojen perusteella.
- Dataset 74 kuvaa Suomen sähköntuotantoa. Mittaamattoman tuotannon pieni osuus arvioidaan.
- Dataset 31:n FI–SE1- ja dataset 140:n FI–EE-arvot ovat kaupallisia siirtoja. Niitä ei pidä nimetä fyysisiksi mittausvirroiksi.
- Dataset 30 kuvaa P1-leikkauksen pohjois–etelä-virtaa. Se on hyödyllinen valtakunnallisen siirtotilanteen taustamuuttuja, ei Kuopion alueen vapaa siirtokapasiteetti.
- Fingridin data haetaan ACI:n välityspalvelimen kautta (`aci-fingrid-proxy`), jossa avain on palvelimen salaisuutena; avainta ei tarvita eikä tallenneta tähän repoon. Välityspalvelin palauttaa enintään 400 riviä kutsua kohden, joten pitkät jaksot haetaan aikaviipaleina; monivuotiset historiat ladataan CSV:nä data.fingrid.fi:stä. DS 105 (spot-hinta) palauttaa nollia: hinnat haetaan `aci-entsoe-proxy`:n kautta (`/day-ahead-price?bzn=FI`). Aineistoissa on CC BY -lisenssi; lähde ja lisenssi säilytetään jatkojalostetussa aineistossa.
- DS 201 (kaukolämmön yhteistuotanto, koko Suomi, 3 min) antaa kansallisen CHP-ajoprofiilin, jota voi käyttää Kuopion profiilin muodon [A]-arvioon, kun paikallista sarjaa ei ole.
- Valmiit ACI-analyysit: SM-020 kattaa 14 400 h (1.1.2025–23.8.2026, Fingrid DS 124/74/75/60/89/180/187/194/30/142 ja ENTSO-E-hinnat FI/SE1/SE3/EE) ja tunnistaa pisimmän tuontijakson 17.1.–17.2.2026; SP-001 mittaa tuulettomien pakkasjaksojen kestot. E1-jakso valitaan näistä, ei hakemalla samaa dataa uudelleen.
- Sisäinen laskenta tehdään UTC-aikaleimoilla. Käyttötilanteet esitetään lisäksi Suomen paikallisajassa (Europe/Helsinki), jotta talvi-/kesäajan siirtymät eivät aiheuta kaksoistunteja tai aukkoja.

## 3. Sääaineisto ja käyttötilanteiden valinta

Ilmatieteen laitoksen avoimen datan rajapinnasta haetaan vähintään:
- ulkolämpötila (tunti- tai tiheämpi havainto);
- tuulen nopeus ja suunta;
- mahdollisuuksien mukaan pilvisyys/säteily E3:n kesätilanteen taustaksi.

Kuopion alueen asema valitaan havaintojen jatkuvuuden ja sijainnin perusteella. Aseman nimi, koordinaatit, havaintojen kattavuus ja mahdolliset aukot kirjataan aineiston metatietoihin.

E1 ei ole mielivaltaisesti nimetty kylmä viikko. Se valitaan historiallisesta aineistosta yhdistämällä kylmyys ja vähäinen Suomen tuulituotanto. E2 valitaan ajanjaksosta, jossa rajasiirto tai markkinatilanne osoittaa tuonnin rajoittuneen; synteettinen tuontikatko pidetään erillisenä stressitestinä. E3 valitaan ajanjaksosta, jossa Suomen sähköntuotanto on suuri suhteessa kulutukseen ja sähkön hinta matala, mutta paikallinen kaukolämmön kysyntä on pieni.

Käyttötilanteiden valinta dokumentoidaan ennen S0/S1-laskentaa. Valintaa ei tehdä jälkikäteen sen perusteella, kumpi järjestelmä näyttää paremmalta.

## 4. Kaukolämpö ja paikallinen sähkö — aineistoaukko

### 4.1 Julkisesti saatavilla

- Kuopion Energian tunnuslukusivu ilmoittaa vuodelle 2025 sähkön tuotannon 140 GWh, tukkumyynnin 160 GWh, kaukolämmön tuotannon 920 GWh ja myynnin 860 GWh.
- Energiateollisuus julkaisee vuosittain yritys- ja paikkakuntakohtaisia kaukolämmön tuotanto-, käyttö-, kapasiteetti- ja polttoainetietoja. Vuoden 2025 alueellinen Excel on julkaistu.
- Kuopion Energian vuosikertomukset ja vastuullisuusraportit sisältävät vuosienergioita, investointeja ja laitostietoja.

Nämä ovat hyödyllisiä vuositasoisen S0-taseen tarkistukseen, mutta eivät anna tuntikohtaista lämpökuormaa tai yksikkökohtaista ajotapaa.

### 4.2 Ei löytynyt julkisena tuntiaineistona

Seuraavia tietoja ei löytynyt tämän aineistohaun perusteella julkisesta koneluettavasta lähteestä:

1. Haapaniemi 2:n ja 3:n tuntikohtainen lämpö- ja sähköntuotanto;
2. kattiloiden polttoaineiden tunti- tai päiväkohtainen käyttö;
3. kaukolämpöverkon tuntikohtainen kuorma ja menolämpötila;
4. sähkökattilan tuntikohtainen kulutus ja lämpötuotto;
5. lämpöakun energiasisältö, lataus-/purkuteho ja käyttöhistoria;
6. Iloharjun, Niiralan ja muiden varalämpökeskusten käyttöjaksot;
7. Kuopion alueen sähköverkon tuntikohtainen kokonaiskuorma sekä suurten liittymien vapaa kapasiteetti.

“Ei löytynyt julkisena” ei tarkoita, ettei aineistoa olisi olemassa. Se tarkoittaa, että aineisto on mallinnettava erikseen.

## 5. Puuttuvat paikalliset aikasarjat

**Tietopyyntöjä ei lähetetä** (ACI:n linja). Alla olevat sarjat puuttuvat julkisesta aineistosta. Ne korvataan mallilla ja julkisista lähteistä johdetulla arviolla, ja korvaus merkitään luokalla A tai ?. Jos yhtiö julkaisee aineistoa itse, se otetaan käyttöön.

| Aikasarja | Aikaväli / resoluutio | Yksikkö | Miksi tarvitaan |
|---|---|---|---|
| Kaukolämmön verkkoon toimitettu kokonaislämpö | 1 vuosi, 1 h tai 15 min | MW tai MWh/jakso | Kuorman muoto ja huiput |
| Haapaniemi 2/3 lämpöteho | sama | MWth | Laitoskohtainen ajotapa |
| Haapaniemi 2/3 sähköteho | sama | MWe | CHP:n sähkö–lämpö-sidonnaisuus |
| Sähkökattilan ottoteho ja lämpötuotto | sama | MWe / MWth | Sähkön ja lämmön kytkentä |
| Lämpöakun varaustila, lataus ja purku | sama | MWh / MW | Käytettävissä oleva jousto |
| Varalämpökeskusten käyttö | sama | MWth ja polttoaine | Huippu- ja häiriötilanteiden kattaminen |
| Polttoaineiden kulutus ja varastot | päivä tai tunti, saatavuuden mukaan | MWh, t, m³ | Polttoaineen kesto ja toimitusriippuvuus |
| Kaukolämmön meno- ja paluulämpötila | sama | °C | Hukkalämmön liitettävyyden tekninen raja |

Jos aineistoa julkaistaan, siitä tarvitaan metatiedot: mittauspisteen määritelmä, brutto/netto, aikaleiman aikavyöhyke, arvioidut/korjatut arvot, puuttuvat jaksot ja mittausmuutokset. Asiakaskohtaisia henkilötietoja tai käyttöpaikkatietoja ei tarvita.

## 6. Paikallisen sähköverkon puuttuvat tiedot

S1:n 750 MW:n nimelliskuorman vaikutuksen arviointiin puuttuu julkisesta aineistosta (ei pyydetä; arvioidaan Kuopion Sähköverkon julkaisemista vuosiluvuista ja Fingridin liittymäaineistosta):
- Kuopion alueen kokonaiskuorman tuntisarja tai riittävän karkea alueellinen aggregaatti;
- suurjänniteverkon ja sähköasemien kuormitus-/kapasiteettirajat;
- suunnitellun Mustakorven liittymän tekninen tarkastelupiste ja liittymäkapasiteetti;
- tiedossa olevat verkkovahvistukset ja aikataulut;
- käyttövarmuus- ja N-1-rajoitteet soveltuvalla tasolla.

Tarkkoja verkon turvallisuuteen liittyviä yksityiskohtia ei tarvita julkiseen raporttiin. Riittää, että toimija antaa aggregoidut rajat ja ilmoittaa, mitä voidaan julkaista.

## 7. Ensimmäisen aineistokeruun työjärjestys

| Vaihe | Toimi | Tuotos |
|---|---|---|
| A | Hanki Fingridin datasetit 124, 74, 31, 140 ja 30 vähintään vuosilta 2024–2026 | Suomen sähköjärjestelmän yhteinen 15 min aikasarja |
| B | Hanki Ilmatieteen laitoksen Kuopion sääsarja samalta ajalta | Lämpötila- ja tuuliprofiili |
| C | Hanki FI-vuorokausimarkkinan hintasarja | Hintaprofiili ja E3:n valintaperuste |
| D | Valitse E1, E2 ja E3 ennalta määritellyillä kriteereillä | Dokumentoidut 168 h jaksot |
| E | Mallinna Kuopion kaukolämpökuorma ulkolämpötilasta, vuosienergiasta ja 300 MW:n huipusta [A] | Paikallisen S0-taseen arviopohja |
| F | Yhdistä sarjat samaan aikaleimaan ja tarkista puuttuvat jaksot | Aineistoversio 0.1 |

## 8. Aineiston hyväksymiskriteerit

- [ ] Lähde, aineiston tunniste, latauspäivä ja lisenssi kirjattu.
- [ ] Aikaleimat normalisoitu UTC:hen; paikallisaika säilytetään esitystä varten.
- [ ] Yksiköt ja mittaustavan merkitys tarkistettu.
- [ ] Teho (MW) ja energia (MWh) erotettu.
- [ ] Mitattu, laskettu, arvioitu ja ennustettu arvo erotettu.
- [ ] Aukot, korjaukset ja aggregointitavat kirjattu.
- [ ] Kaupallinen rajavirta ja fyysinen rajavirta erotettu.
- [ ] Valtakunnallinen sähködataa ei esitetä Kuopion paikallisena kapasiteettina.
- [ ] Vuosittaiset kaukolämpötilastot eivät korvaa tuntikohtaista lämpökuormaa.
- [ ] E1–E3-jaksot valittu ennen S0/S1-vertailutulosten tarkastelua.

## 9. Lähteet

1. Fingrid, dataset 124 — [Sähkönkulutus Suomessa](https://data.fingrid.fi/datasets/124).
2. Fingrid, dataset 74 — [Sähköntuotanto Suomessa](https://data.fingrid.fi/en/datasets/74).
3. Fingrid, dataset 193 — [Sähkönkulutus Suomessa, reaaliaikainen](https://data.fingrid.fi/en/datasets/193).
4. Fingrid, dataset 31 — [Kaupallinen siirto FI–SE1](https://data.fingrid.fi/en/datasets/31).
5. Fingrid, dataset 140 — [Kaupallinen siirto FI–EE](https://data.fingrid.fi/en/datasets/140).
6. Fingrid, dataset 30 — [Pohjois–etelä-leikkauksen P1 virta](https://data.fingrid.fi/en/datasets/30).
7. Fingrid — [Avoimen datan API-ohjeet](https://data.fingrid.fi/en/instructions).
8. Ilmatieteen laitos — [Avoin data](https://www.ilmatieteenlaitos.fi/avoin-data).
9. Energiateollisuus — [Kaukolämpötilasto ja alueelliset aineistot](https://energia.fi/tilastot/kaukolampotilasto/).
10. Kuopion Energia — [Tunnusluvut](https://www.kuopionenergia.fi/yritys/yritystiedot/tunnusluvut/).
11. Nord Pool — [Day-ahead market data](https://www.nordpoolgroup.com/en/services/power-market-data-services/day-ahead-market-data/).
12. ENTSO-E — [Transparency Platform](https://transparency.entsoe.eu/).

## 10. Seuraava konkreettinen toimi

Ensimmäiseksi valitaan E1–E3-jaksot SM-020:n ja SP-001:n valmiista tuloksista ja täydennetään ne säädatalla. Paikallinen lämpökuorma mallinnetaan ulkolämpötilasta, vuoden 2024 vuosienergiasta (1 015,6 GWh) ja 300 MW:n huipusta; muoto voidaan tarkistaa DS 201:n kansallisesta CHP-profiilista. Tulos on [A]-tasoinen, ja se merkitään sellaiseksi.

Paikallinen lämpö- ja liittymävaikutus jää tällöin arvioksi eikä laskelmaksi. Ero kirjataan tuloksiin.

## Täydennys 21.12.2026: lämpöakku ja verkon vesitilavuus

| Suure | Arvo | Lähde | Taso |
|---|---|---|---|
| Kaukolämpöakun tilavuus | 15 000 m³ (keskimäärin noin 13 500 m³ 75–98-asteista vettä) | Kuopion Energia 7/2019; Lämpö kiertoon -sivusto | yhtiö / toissijainen |
| Akun energia ja teho | 800 MWh, lataus ja purku 85 MW | Lämpö kiertoon -sivusto | toissijainen; ristiintarkastus alla |
| Verkon vesitilavuus | noin 15 000 m³ ("vastaa koko verkoston vesimäärää") | Yle 2018, Isover-referenssi, Lämpö kiertoon | toissijainen, pyöristetty |
| Akun tarkoitus | sähköntuotannon ajoitus kalleimmille tunneille, öljyn korvaus pakkashuipuissa, häiriövarmuus, suuren verkostovuodon varalta | Kuopion Energia 7/2019 ja tuotantosivu | yhtiö |
| Lämmön tuntihuippu 2020 | 264 MW, −12,5 °C | Kuopion Energia, vuosikertomus 2020 | yhtiö |

Ristiintarkastus: 15 000 m³ × 1,16 kWh/(m³·K) × ΔT = 800 MWh, kun ΔT ≈ 46 K. Tämä sopii 98 °C:n latauslämpötilaan ja noin 50 °C:n paluuveteen. 800 MWh / 85 MW ≈ 9,4 h.

Verkko varastona: 15 000 m³ × 1,16 kWh/(m³·K) × 10 K ≈ 170 MWh, kun menovettä nostetaan 10 astetta. Tämä on noin viidesosa akun energiasta, eikä se kaikki ole käytettävissä: menoveden nosto pienentää vastapaine-CHP:n sähkötehoa, ja putkiston rajat rajaavat nostoa.

S1-mallin varastoarvot 800 MWh / 85 MW vastaavat näitä lähteitä. Seisontahäviöt ja todellinen nettokapasiteetti ovat edelleen vahvistamatta.
