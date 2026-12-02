# Lämpömoduuli — Kimi / rajapinta v0.1

**Rakentaja:** Kimi  
**Arkkitehti:** ChatGPT  
**Tarkastaja:** Claude  
**Riippuvuudet:** TN-025:n ydintyypit ja Pythonin standardikirjasto  
**Lähdevertailu:** S1-tuntitasemalli v0.2; erityisesti lämpölähteiden järjestys, hylätty lämpö ja lämpöpumppujen sähkönkulutus.

## 1. Tehtävä ja rajaus

Moduuli ratkaisee yhden aikavälin kaukolämmön toimituksen tarjottujen lämpölähteiden, kysynnän ja käyttöjärjestyksen perusteella. Se palauttaa toteutuneet lämpötehot lähteittäin, hylätyt lämpötehot, lämpövajeen sekä toteutuneen lämpöpumppujen sähkötehon.

Moduuli ei:
- muodosta ulkolämpötilasta kysyntäprofiilia (DeepSeekin kysyntämoduuli tekee sen);
- laske sähköjärjestelmän kokonaistasetta;
- päätä polttoainekuljetuksista tai LNG-varaston täydennyksistä;
- optimoi hintoja;
- muuta tarjottujen lähteiden teknisiä ominaisuuksia;
- oleta, että kaikki tarjolla oleva hukkalämpö voidaan ottaa vastaan.

## 2. Syötteet

Yhden aikavälin funktio saa:

1. `heat_demand_mwth`: kysynnän MWth, DeepSeekin kysyntämoduulin tuloksesta.
2. `offers`: lista `HeatOffer`-rakenteita:
   - `source`: yksilöllinen lähdetunniste;
   - `available_mwth`: lähteen suurin kyseisellä tunnilla toimitettavissa oleva lämpöteho MWth;
   - `provenance`: lähteen saatavuuden luokka ja lähde;
   - `electricity_mw_per_mwth`: kyseisen lähteen sähkötehon suhde toimitettuun lämpötehoon. Suora lämpölähde = 0. Lämpöpumpun tuotos = 1/COP;
   - `coupled_electricity_mw`: lähteen täyden tarjotun lämpötehon yhteydessä syntyvä sähköteho, esimerkiksi CHP:llä;
   - `fuel_mw_lhv`: täyden tarjotun lämpötehon yhteydessä käytettävä polttoaineteho.
3. `priority`: lähdetunnisteiden järjestetty lista. Se määrää dispatch-järjestyksen; mitään piilotettua automaattista järjestystä ei ole.
4. `duration_h`: aikavälin kesto, positiivinen tuntimäärä.

**Tärkeä rajapintatulkinta:** `available_mwth` tarkoittaa lämpöverkkoon tarjottavaa, toimituskelpoista lämpötehoa, ei datakeskuksen raakaa hukkalämpövirtaa. Lämpöpumpun lähdepuolen saatavuus, lämpötilataso ja lämmönsiirtimen rajat on muunnettava toimituskelpoiseksi lämpötehoksi ennen dispatchia. Jos tämä muunnos ei ole tiedossa, sitä ei saa olettaa yhtä suureksi kuin datakeskuksen sähkökuorma.

Lämpöpumpun `electricity_mw_per_mwth` perustuu sen todelliseen COP-oletukseen. COP:n on oltava positiivinen. Lämpöpumpputarjouksen sähköteho syntyy vain toimitetulle lämpöteholle.

## 3. Tulos

Pakollinen funktio:

`dispatch_heat(heat_demand_mwth, offers, priority, duration_h=1.0) -> HeatDispatch`

Palautettava `HeatDispatch` sisältää:
- `delivered_by_source_mwth`: toimitettu lämpöteho lähteittäin;
- `rejected_by_source_mwth`: tarjottu mutta käyttämättä jäänyt lämpöteho lähteittäin;
- `unmet_heat_mwth`: toimittamatta jäänyt lämpöteho;
- `heat_pump_electricity_mw`: vain toteutuneen lämpöpumppulämmön aiheuttama sähköteho.

Lämpö- ja polttoaine-energia voidaan laskea kertomalla toteutunut teho aikavälin kestolla. Moduuli ei muuta tehosuureita energiaksi ilman selvästi nimettyä MWh-kenttää.

CHP:n yhteistuotantosähkö ja polttoainekulutus johdetaan tuloksen jälkeen samasta toteutuneesta lämpötehosta. V0.1:n yksinkertaisessa lineaarisessa käyttötilassa:

`electricity_mw = coupled_electricity_mw × delivered_mwth / available_mwth`

`fuel_mw_lhv = offer.fuel_mw_lhv × delivered_mwth / available_mwth`

Nämä ovat vain rajapinnan lineaarisia suhteita. Jos CHP:n todellinen osakuormakäyrä, minimikuorma tai lämpö-/sähkötehon riippuvuus ei ole lineaarinen, tarvitaan erillinen lähdekohtainen käyttötilamalli ennen tämän oletuksen käyttöä.

## 4. Käyttöjärjestys

1. Kysyntämoduuli tuottaa tunnin `heat_demand_mwth`.
2. Lähdemoduulit muodostavat kyseisen tunnin toimituskelpoiset lämpötarjoukset ja niiden provenienssit.
3. Koordinaattori antaa tarjoukset ja eksplisiittisen prioriteettilistan lämpömoduulille.
4. Lämpömoduuli käy tarjoukset prioriteettijärjestyksessä ja ottaa kustakin enintään jäljellä olevan kysynnän.
5. Ylijäävä tarjottu lämpö kirjataan hylätyksi; sitä ei käsitellä toimitettuna.
6. Lämpöpumpun sähköteho lasketaan vain toimitetusta lämpöpumpputehosta.
7. Koordinaattori johtaa CHP:n yhteissähkön ja polttoaineen samasta toteutuneesta käyttötilasta ja siirtää sähkötehon sähkömoduulin taseeseen.
8. Tulos ja tasejäännökset tarkistetaan.

## 5. Testitapaukset ja odotusarvot

Kaikki testit ovat yhden tunnin synteettisiä tapauksia. Teho MW = saman tunnin energia MWh, mutta tuloskenttien yksiköt säilyvät silti tehoina.

### H-01: hukkalämpöä on tarjolla enemmän kuin kysyntää

Kysyntä 40 MWth. Datakeskuksen lämpöpumpputarjous 60 MWth, COP 3 eli sähköteho/tuotettu lämpöteho = 1/3.

Odotus:
- toimitettu lämpö 40 MWth;
- hylätty lämpö 20 MWth;
- lämpöpumpun sähköteho 13,333333 MW;
- hylätty 20 MWth ei aiheuta sähkötehoa.

### H-02: CHP ja lämpöpumppu samassa tunnissa

Kysyntä 100 MWth. Prioriteetti CHP ensin:
- CHP-tarjous 50 MWth, siihen liittyvä sähköteho 10 MW ja polttoaineteho 100 MW;
- lämpöpumpputarjous 60 MWth, sähköteho/tuotettu lämpöteho 1/3.

Odotus:
- CHP toimittaa 50 MWth;
- lämpöpumppu toimittaa 50 MWth;
- lämpöpumpun sähköteho 16,666667 MW;
- CHP:n yhteissähkö on 10 MW ja polttoaineteho 100 MW lineaarisen käyttötilaoletuksen mukaan;
- lämpöpumpun 10 MWth käyttämätön tarjous hylätään;
- lämpövaje 0 MWth.

### H-03: lämpöä ei tarvita

Kysyntä 0 MWth, tarjolla lämpöpumppulämpöä 60 MWth, suhde 1/3.

Odotus:
- toimitettu lämpö 0 MWth;
- hylätty lämpö 60 MWth;
- lämpöpumpun sähköteho 0 MW.

Tämä on suora regressiotesti v0.2:n tunnetulle virheelle.

### H-04: tarjonta ei riitä

Kysyntä 100 MWth, CHP tarjoaa 40 MWth ja lämpöpumppu 30 MWth.

Odotus:
- toimitettu lämpö yhteensä 70 MWth;
- lämpövaje 30 MWth;
- hylätty lämpö 0 MWth.

### H-05: prioriteetti määrää toimituksen

Kysyntä 50 MWth, kaksi lähdettä tarjoaa 40 MWth kumpikin. Prioriteettilista A ennen B.

Odotus:
- A toimittaa 40 MWth;
- B toimittaa 10 MWth;
- B:n hylätty lämpö 30 MWth.
- Prioriteetin kääntäminen vaihtaa lähdekohtaiset toimitukset mutta ei kokonaislämpöä.

### H-06: virheelliset syötteet

Negatiivinen kysyntä, negatiivinen tarjonta, duplikaattinen lähdetunniste, puuttuva prioriteettitunniste, negatiivinen sähkösuhde tai nollalla jaettu CHP-tarjous aiheuttaa selkeän virheen. Hiljaisia korjauksia ei tehdä.

## 6. Tase- ja hyväksymisehdot

Jokaiselle aikavälille:

- kysyntä = toimitettu lämpö + lämpövaje;
- tarjottu lämpö = toimitettu lämpö + hylätty lämpö;
- toimitettu lämpö ei ylitä tarjousta;
- toimitettu lämpö ei ylitä kysyntää;
- lämpöpumpun sähköteho = toimitettu lämpöpumppulämpö × sähkösuhde;
- jos lämpöpumppu ei toimita lämpöä, sen sähköteho on nolla;
- CHP:n yhteissähkö ja polttoaine johdetaan samasta käyttötilasta, eikä niitä saa lisätä erillisenä riippumattomana tarjouksena.

Taseiden toleranssi: enintään 1e-9 MW synteettisissä yksikkötesteissä tai dokumentoitu liukulukutoleranssi.

## 7. Ei kuulu moduuliin

- Ulkolämpötilasta johdettu kysyntäprofiili.
- Lämpöpumpun COP-käyrän estimointi ulkolämpötilasta; COP annetaan lähdekohtaisena syötteenä.
- Lämpöverkon lämpötilat, painehäviöt ja hydraulinen optimointi.
- CHP:n epälineaarinen osakuormakäyrä, minimikuorma ja käynnistys-/pysäytysviiveet.
- Polttoainevaraston ajallinen dynamiikka ja toimituslogistiikka.
- Sähköverkon tuontirajat tai sähköntuotannon dispatch.

Jos jokin näistä tarvitaan, se määritellään omaksi rajapinnakseen; sitä ei lisätä tähän moduuliin piilotettuna oletuksena.
