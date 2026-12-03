# TN-025 S1 — Kuopion politiikka- ja talousskenaariot v0.1

**Päiväys:** 2026-12-03  
**Tila:** mallinnuskehikko; ei vielä kalibroituja kustannusajoja  
**Kohde:** Kuopion kaukolämmön tuntitason tuotanto- ja lämpötase  
**Liittyy:** [Kuopion sähkömarkkinakytkentä v0.1](S1-Kuopio-sahkomarkkinakytkenta-v0.1.md)

## 1. Tarkoitus ja rajaus

Tämä dokumentti tuo Kuopion S1-malliin EU- ja kansallisen energia- ja ilmastopolitiikan vaikutukset rajattuina ulkoisina skenaario-oletuksina. Tarkoitus ei ole mallintaa EU:n sääntelyä kokonaisuudessaan eikä rakentaa Nord Poolin tai Euroopan sähkömarkkinoiden simulointia.

Politiikka vaikuttaa malliin vain siltä osin kuin vaikutus voidaan kuvata Kuopion tuotantovalintoihin, kustannuksiin, käyttöehtoihin tai järjestelmän pitkän aikavälin rakennemuutokseen liittyvänä syötteenä.

Perusperiaate: **sääntelykehys, taloudellinen kannattavuus ja laitoksen tekninen kyky ovat eri asioita.**

## 2. Kolme erillistä vaikutuskanavaa

### 2.1 Sähkön markkina-arvo ja CHP:n sähköntuotannon kannattavuus

CHP-laitoksen sähköntuotannon taloudellista käyttöä arvioidaan tuntikohtaisesti tai riittävän lyhyissä jaksoissa. Tarvittavia ulkoisia syötteitä ovat:

- sähkön tuntihinta (€/MWh);
- CHP:n sähköntuotannon muuttuvat kustannukset;
- polttoaineen hinta ja kulutus;
- päästöoikeuden kustannus siltä osin kuin se kohdistuu laitoksen päästökaupan piiriin kuuluviin päästöihin;
- käynnistys-, alasajo- ja minimikuormakustannukset, jos luotettavat tiedot saadaan;
- mahdolliset sähköntuotannon muut tulot tai velvoitteet, jos ne voidaan lähteistää.

Sähköntuotannon marginaalinen kannattavuus ei yksin ratkaise lämmön tuotantoa. CHP voi olla sähköntuotannon näkökulmasta epäedullinen mutta edelleen tarpeellinen lämmönlähde. Vastaavasti sähköntuotanto voidaan jättää ajamatta tai turbiini poistaa käytöstä, vaikka lämpö tuotettaisiin erillisellä kattilalla.

Mallissa on siksi erotettava vähintään:
1. CHP:n sähköteho ja sähköntuotanto;
2. CHP:n lämpöteho ja lämmöntuotanto;
3. erillinen lämpökattilatuotanto;
4. sähkökattila ja lämpöpumput;
5. lämpövaraston lataus ja purkaus.

S1 ei saa tulkita CHP:n sähköntuotannon vähenemistä automaattisesti saman suuruiseksi lämpötuotannon menetykseksi.

### 2.2 Päästö-, polttoaine- ja käyttökustannukset

Kustannuskehikkoon kuuluvat erillisinä muuttujina:

- polttoaineiden hinnat ja saatavuus;
- EU:n päästökaupan (EU ETS) soveltuminen kyseiseen laitokseen ja päästövirtaan;
- päästöoikeuden skenaariahinta;
- kansalliset energia- ja polttoaineverot;
- biomassan ja muiden biogeenisten polttoaineiden kestävyys- ja päästölaskennan ehdot;
- huolto-, kunnossapito- ja investointikustannukset.

Päästöoikeuden hintaa ei saa kertoa mekaanisesti kaikilla polttoaineilla tai kaikilla päästöillä. Laitoksen kuuluminen päästökauppaan, polttoaineen luokittelu, sovellettavat laskentasäännöt ja mahdolliset maksuttoman jaon ehdot on tarkistettava erikseen.

RED III:n kestävyyskriteerit eivät ole yleinen biomassan käyttökielto. Ne voivat kuitenkin vaikuttaa siihen, mitä polttoainetta voidaan hyväksyä uusiutuvaksi tai miten sen käyttö lasketaan sääntelyn ja tukijärjestelmien kannalta.

### 2.3 Kaukolämmön tehokkuus- ja tuotantorakennekriteerit

Energiatehokkuusdirektiivin (EED, 2023/1791) 26 artikla määrittelee tehokkaan kaukolämmitys- ja kaukojäähdytysjärjestelmän kriteerit vaiheittain. Kriteerit liittyvät verkkoon toimitetun lämmön osuuksiin, eivät suoraan yksittäisen voimalaitoksen nimellistehoon.

Direktiivin tuotantomuotoihin perustuvan vaihtoehdon päävaiheet:

| Ajanjakso | Tehokkaan järjestelmän kriteerivaihtoehtoja |
|---|---|
| 31.12.2027 asti | vähintään 50 % uusiutuvaa energiaa, 50 % hukkalämpöä, 75 % yhteistuotantolämpöä tai 50 % näiden yhdistelmää |
| 1.1.2028 alkaen | vaihtoehdot tiukentuvat; mukana mm. 80 % tehokasta yhteistuotantolämpöä tai uusiutuvan energian ja hukkalämmön yhdistelmiä |
| 1.1.2035 alkaen | yhdistelmien ja uusiutuvan energian/hukkalämmön osuuksien vaatimukset kiristyvät edelleen |

Direktiivi sisältää myös vaihtoehtoisen kasvihuonekaasupäästöihin perustuvan kriteeripolun. Sen raja-arvot ja jäsenvaltion valitsema soveltamistapa on tarkistettava ennen kuin niitä käytetään Kuopion laskennassa.

Kriteerit eivät tarkoita yksinkertaista yleiskieltoa olemassa olevalle CHP:lle. Ne vaikuttavat siihen, millä ehdoilla kaukolämpöjärjestelmä luokitellaan tehokkaaksi ja millaisia suunnittelu-, uudistamis- ja raportointivelvoitteita sovelletaan.

Suomen energiatehokkuuslain 1.1.2026 voimaan tulleissa muutoksissa säädetään muun muassa tehokkaan kaukolämpöjärjestelmän kriteerien täyttämistä koskevasta suunnitelmasta. Yli 5 MW:n järjestelmien suunnitelmavelvoitteen ensimmäinen määräaika on laissa 30.9.2027 niille järjestelmille, jotka eivät täytä kriteerejä vuoden 2026 tietojen perusteella. Kuopion järjestelmän oikeudellinen soveltuminen ja täsmällinen velvoite on varmennettava toimivaltaisesta viranomaisohjeistuksesta; mallidokumentti ei tee oikeudellista tulkintaa.

## 3. EU-politiikan rooli mallissa

| Kehys | Mallinnuksellinen merkitys | Ei pidä tulkita |
|---|---|---|
| Fit for 55 | laaja ilmasto- ja energialainsäädännön kokonaisuus; taustalla päästöjen vähentämisen suunta | yksittäiseksi Kuopion käyttörajoitteeksi |
| REPowerEU | energian toimitusvarmuuden, tuontiriippuvuuden vähentämisen, uusiutuvan energian ja tehokkuuden poliittinen kehys | suoraksi laitoksen kustannusparametriksi |
| EU ETS | soveltuvien päästöjen kustannus, skenaariomuuttuja | kaikkien polttoaineiden yhtenäiseksi veroksi |
| RED III | uusiutuvan energian tavoitteet ja bioenergian kestävyyskriteerit | biomassan automaattiseksi käyttökieloksi |
| EED | energiatehokkuus ja kaukolämpöjärjestelmien tehokkuuskriteerien vaiheistus | vaatimukseksi, jonka perusteella CHP:n tekninen kapasiteetti katoaa |
| Suomen energiatehokkuuslaki | direktiivin kansallinen toimeenpano, järjestelmäkohtaiset velvoitteet ja määräajat | oletukseksi, että Kuopion kaikki oikeudelliset velvoitteet on jo tässä selvitetty |

Politiikkakehykset kirjataan lähteistettyinä reunaehtoina. Malliin viedään vain sellaiset numeeriset tai loogiset vaikutukset, joille on osoitettavissa soveltamisala, ajankohta ja laskentasääntö.

## 4. Skenaariomuuttujat

Kaikki alla olevat muuttujat ovat aluksi avoimia syötteitä. Arvoja ei täytetä ilman lähdettä tai selvästi merkittyä hypoteesia.

| Muuttuja | Yksikkö / muoto | Tila aloituksessa | Vaikutus |
|---|---|---|---|
| Sähkön tuntihinta | €/MWh | haetaan ulkoisesta aikasarjasta | sähkökattilan ja CHP-sähkön taloudellinen käyttö |
| CHP:n muuttuva kustannus | €/MWh sähkö tai lämpö, määriteltävä | ? | CHP:n dispatch-kynnys |
| Polttoainehinta | €/MWh polttoainetta | polttoainekohtainen ? | lämpö- ja sähköntuotannon kustannus |
| ETS-hinta | €/tCO₂ | skenaariomuuttuja | vain soveltuvat päästöt |
| Laitoksen ETS-soveltuminen | kyllä/ei/selvitettävä | laitoksittain ? | kustannuslaskennan oikeellisuus |
| Polttoaineen kestävyysluokka | lähde- ja polttoainekohtainen | ? | uusiutuvan osuuden laskenta |
| Huolto- ja kunnossapitokustannus | €/a tai €/MWh | ? | käyttö- ja investointipäätösten talous |
| EED-järjestelmäkriteerin tila | kriteeripolku + vuosi | selvitettävä | pitkän aikavälin tuotantorakenne |
| CHP:n sähköntuotannon käyttöpäätös | käytettävissä / ei käytettävissä / taloudellisesti pois | laitoskohtainen | sähkö- ja lämpötuotanto erotetaan |
| CHP:n lämpötuotannon käytettävyys | MWth ja saatavuus tunneittain | ? | lämpötase |
| Sähkökattilan käyttötila | tuotantovalmis; tuntikäyttö erillinen | luovutettu ja valmis tuotantoon käyttäjän vahvistuksen mukaan; käyttörajat täsmennettävä | sähköstä lämmöksi muunto |

## 5. Ensimmäiset falsifioitavat kokeet

### P1 — Sähkön hinta muuttaa CHP:n sähköntuotannon taloudellista käyttöä

**Hypoteesi:** sähkön markkinahinnan laskiessa CHP:n sähköntuotannon taloudellinen käyttö vähenee, jos muut kustannukset ja käyttöehdot pysyvät samoina.

**Falsifioija:** käytettävissä olevat laitoskohtaiset kustannus- ja käyttöehdot osoittavat, ettei valitulla hintavälillä sähköntuotannon marginaali muutu oletetulla tavalla.

**Raja:** tämä koe ei yksin kerro CHP:n lämmöntuotannon tarpeesta.

### P2 — CHP-sähkön poistuminen ei välttämättä poista CHP-lämpöä

**Hypoteesi:** sähköntuotannon taloudellinen alasajo ja lämmön toimitus voidaan mallintaa erillisinä tiloina.

**Falsifioija:** laitoskohtainen tekninen rakenne osoittaa, ettei kyseistä erottelua voida tehdä ilman olennaista lämpötehon tai käytettävyyden muutosta.

**Tarvittava näyttö:** turbiinin, kattilan, savukaasulämmöntalteenoton ja mahdollisten ohitusten tekninen kytkentä.

### P3 — EED:n vaiheistus vaikuttaa pitkän aikavälin tuotantorakenteeseen

**Hypoteesi:** järjestelmän tehokkuuskriteerien kiristyminen voi muuttaa uusiutuvan lämmön, hukkalämmön ja tehokkaan yhteistuotannon suhteellista asemaa investointi- ja uudistamistarkastelussa.

**Falsifioija:** Kuopion järjestelmän todennettu tuotantorakenne täyttää sovellettavat kriteerit ilman oletettua rakennemuutosta tai vaihtoehtoinen lain sallima kriteeripolku muuttaa johtopäätöksen.

**Raja:** sääntelykriteeri ei yksin ennusta laitoksen sulkemista.

### P4 — Sähkökattila voi olla halvan sähkön aikana kilpailukykyinen lämmönlähde

**Hypoteesi:** tuotantovalmis sähkökattila voidaan ajaa niillä tunneilla, joina sähkön kokonaishinta ja sähkökattilan muuttuva kustannus alittavat vaihtoehtoisen lämmöntuotannon kustannuksen ja käyttöehdot sallivat ajon.

**Falsifioija:** tuntihinta, siirtomaksut, verot, sähkökattilan käyttörajoitteet tai vaihtoehtoisen tuotannon kustannus estävät oletetun kilpailukyvyn.

**Raja:** 60 MW on nimellisteho. Tuotantovalmius ei yksin osoita, että koko teho olisi käytettävissä kaikilla tunneilla; tämä riippuu sähköliittymän ja käytön ehdoista.

### P5 — Korkea sähkön hinta ei automaattisesti tarkoita CHP:n täyttä käyttöä

**Hypoteesi:** korkea sähkön hinta lisää CHP:n taloudellista houkuttelevuutta vain, jos polttoaine, lämpökuorma, tekninen käytettävyys, käynnistysrajat ja muut ehdot sallivat käytön.

**Falsifioija:** mitattu tai lähteistetty käyttöhistoria osoittaa oletetun käyttörajoitteen puuttuvan ja sähköntuotannon seuraavan hintaa odotetusti.

## 6. Malliin vietävä laskentajärjestys

1. Aja nykyinen S1 lämpötase muuttamatta vuoden 2024 vertailua.
2. Lisää tuntikohtainen sähkön hinta ulkoisena sarjana.
3. Lisää sähkökattila 2026+ konfiguraatioon tuotantovalmiina, luovutettuna 60 MW:n yksikkönä. Mallinna erikseen tuntikohtainen käyttö sähkömarkkinahinnan, sähköliittymän tehorajan, ohjauksen ja mahdollisten käyttörajoitteiden perusteella.
4. Lisää CHP:n sähkö- ja lämpötuotannon erilliset käyttötilat vasta, kun laitoskohtainen tekninen rekisteri ja riittävä kustannusnäyttö ovat saatavilla.
5. Lisää polttoaine- ja ETS-kustannukset vain soveltuvuus- ja päästölaskennan tarkistamisen jälkeen.
6. Lisää EED/RED-politiikkaskenaariot erillisiksi vuosikohtaisiksi järjestelmäkriteereiksi; älä muuta niiden perusteella tuntitason teknistä kapasiteettia.
7. Vertaa tuloksia lämpötaseen, polttoainekulutuksen, sähkökattilan käytön, CHP:n sähköntuotannon ja kustannusten kautta.

Vuoden 2024 baseline säilytetään muuttumattomana. Vuoden 2026+ konfiguraatio on erillinen kokeellinen järjestelmätila.

## 7. Avoimet tiedot ennen numeerista talousajoa

- Kuopion CHP-yksiköiden nykyinen tekninen käyttötila ja erillisen sähkö- ja lämpötuotannon mahdollisuus.
- CHP-yksikkökohtaiset polttoaineenkulutus- ja hyötysuhdekäyrät.
- Polttoaineiden hankintahinnat, sopimusehdot ja saatavuus.
- Laitoskohtainen EU ETS -soveltuminen, päästökerroin ja todellinen kustannusten kohdistuminen.
- Käynnistys-, minimikuorma-, alasajo- ja kunnossapitokustannukset.
- Sähkökattilan luovutus- ja tuotantovalmius käsitellään lähtötietona; vielä tarkistettavat käyttöparametrit ovat sähköliittymän käytettävissä oleva teho, ohjaus-/käyttörajat sekä toteutunut tuntikohtainen käyttö ja mahdolliset huoltokatkot.
- Kuopion kaukolämpöjärjestelmän vuoden 2026 tuotanto-osuudet ja EED:n soveltuvan kriteeripolun mukainen laskenta.
- RED III:n mukaiset polttoainekohtaiset kestävyys- ja uusiutuvan energian laskentasäännöt.

Kun nämä tiedot puuttuvat, tulos raportoidaan herkkyysvälinä tai tuntemattomana. Niitä ei täytetä oletusarvoilla.

## 8. Lähteet ja säädösperusta

- [Energiatehokkuusdirektiivi (EU) 2023/1791, ajantasainen konsolidoitu teksti, artikla 26](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02023L1791-20260805).
- [Euroopan komissio: Energy Efficiency Directive](https://energy.ec.europa.eu/topics/energy-efficiency/energy-efficiency-targets-directive-and-rules/energy-efficiency-directive_en).
- [Finlex: Energiatehokkuuslaki 1429/2014, ajantasainen säädös](https://www.finlex.fi/fi/lainsaadanto/2014/1429). Huomioi 1.1.2026 voimaan tulleet muutokset, erityisesti tehokkaan kaukolämmityksen kriteerit ja suunnitelmavelvoite.
- [Euroopan komissio: Fit for 55](https://commission.europa.eu/topics/climate-action/delivering-european-green-deal/fit-55-delivering-proposals_en).
- [Euroopan komissio: EU Emissions Trading System](https://climate.ec.europa.eu/areas-action/carbon-markets/about-eu-ets_en).
- [EUR-Lex: REPowerEU Plan, COM(2022) 230](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52022DC0230).
- [Euroopan komissio: Renewable Energy Directive](https://energy.ec.europa.eu/topics/renewable-energy/renewable-energy-directive-targets-and-rules_en).

Lähteiden säädösversiot ja kansallinen toimeenpano on tarkistettava uudelleen ennen oikeudellisia johtopäätöksiä tai lopullista investointilaskentaa.

## 9. Rajauspäätös

Tämä kehikko ei väitä, että EU-sääntely yksin selittäisi kunnallisten energiayhtiöiden CHP-investointien tai sähköntuotannon vähenemisen. Taloudellinen päätös voi johtua samanaikaisesti sähkön markkina-arvosta, polttoaineesta, päästöistä, kunnossapidosta, korvaavista lämmönlähteistä, investointitarpeesta ja paikallisesta lämpökuormasta.

Mallin tehtävä on erottaa nämä vaikutukset ja testata niiden yhteisvaikutus Kuopion tuntitaseessa.
