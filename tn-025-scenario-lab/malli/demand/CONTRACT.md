# Kysyntämoduuli — DeepSeek / rajapinta v0.1

**Rakentaja:** DeepSeek  
**Arkkitehti:** ChatGPT  
**Tarkastaja:** Claude  
**Riippuvuudet:** vain TN-025:n ydintyypit ja Pythonin standardikirjasto  
**Lähdevertailu:** S1-tuntitasemalli v0.2, `malli/s1_tase.py` funktiot `kalibroi` ja `kalibroi_peruskuorma`.

## 1. Tehtävä ja rajaus

Moduuli muodostaa Kuopion kaukolämmön kysynnän ja Kuopion nykyisen sähkökuorman tuntiprofiilit ulkolämpötilasta. Se kalibroi profiilit annettuun vuosienergiaan.

Moduuli ei:
- laske lämmöntuotantoa, lämpöpumppuja tai lämpötaseita;
- laske hankkeiden uusia sähkökuormia;
- ennusta sähkön hintaa tai tuotantoa;
- täytä puuttuvia lämpötiloja automaattisesti;
- muuta vuosienergian tavoitetta jälkikäteen toteutuneeksi mittaustiedoksi.

Tämä on v0.2:n menetelmän eriytetty toteutus, ei uusi kysyntämalli.

## 2. Kalibroinnin määritelmät

Lämpötilan tasapainolämpötila on v0.2:n mukaisesti **17,0 °C**. Jokaiselle aikavälille:

`x_t = max(0, 17.0 - T_t)`

Aikavälin kesto `h_t` annetaan tunteina. Vuosienergia annetaan MWh:na. Kalibrointisarjan tulee kattaa kokonainen kalibrointivuosi ilman aukkoja.

### 2.1 Kaukolämpö

Annetut lähtöarvot:
- vuosienergia: **1 015,6 GWh = 1 015 600 MWh**;
- lämpökuorman pohjakuorma: **35 MWth**;
- tasapainolämpötila: **17,0 °C**.

Kalibrointikerroin:

`k_heat = (1 015 600 - 35 × Σh_t) / Σ(x_t × h_t)`

Tuntiprofiili:

`Q_heat,t = 35 + k_heat × x_t` MWth.

Tällä tavalla pohjakuorma pysyy 35 MWth:ssa ja lämpötilariippuva osa ratkaistaan vuosienergian erotuksesta. Kerroin riippuu kalibrointivuoden lämpötilasarjasta; sitä ei saa kovakoodata.

### 2.2 Kuopion nykyinen sähkökuorma

Annetut lähtöarvot:
- vuosienergia: **606,7 GWh = 606 700 MWh**;
- lämpötilasta riippuva osuus vuosienergiasta: **30 %**;
- lämpötilasta riippumaton osuus: **70 %**;
- tasapainolämpötila: **17,0 °C**.

Lämpötilasta riippumaton vakioteho:

`P_base = 0.70 × 606 700 / Σh_t` MW.

Lämpötilakerroin:

`k_elec = 0.30 × 606 700 / Σ(x_t × h_t)` MW/°C.

Tuntiprofiili:

`P_elec,t = P_base + k_elec × x_t` MW.

30 % tarkoittaa osuutta vuosienergiasta, ei 30 %:n lisäystä jokaisen tunnin kuormaan. Vakioteho ja lämpötilakomponentti summautuvat täsmälleen 606,7 GWh:iin kalibrointivuonna.

## 3. Syöte

Rajapinnan tulee vastaanottaa järjestetty sarja aikavälejä, joissa on vähintään:
- `TimeStep.start_utc`: aikavälin alku UTC-aikavyöhykkeellä;
- `TimeStep.duration_h`: aikavälin kesto tunteina;
- `temperature_c`: ulkolämpötila °C.

Kysyntämoduuli ei tarvitse sähkön hintaa. Se ei saa lukea hintaa tai tehdä hintaperusteista kuormanhallintaa.

V0.1:n kalibrointi tehdään tuntisarjalla. Jos syöte on 15 minuutin sarja, se muunnetaan tuntikeskiarvoksi ennen kysyntämoduulia samalla tavalla kuin v0.2:ssa. Aggregointi ei kuulu tähän moduuliin.

Kalibrointisyötteen pitää:
- sisältää yksi kokonainen vuosi (8 760 tai 8 784 tuntia);
- olla aikaleimoiltaan jatkuva ja päällekkäisyyksitön;
- sisältää vain äärellisiä lämpötila-arvoja;
- käyttää positiivista aikavälin kestoa;
- sisältää vähintään yksi positiivinen lämmitystarvetta kuvaava astetunti.

Puuttuva lämpötila tai aikaleima-aukko aiheuttaa selkeän virheen. Ei nollatäyttöä, interpolointia eikä hiljaista rivien pudottamista. Mahdollinen imputointi tehdään erillisessä, lähteistetyssä esikäsittelyssä.

## 4. Funktiot

Toteutuspolku: `malli/demand/temperature_demand.py`.

Pakolliset julkiset funktiot:

- `calibrate_demand(steps, temperatures_c, heat_annual_mwh=1_015_600.0, heat_base_mw=35.0, electricity_annual_mwh=606_700.0, electricity_temperature_share=0.30, balance_temperature_c=17.0) -> DemandCalibration`
  - tarkistaa sarjan;
  - ratkaisee lämpö- ja sähkökuorman kertoimet;
  - palauttaa kertoimet ja kalibrointiyhteenvedon.
- `calculate_demand(steps, temperatures_c, calibration) -> list[DemandPoint]`
  - muodostaa jokaiselle aikavälille lämpö- ja sähkötehon;
  - ei muuta syötettä eikä kalibrointia.
- `calibrate_and_calculate(steps, temperatures_c, ...) -> tuple[DemandCalibration, list[DemandPoint]]`
  - mukavuusfunktio, joka kutsuu kahta edellistä funktiota.

`DemandCalibration` sisältää vähintään:
- tasapainolämpötilan °C;
- lämpökuorman pohjakuorman MWth ja kertoimen MWth/°C;
- sähkökuorman vakiotehon MW ja kertoimen MW/°C;
- kalibrointivuoden tunnit;
- lämpö- ja sähköenergian tavoitearvot MWh;
- astetuntien summan °C·h;
- lähtöarvojen tilaluokan/provenienssin tai viitteen yhteiseen parametrirekisteriin.

`DemandPoint` sisältää vähintään:
- `TimeStep`;
- `heat_demand_mwth`;
- `electricity_demand_mw`.

Haluttaessa tulokseen saa lisätä aikavälin energiat MWh/MWhth, jotka lasketaan teho × kesto. Tehoa ja energiaa ei saa nimetä samalla kentällä.

## 5. Käyttöjärjestys

1. Aikasarjan lähde ja aikavyöhyke tarkistetaan.
2. Mahdollinen 15 minuutin → tunnin aggregointi tehdään ennen moduulia.
3. Tarkistetaan vuoden kattavuus, jatkuvuus, lämpötilojen täydellisyys ja kestot.
4. Lasketaan astetuntien summa.
5. Kalibroidaan kaukolämpökuorman kerroin.
6. Kalibroidaan sähkökuorman vakio-osa ja lämpötilakerroin.
7. Muodostetaan tuntikohtaiset kysyntäprofiilit.
8. Tarkistetaan, että vuosienergiat täsmäävät tavoitearvoihin toleranssilla 1e-6 MWh tai dokumentoidulla numeerisella toleranssilla.
9. Palautetaan kertoimet, tuntiprofiilit ja diagnostiikka.

Lämpömoduuli käyttää tämän moduulin palauttamaa kaukolämmön kysyntää. Sähkömoduuli käyttää nykyisen sähkökuorman profiilia. Kysyntämoduuli ei kutsu kumpaakaan.

## 6. Testitapaukset ja odotusarvot

Kaikki seuraavat ovat synteettisiä yksikkötestejä. Niiden tarkoitus on todistaa kaavat, ei väittää Kuopion todellista tuntiprofiilia.

### D-01: käsin laskettava yhteinen kalibrointiesimerkki

Syöte: neljä yhden tunnin aikaväliä, lämpötilat `[17, 7, -3, 27] °C`. Tällöin `x=[0,10,20,0]` ja astetuntien summa on 30 °C·h.

Testissä käytetään pienennettyjä vuosienergioita:
- lämpö 1 000 MWh, pohjakuorma 35 MW;
- sähkö 600 MWh, lämpötilariippuva osuus 30 %.

Odotusarvot:
- lämpökerroin `(1000 - 35×4)/30 = 28.6666666667 MWth/°C`;
- lämpötehot `[35, 321.6666666667, 608.3333333333, 35] MWth`;
- lämpöenergia yhteensä 1 000 MWh;
- sähkön vakioteho `0.70×600/4 = 105 MW`;
- sähkökerroin `0.30×600/30 = 6 MW/°C`;
- sähkötehot `[105,165,225,105] MW`;
- sähköenergia yhteensä 600 MWh.

### D-02: ei lämmitystarvetta

Kaikkien tuntien lämpötila on 17 °C tai korkeampi. Jos lämpötilariippuvainen vuosienergia on positiivinen, kalibroinnin on epäonnistuttava selkeällä virheellä: kerrointa ei voi ratkaista nollasta astetuntisummasta.

### D-03: energian säilyminen

Kokonaisen kalibrointivuoden tuotetun lämpöenergian on oltava 1 015 600 MWh ja sähköenergian 606 700 MWh annetulla lähtöarvolla. Testi tarkistaa summat, ei yksittäistä huipputuntia.

### D-04: 30 % on vuosienergian osuus

Sähkön lämpötilariippuvaisen komponentin aikavälienergioiden summan on oltava 182 010 MWh ja vakiokomponentin 424 690 MWh, kun vuosienergia on 606 700 MWh.

### D-05: pohjakuorma

Lämpökuorman on oltava täsmälleen 35 MWth jokaisella tunnilla, jonka lämpötila on vähintään 17 °C.

### D-06: aikavälin kesto

Sama teho 0,25 tunnin ja yhden tunnin aikavälillä tuottaa vastaavasti neljäsosan ja täyden energian. Kalibroinnin vuosienergia lasketaan aina teho × kesto -summana.

### D-07: puuttuva tai virheellinen syöte

Puuttuva lämpötila, NaN/ääretön arvo, negatiivinen kesto, duplikaattiaikaleima tai aikaleima-aukko aiheuttaa virheen. Moduuli ei saa muuttaa puuttuvaa arvoa nollaksi.

### D-08: determinismi

Sama syöte ja samat kalibrointiparametrit tuottavat samat kertoimet ja profiilit.

## 7. Ei kuulu moduuliin

- Lämpötilan lähdevalidointi suhteessa FMI:n asemaan (aineiston provenienssi säilytetään syötteen mukana).
- Puuttuvien havaintojen imputointi.
- Sähkökuorman erottelu kotitalouksiin, teollisuuteen tai uusiin hankkeisiin.
- Lämpökuorman jako tuotantolaitoksille.
- Sääennusteet ja tulevien vuosien skenaariot.

## 8. Provenienssi ja raportointi

Lähtöarvot 1 015,6 GWh, 35 MW, 606,7 GWh, 30 % ja 17 °C on raportoitava parametreina, ei koodiin piilotettuina vakioina. Jokaisen ajon yhteydessä tulostetaan:
- käytetty lämpötilasarja ja aikaväli;
- puuttuvien tuntien määrä (tässä moduulissa nolla tai ajo keskeytyy);
- kalibrointikertoimet;
- vuosienergian tavoite ja toteutunut laskennallinen summa;
- oletusten luokat ja lähdeviitteet.

Moduuli ei saa väittää profiilia mitatuksi kuormaksi. Se on lämpötilasta kalibroitu profiili, jonka vuosienergia on sidottu annettuun lähtöarvoon.
