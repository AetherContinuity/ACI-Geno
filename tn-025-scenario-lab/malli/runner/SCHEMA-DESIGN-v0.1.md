# Runnerin tietomallin rajaus — suunnittelumuistio v0.1

**Tila:** suunnitteluehdotus, ei toteutettu eikä validoitu  
**Perusta:** `runner/CONTRACT.md` v0.2 §6; nykyinen `core/types.py`, `demand/temperature_demand.py` ja `fuel/CONTRACT.md`  
**Rajaus:** pienin tietomallilaajennus, jolla TN-025:n vaihtoehtoja voidaan vertailla saman toimitusvelvoitteen alla. Ei vielä dispatch-algoritmia eikä kustannusmallia.

## 1. Katselmoinnin havainto

Nykyisessä rungossa on jo kaksi käyttökelpoista perustaa:

- `TimeStep` vaatii aikavyöhykkeellisen UTC-alkuajan ja positiivisen, äärellisen keston.
- `DemandPoint` ja `HourlyInput` kuljettavat tuntikohtaisia tehoja; kysyntämoduuli tarkastaa sarjan aukot ja päällekkäisyydet.

Niitä ei pidä korvata uudella aikajärjestelmällä. Nykyinen `TimeStep` riittää aikavälin esittämiseen, kun sarjatason validointi varmistaa jatkuvuuden ja kun jokaisen tuloksen energia lasketaan tehon ja keston tulona.

Sen sijaan nykyinen `Provenance` ei yksin ratkaise §6.2:n vaatimusta. Sen luokat `O/P/S/A/H/?` ovat olemassa olevaa luokittelua. Niitä ei pidä nimetä uudelleen tai tulkita automaattisesti vastaamaan käsitteitä observed/derived/estimated/assumed/planned/unknown. Lähteen luotettavuus, arvon muodostamistapa ja resurssin käyttötila ovat eri ulottuvuuksia.

## 2. Suunnitteluperiaate: kolme erillistä ulottuvuutta

Jokaisen malliin syötetyn resurssiarvon tulee erottaa:

1. **Arvon lähde ja perustelu:** nykyinen `core.Provenance` säilytetään yhteensopivuuden vuoksi.
2. **Arvon episteminen tila:** uusi rajattu luokitus `observed | derived | estimated | assumed | unknown`.
3. **Resurssin elinkaaritila:** erillinen luokitus `operational | planned | retired | unavailable | unknown`.

Näin esimerkiksi suunniteltu 200 MW:n yksikkö ei muutu käyttökelpoiseksi kapasiteetiksi sillä perusteella, että sen nimellisteho tunnetaan. Samoin tunnettu nimellisteho ja tuntematon tuntikäytettävyys voidaan esittää yhtä aikaa.

## 3. Ehdotetut tietotyypit

Toteutetaan ensin vain seuraavat tyypit. Nimet ovat ehdotuksia, eivät vielä lukittuja julkisia rajapintoja.

### 3.1 `EvidenceStatus`

Arvot:

- `observed`: suoraan lähteestä havaittu tai mitattu;
- `derived`: havaituista arvoista laskettu;
- `estimated`: kalibroitu tai muulla menetelmällä arvioitu;
- `assumed`: analyysia varten asetettu oletus;
- `unknown`: arvoa ei tunneta tai näyttö ei riitä.

`planned` ei kuulu tähän luokkaan: se kuvaa resurssin elinkaaritilaa, ei tiedon muodostamistapaa.

### 3.2 `ResourceStatus`

Arvot:

- `operational`
- `planned`
- `retired`
- `unavailable`
- `unknown`

Tämä estää hankesuunnitelman, luvitetun kapasiteetin tai tulevaisuuden skenaarion käsittelyn nykyisenä tuotantona.

### 3.3 `Quantity`

Pienin eksplisiittinen suure:

- `value`: äärellinen numeerinen arvo;
- `unit`: suljetusta yksikköjoukosta valittu yksikkö;
- `evidence_status`: edellä määritelty tila;
- `provenance`: nykyinen `core.Provenance`;
- `source_id`: vapaaehtoinen viite aineistoon tai rekisteririviin.

Ensimmäisen vaiheen yksikköjoukko rajataan käyttötapauksen mukaan: `MW`, `MWth`, `MWh`, `MWhth`, `MW_LHV`, `MWh_LHV`, `EUR/MWh`, `h` ja `tCO2`. Yksiköitä ei muunnettaisi implisiittisesti. LHV- ja HHV-arvot eivät ole keskenään vaihdettavia.

Tuntematon arvo esitetään puuttuvana arvona ja tilana `unknown`; nolla on aina tunnettu numeerinen nolla. Näitä ei saa sekoittaa.

### 3.4 `ResourceAvailability`

Resurssin ja aikavälin käytettävyyskuvaus:

- `resource_id` ja `resource_status`;
- `nominal_power`: nimellisteho;
- `available_power`: käytettävissä oleva teho kyseisellä aikavälillä; tuntematon sallitaan;
- `available_energy`: käytettävissä oleva energia, jos resurssilla on energiavarasto tai rajallinen polttoaine;
- `minimum_power`, `response_time` ja `start_time`: vain jos lähdeaineisto tai skenaario antaa arvon;
- jokaisen arvon oma näyttötila ja provenienssi Quantity-olion kautta.

Keskeinen sääntö: `available_power=None` tarkoittaa tuntematonta. `available_power=0` tarkoittaa, että resurssi ei ole kyseisellä aikavälillä käytettävissä. Nimellistehoa ei kopioida käytettävissä olevaksi tehoksi oletusarvona.

### 3.5 `DeliveryObligation`

Vertailun yhteinen velvoite, joka ei kuulu yksittäisen vaihtoehdon konfiguraatioon:

- tarkastelujakso ja aikavälit;
- sähkökuorman toimituspiste ja vaadittu teho;
- mahdollinen lämpökuorman toimituspiste ja vaadittu lämpöteho;
- sallittu vaje tai keskeytys;
- vaadittu kesto;
- verkkokytketty/saarekeajo;
- polttoaineen toimitusskenaario.

Ensimmäisessä toteutuksessa velvoite voi viitata olemassa olevaan kysyntäsarjaan. Sitä ei kopioida jokaisen skenaarion sisälle.

## 4. Validointisäännöt

Ensimmäisen vaiheen validoinnin tulee hylätä ainakin:

- aikavälien aukot, päällekkäisyydet ja virheellinen UTC-aikaleima;
- äärettömät ja negatiiviset tehot, energiat tai kestot;
- yksikkö, joka ei vastaa kentän sallittua suuretta;
- tilanne, jossa `planned`-resurssi merkitään käytettävissä olevaksi operatiiviseksi kapasiteetiksi;
- tilanne, jossa tuntematon käytettävyys muunnetaan nimellistehoksi tai nollaksi;
- LHV/HHV-perusteen puuttuminen polttoaine-energiasta;
- aikavälienergia, joka ei vastaa tehoa × aikavälin kestoa.

Validointi ei saa täydentää puuttuvaa tietoa automaattisesti. Mahdollinen interpolointi on erillinen, aineistokohtainen muunnos, joka tuottaa uuden johdetun sarjan ja säilyttää alkuperäisen puuttuvuuden.

## 5. Mitä ei toteuteta tässä vaiheessa

Tähän tietomalliin ei vielä sisälly:

- sähköverkon rajasiirtojen tai flow-based-kapasiteetin laskentaa;
- CHP:n epälineaarista toimintakäyrää tai lämpö–sähkö-optimointia;
- polttoaineiden toimitusketjun optimointia;
- CO2-massataseen tai kustannusten laskentaa;
- vaihtoehtojen dispatch-järjestystä tai voittajan valintaa.

Nämä ovat seuraavia kerroksia. Niitä ei pidä kätkeä tietotyyppien oletusarvoihin.

## 6. Toteutusjärjestys ja hyväksymiskriteerit

1. Lisää uudet luokitukset ja `Quantity` erilliseen runnerin tai core-moduulin sopivaan paikkaan; älä muuta nykyisten `Provenance`-luokkien merkitystä.
2. Lisää `ResourceAvailability` ja sen validointi.
3. Lisää `DeliveryObligation` viittaamaan olemassa oleviin aikaleimattuihin kysyntäsarjoihin.
4. Kirjoita yksikkö-, puuttuva tieto-, UTC-jatkuvuus- ja suunniteltu/operatiivinen-erottelutestit.
5. Vasta tämän jälkeen kytke tyypit runnerin tuntiajoon.

Hyväksyntä edellyttää, että:
- nykyiset S1-testit pysyvät muuttumattomina ja läpäisevät;
- tuntematonta kapasiteettia ei voi käyttää dispatchissa ilman eksplisiittistä skenaario-oletusta;
- suunniteltu kapasiteetti pysyy erillään historiallisesta baselinesta;
- sama `DeliveryObligation` voidaan syöttää vähintään kahdelle vaihtoehdolle muuttumattomana;
- kaikki muunnetut tai johdetut arvot säilyttävät lähde- ja menetelmäjäljen.

## 7. Avoin arkkitehtuuripäätös

Ennen koodausta ratkaistaan yksi rajaus: sijoitetaanko yleiskäyttöiset `Quantity`, `EvidenceStatus` ja `ResourceAvailability` moduuliin `core`, vai pidetäänkö ne aluksi `runner`-moduulin sisäisinä tyyppeinä. Suositus on aloittaa `runner`-moduulista, jotta S1:n vakiintunutta ydintä ei laajenneta ennen kuin toinen käyttötapaus osoittaa yleiskäyttöisyyden tarpeen.
