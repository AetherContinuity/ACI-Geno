# TN-025 Modular Core — rajapintasopimus v0.1

**Tila:** kehityssopimus, ei vielä hyväksytty mallifysiikka  
**Pohja:** S1-tuntitasemalli v0.2, PR #16 (säilytetään muuttumattomana vertailupohjana)  
**Tavoite:** moduulit voidaan toteuttaa erikseen ja yhdistää ilman yksikkö-, aika- tai provenienssivirheitä.

## 1. Sitovat periaatteet

1. Kaikki laskenta tehdään aikaväleittäin. Oletusresoluutio on yksi tunti; rajapinta sallii muun positiivisen keston.
2. Teho ja energia ovat eri suureita: MW kuvaa tehoa, MWh aikavälin energiaa. Lämpöteho merkitään MWth, sähköteho MWe silloin kun erottelu on tarpeen.
3. Jokaisella suureella on yksikkö ja provenienssi. Oletusta ei saa muuttaa havainnoksi pelkällä siirrolla moduulista toiseen.
4. Puuttuva arvo ei ole nolla. Puuttuvat ja epävarmat syötteet esitetään eksplisiittisesti.
5. Moduulit ovat deterministisiä: sama syöte ja sama konfiguraatio tuottavat saman tuloksen. Satunnaisuutta ei käytetä perusmallissa.
6. Lämpö- ja sähköjärjestelmä ratkaistaan saman tuntiaskeleen sisällä. Lämpöpumppu kuluttaa sähköä vain toteutuneelle lämpöteholle; hylätty tai käyttämättä jäänyt lämpö ei aiheuta lämpöpumpun sähkönkulutusta.
7. CHP:n lämpö ja sähkö ovat saman ajotilan yhteistuloksia. Niitä ei saa optimoida toisistaan riippumatta.
8. Vuosienergia ei todista tuntitehoa, käytettävyyttä eikä huipputehon riittävyyttä.

## 2. Aika ja yksiköt

- Aikaleima on UTC, aikavälin alkuhetki.
- Aikavälin kesto ilmoitetaan tunteina (duration_h).
- Teho × kesto = energia: MWh = MW × duration_h.
- Sähkö: MW, MWh, €/MWh.
- Lämpö: MWth, MWhth.
- Polttoaine: MWh_LHV ja tarvittaessa t. Lämpöarvon lähde ja oletus kirjataan.
- CO₂: tCO₂ tai tCO₂/h; samaa fyysistä CO₂-virtaa ei saa kirjata kahteen käyttöön.
- COP on dimensioton. Lämpöpumpun sähköteho = tuotettu lämpöteho / COP.
- Lämpöenergian tuotanto ja vastaanotto ovat eri virtoja. Verkon kapasiteetti, lämpötilataso ja vastaanottajan kysyntä rajaavat toimitusta.

## 3. Provenienssi ja tilaluokat

Tilaluokat säilytetään nykyisen rekisterin mukaisina:

| Luokka | Merkitys |
|---|---|
| O | havaittu / toteutunut |
| P | päätetty tai luvitettu; tarkenna aina |
| S | suunnitelma tai hankkeen ilmoittama arvo |
| A | mallinnusoletus |
| H | hypoteesi / vaihtoehtoinen skenaario |
| ? | tuntematon tai lähteistämätön |

Jokaisen parametrin provenienssi sisältää vähintään luokan ja kuvauksen. Kun tieto perustuu ulkoiseen lähteeseen, mukaan lisätään lähde-URL ja paikannin (sivu, kohta, taulukko tai tiedostopolku). Arvoon liittyvä epävarmuus kirjataan erikseen. P ei automaattisesti tarkoita toteutunutta eikä sitovaa käyttörajaa.

## 4. Yhteiset tietorakenteet

Python-toteutus on malli/core/types.py:

- Provenance: luokka, kuvaus, lähde ja paikannin.
- ParameterValue: numeerinen arvo, yksikkö ja provenienssi.
- TimeStep: UTC-alku ja kesto.
- HourlyInput: sää, hinta ja skenaarion ulkoiset rajoitteet yhdelle aikavälille.
- Demand: sähkö- ja lämpökysyntä erillisinä suureina.
- HeatOffer: lähteen käytettävissä oleva lämpöteho sekä sen vaatima sähköteho ja mahdolliset yhteistuotantotiedot.
- HeatDispatch: toteutunut lämpöteho lähteittäin, hylätty lämpö ja lämpöpumppujen sähköteho.
- PowerLedger: sähköntuotanto, kysyntä, tuonti/vienti ja tasapainottamaton netto.
- FuelState: varasto, toimitukset ja kulutus polttoaine-energiana.
- HourResult: yhden aikavälin yhdistetty tulos sekä tarkistettavat tasejäännökset.

Rakenteet ovat tietokantariippumattomia ja käyttävät vain Pythonin standardikirjastoa.

## 5. Moduulien vastuut ja rajapinnat

| Moduuli | Vastuu | Ei saa tehdä |
|---|---|---|
| core | tyypit, aika, provenienssi, yksikkökonventiot | järjestelmän optimointia |
| demand | kysynnän muodostus ja kalibrointi | tuotannon tai tuonnin lisäämistä |
| heat | lämpölähteiden tarjoukset ja lämpöpumppujen toteutunut käyttö | sähkötaseen ratkaisemista erillisenä |
| power | sähköntuotannon ja -kulutuksen kirjanpito | lämpövirtojen muuttamista |
| fuel | polttoainevarasto, toimitukset, kulutus | tuotannon käynnistämistä omalla päätöksellä |
| dispatch | lähteiden käyttöjärjestys ja rajoitteet | lähteiden teknisten ominaisuuksien keksimistä |
| runner | tuntiaskeleen orkestrointi ja tulosten kokoaminen | piilossa olevia oletuksia |
| scenarios | S0/S1-konfiguraatiot ja ulkoiset olosuhteet | laskentakoodin haarautumista skenaariokohtaisiksi kopioiksi |

Moduulit tarjoavat puhtaita funktioita: syötteet annetaan eksplisiittisesti, tilamuutokset palautetaan tuloksina. Globaalia muuttuvaa tilaa ei käytetä.

## 6. Yhden tunnin laskentajärjestys

1. Muodosta kyseisen tunnin sähkö- ja lämpökysyntä.
2. Muodosta lähteiden tarjoukset käytettävyyden, polttoaineen ja teknisten rajojen perusteella.
3. Dispatch valitsee lämmön toimituksen kysyntään asti; lämpöpumppu saa tuottaa vain jäljellä olevaan vastaanottokykyyn.
4. CHP:n valittu käyttö tuottaa samanaikaisesti lämpö- ja sähkötehon.
5. Päivitä polttoainevarasto toteutuneen polttoaineenkulutuksen ja toimitusten mukaan.
6. Laske sähkötehon tase: peruskuorma + hankkeet + lämpöpumput + sähkökattila vastaan CHP + VE2 + muu tuotanto + tuonti.
7. Laske lämpötase, hylätty lämpö, vajaus ja tasejäännökset.
8. Tallenna tulos ja provenienssiviitteet.

Lämpö- ja sähködispatch voivat vaatia iterointia, jos lämpöpumput ja CHP vaikuttavat toistensa valintaan. Iteroinnin pysäytysehto ja prioriteettisäännöt on määriteltävä näkyvästi; piilotettua tasapainotusta ei sallita.

## 7. Taseiden hyväksymisehdot

Jokaiselle aikavälille:

- Lämpö: kysyntä = toimitettu lämpö + lämpövaje. Hylätty lämpö raportoidaan erikseen eikä sitä lasketa toimitukseksi.
- Sähkö: kysyntä = tuotanto + tuonti − vienti + ratkaisematon vajaus (valitun merkkikonvention mukaan).
- Polttoaine: loppuvarasto = alkuvarasto + toimitukset − kulutus; varasto ei voi olla negatiivinen.
- Lämpöpumppu: sähköteho = toteutunut lämpöpumppulämpöteho / COP.
- CHP: sähkö- ja lämpötuotos vastaavat samaa käyttötilaa ja hyötysuhde-/tehorajoja.
- Tasejäännösten toleranssit määritellään testeissä; niitä ei saa piilottaa pyöristyksellä.

## 8. Ensimmäiset rajapintatestit

1. Hylättyä datakeskuslämpöä ei siirretä lämpöpumpun tuotannoksi eikä sen perusteella synny sähkönkulutusta.
2. Jos lämpöpumpun lämmölle ei ole kysyntää tai vastaanottokapasiteettia, lämpöpumpun sähköteho on nolla.
3. Jos lämpöpumppu tuottaa 50 MWth COP-arvolla 3, sähköteho on 16,666… MWe yhden tunnin aikana.
4. CHP:n 50 MWth lämpö ja 10 MWe sähkö kirjautuvat samaan tuntiin yhtenä käyttötilana.
5. Polttoainevaraston täydennys ja kulutus eivät tuota negatiivista varastoa.
6. Puuttuva syöte ei muutu automaattisesti nollaksi.
7. Teho ja energia pysyvät oikein eri aikavälin kestoilla.
8. Sama syöte tuottaa saman tuloksen.

## 9. Rajaus v0.1

Tämä sopimus ei vielä määritä kaikkia teknisiä laitekäyriä, lämpötilariippuvaisia COP-käyriä, CHP:n osakuormahyötysuhteita, sähkön tuontirajoitteita eikä taloudellista optimointia. Ne lisätään vasta lähteistettyinä parametreina tai selvästi merkittyinä oletuksina.

S1 v0.2:n nykyinen tulos säilytetään vertailuaineistona. Modulaarinen toteutus ei peri sen tunnettuja virheitä vain siksi, että ne ovat lähtömallissa.
