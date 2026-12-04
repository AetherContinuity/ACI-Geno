# Oppimisalusta — arkkitehtuuriperusta v0.1

**Päiväys:** 2026-12-03  
**Ensimmäinen oppimiskohde:** TN-025 / S1 Kuopion kaukolämpö  
**Tila:** arkkitehtuuriluonnos; ei vielä toteutettu alusta  
**Riippuvuus:** S1:n lähteistetty tuotantorekisteri ja vuoden 2024 tuntimalli

## 1. Tarkoitus

Oppimisalusta on ympäristö, jossa aineistoa, tietomalleja, laskentamalleja ja niiden tuloksia voidaan tutkia toistettavasti. Se ei ole pelkkä laskentakoodi, dashboard tai automaattinen mallin optimointijärjestelmä.

Alustan on pystyttävä vastaamaan neljään kysymykseen:

1. Mitä tiedämme ja mistä tieto on peräisin?
2. Mitä oletimme tai johdimme, jotta laskenta voitiin tehdä?
3. Mitä malli teki täsmälleen tietyllä aineisto- ja koodiversiolla?
4. Mikä uusi näyttö oikeuttaa muuttamaan tietoa, oletusta tai mallia?

Oppimisen kohde ei ole vain mallin suorituskyky. Myös tietopohjan puutteiden, mallin rajojen ja väärien oletusten tunnistaminen on oppimistulos.

## 2. Arkkitehtuurin viisi kerrosta

| Kerros | Sisältö | Pakollinen jäljitettävyys |
|---|---|---|
| A. Aineisto | lähdetiedostot, mittaukset, dokumentit, aikaleimat | alkuperä, noutoaika, eheys/hash, versio |
| B. Tietomalli | yksiköt, suureet, laitteet, verkot, väitteet ja niiden tila | lähdeviite, voimassaoloaika, näyttöluokka |
| C. Malli | laskentasäännöt, rajapinnat, parametrit ja malliversiot | koodiversio, konfiguraatio, yksikkötestit |
| D. Koe | skenaario, syötteet, rajaukset, ajo ja tulokset | kokeen tunniste, toistettava ajomääritys |
| E. Oppimisloki | havainto, ristiriita, virhe, korjaus ja päätös | ennen/jälkeen, perustelu, hyväksyjä |

Kerrokset pidetään loogisesti erillään. Esimerkiksi laskennan tarvitsema oletusarvo ei muutu aineistofaktaksi vain siksi, että se on tallennettu konfiguraatioon.

## 3. Tietotyypit ja näyttöluokat

Jokainen merkityksellinen tieto kirjataan johonkin seuraavista tyypeistä:

- **Havainto:** mitattu tai suoraan lähteestä poimittu arvo.
- **Lähdeväite:** lähteen ilmoittama tieto, jota ei ole riippumattomasti varmennettu.
- **Johdettu tieto:** laskemalla tai muuntamalla saatu arvo; mukana menetelmä ja lähtöarvot.
- **Oletus [A]:** kokeessa valittu arvo tai sääntö, jolle ei ole riittävää empiiristä näyttöä.
- **Tuntematon [?]:** tieto puuttuu tai sen määrittely ei ole riittävä.
- **Ristiriita [C]:** kaksi tai useampi lähde antaa keskenään yhteensopimattomia arvoja tai määritelmiä.

Näyttöluokka ja tietotyypin tila ovat eri asioita. Esimerkiksi operaattorin julkaisema arvo voi olla vahva lähdeväite mutta silti väärä suure kyseiseen mallin käyttötarkoitukseen. Lähteen auktoriteetti ei poista määrittelyristiriitaa.

Tuntematonta ei saa korvata hiljaisesti nollalla, keskiarvolla tai nimellisarvolla. Jos laskenta vaatii arvon, se annetaan erillisenä oletuksena, joka näkyy kokeen määrityksessä.

## 4. Tietueiden vähimmäissopimus

### 4.1 Lähdetietue

Pakolliset kentät:

- source_id — pysyvä tunniste
- title — lähteen nimi
- publisher — julkaisija tai aineiston tuottaja
- uri — alkuperäinen sijainti
- published_at — julkaisuaika, jos tiedossa
- retrieved_at — noutoaika
- content_hash ja hash_algorithm — tallennetun aineistoversion tarkistussumma ja käytetty algoritmi (esim. Git blob SHA-1 tai SHA-256)
- source_type — mittaus, viranomaisasiakirja, operaattorin julkaisu, tutkimus, muu
- limitations — tunnetut rajaukset

Lähteen sisältöä ei ylikirjoiteta päivityksen yhteydessä. Uusi versio luo uuden lähdeversion.

### 4.2 Väite- tai parametritietue

Pakolliset kentät:

- claim_id
- subject_id — mihin laitteeseen, suureeseen tai ilmiöön väite liittyy
- property
- value
- unit
- evidence_class
- source_id ja lähteen tarkka kohta, jos soveltuu
- valid_time — mitä ajanjaksoa tieto kuvaa
- recorded_at — milloin alusta kirjasi tiedon
- status — aktiivinen, korvattu, kiistetty, tuntematon
- notes

Erota toisistaan tiedon voimassaoloaika ja järjestelmään kirjaamisen aika. Näin myöhemmin saatu historiallinen tieto ei näytä nykyiseltä tiedolta.

### 4.3 Koe- ja ajotietue

Pakolliset kentät:

- experiment_id
- kysymys ja falsifioitava väite
- käytetty aineistoversio(t)
- käytetty tietomalliversio
- mallin koodiversio / commit
- konfiguraatio ja oletukset
- aikaväli ja aikaresoluutio
- ajon tila ja testitulokset
- tulosartefaktien sijainnit ja tarkistussummat
- tulkinta sekä tulkinnan rajat

Sama koe on voitava ajaa uudelleen samoilla syötteillä ja konfiguraatiolla. Jos tulos muuttuu, alustan pitää näyttää, mikä muuttui.

## 5. Oppimissilmukka

1. **Kysymys:** määritellään, mitä halutaan selvittää.
2. **Lähtötila:** lukitaan aineisto-, tietomalli- ja koodiversiot.
3. **Hypoteesi:** kirjataan odotettu tulos ja havainto, joka kumoaisi sen.
4. **Koe:** suoritetaan laskenta tai vertailu.
5. **Validointi:** tarkistetaan datan eheys, yksiköt, taseet, testit ja rajaukset.
6. **Arviointi:** erotetaan havaittu tulos tulkinnasta.
7. **Päätös:** pidetään nykyinen malli, muutetaan oletusta, korjataan koodi tai haetaan lisää näyttöä.
8. **Versiointi:** kirjataan muutos ja sen perustelu; aiempi tila säilyy palautettavana.

Automaattinen prosessi saa ehdottaa poikkeamaa tai muutosta. Se ei saa muuttaa lähdeväitettä, näyttöluokkaa tai hyväksyttyä malliparametria ilman jäljitettävää päätöstä.

## 6. S1:n ensimmäinen oppimisjakso

S1 on alustan ensimmäinen koetapaus, koska siinä on jo todellinen tuntiaineisto, lähteistetty laitosrekisteri, laskentamalli ja dokumentoituja herkkyyskokeita.

### S1:n nykyiset osat

- FMI Kuopio-Savilahti 2024: 8 784 tuntia.
- Lämpökysynnän lämpötilapohjainen kalibrointi, vuosienergian tavoite 1 015 600 MWh.
- Tuotantorekisteri, jossa laitosyksiköt ja verkkoryhmät on eroteltu.
- Peräkkäinen tuntitase ja varaston tilan siirto tunnilta seuraavalle.
- Hypoteettiset tarjonta-, saatavuus- ja varaston latausrajoitteiden herkkyyskokeet.
- Haapaniemen CHP:n päivätyt lähdevariantit, joita ei vielä käytetä vuotuisessa dispatchissä.

### S1:n ensimmäiset oppimiskokeet

1. **Perustase:** manifestiohjattu vuoden 2024 ajo ilman varaston latausta. Tila `validated`; 8 784 tuntia ja vertailumittarit täsmäävät historialliseen perustulokseen.
2. **50 MW lämpökeskusrajoite + lämpövarasto:** erillinen manifesti, jossa lämpökeskusten yhteistarjonta rajataan hypoteettisesti 50 MWth:iin ja varaston 800 MWhth kapasiteetti, 85 MWth lataus-/purkuteho sekä nollahäviö kirjataan näkyviksi skenaario-oletuksiksi. Aiemman S1-ajon vertailuarvo on 341,362 MWh lämpövaje 19 tunnilla, 1 103,189 MWh latausta ja 303,189 MWh purkausta. Manifestiohjattu testi on läpäissyt vertailun; tulos ei ole mitattu käyttödata tai ennuste.

### S1:n ensimmäiset oppimiskysymykset

1. Kuinka paljon tuloksista riippuu lämpökysynnän kalibroinnista eikä mitatusta tuntikulutuksesta?
2. Missä olosuhteissa lämpökeskusten saatavuusrajoite aiheuttaa mallissa lämpövajeen?
3. Mitä voidaan päätellä varaston vaikutuksesta, kun alkutila, häviöt, lataus ja purkaus ovat eksplisiittisiä?
4. Mitkä tulokset säilyvät, jos Haapaniemen 300 MW:n ylärajaa ei tulkita tuntikohtaiseksi käytettävyydeksi?
5. Mitä uusia tietoja tarvitaan, jotta hypoteettinen kapasiteettimalli voidaan muuttaa realistisemmaksi käyttömalliksi?

### S1:n raja

Nykyiset laskennalliset tulokset eivät ole mitattua tuntituotantoa, käyttövarmuustodiste tai ennuste. Mallin tulokset on säilytettävä omassa kategoriassaan.

## 7. Ensimmäisen toteutusvaiheen rajaus (MVP)

MVP ei tarvitse vielä käyttöliittymää, tietokantaa tai automaattista oppivaa optimointia. Ensimmäinen toteutus voidaan tehdä versionhallituilla tiedostoilla ja testattavilla Python-rajapinnoilla.

1. Lähde- ja väiterekisteri koneellisesti luettavassa muodossa.
2. Oletusten ja tuntemattomien erillinen rekisteri.
3. Kokeen manifesti, joka lukitsee syötteet, konfiguraation ja commitin.
4. Yhtenäinen ajotulos: mittarit, validointitulos, rajaukset ja artefaktit.
5. Oppimisloki, joka linkittää havainnon muutospäätökseen ja uuteen versioon.
6. Testit, jotka estävät lähdetiedon ja oletuksen sekoittamisen sekä vaativat yksiköt ja lähdeviitteet kriittisille parametreille.

MVP:n onnistumiskriteeri: ulkopuolinen tarkastaja pystyy toistamaan yhden S1-kokeen ja selvittämään jokaisen ratkaisevan tulosparametrin alkuperän ilman suullista selitystä.

## 8. Hyväksymistestit arkkitehtuurille

- **P-01 Provenienssi:** jokaisella kriittisellä parametrilla on lähde tai eksplisiittinen [A]/[?]-merkintä.
- **P-02 Ei hiljaista korvaamista:** tuntematon arvo ei muutu oletusarvoksi ilman näkyvää konfiguraatiota.
- **P-03 Ristiriidan säilyminen:** keskenään ristiriitaiset lähdeväitteet voivat olla yhtä aikaa rekisterissä.
- **P-04 Ajallinen versiointi:** uusi lähdeversio ei ylikirjoita vanhaa väitettä.
- **P-05 Toistettavuus:** sama manifesti tuottaa samat tulokset määritellyn numeerisen toleranssin sisällä.
- **P-06 Taseiden sulkeutuminen:** energia- ja tehotaseiden virheet raportoidaan; niitä ei peitetä pyöristyksillä.
- **P-07 Malliraja:** skenaariotulos merkitään skenaarioksi, eikä sitä esitetä havaintona.
- **P-08 Muutoksen jälki:** jokainen hyväksytty muutos kertoo, mikä muuttui, miksi ja mihin näyttöön perustuen.
- **P-09 Falsifiointi:** kokeella on etukäteen määritelty tulos, joka heikentäisi tai kumoaisi hypoteesin.
- **P-10 Ulkopuolinen toistettavuus:** kokeen suoritus ei edellytä tekijän muistissa olevaa piilotietoa.

## 9. Mitä tämä ei vielä ole

Tämä dokumentti ei väitä, että oppimisalusta olisi jo toteutettu. Se määrittelee ensimmäisen arkkitehtuurisopimuksen. Se ei myöskään määrittele vielä käyttöliittymää, käyttäjähallintaa, tietokantateknologiaa, mallien automaattista koulutusta tai tuotantokäyttöä.

Näitä päätöksiä ei tehdä ennen kuin S1:n MVP osoittaa, mitkä ominaisuudet ovat oikeasti tarpeen.

## 10. Ensimmäinen toteutusaskel ja seuraava vaihe

Ensimmäinen koneellisesti luettava manifesti on lisätty hakemistoon experiments/S1-2024-baseline.json ja sen rakenne on määritelty tiedostossa experiments/manifest-schema-v0.1.json. Manifesti lukitsee FMI-aineiston ja viisi laskennan kannalta keskeistä mallikooditiedostoa Git blob SHA -tunnisteilla, ilmoittaa skenaarion oletukset sekä säilyttää aiemman ajon tulokset historiallisena vertailutietona.

Kaikkien yhdeksän aineisto- ja ajonaikaisen kooditiedoston blob-tunnisteet tarkistettiin GitHubin sisältörajapinnasta ja ne täsmäsivät manifestiin. Manifestiohjattu uusinta-ajo toteutettiin GitHub Actions -ajossa #138. Ajo luki 8 784 FMI-tuntia, suoritti kysyntäkalibroinnin manifestin arvoilla ja ajoi S1:n vuosimallin. Vertailu historiallisiin tuloksiin täsmäsi 0,0005:n absoluuttisella toleranssilla. Tulos tallennettiin Actions-artefaktiksi. Manifestin tila päivitettiin tämän jälkeen arvoon validated; CI käynnistyy jatkossa myös manifesti- ja skeemamuutoksista.

Manifestin koneellinen validoija ja sitä koskevat testit ovat osa mallihakemistoa. Actions-ajo #146 läpäisi 84 mallin unittest-testiä ja 78 tieto/FMI-testiä. Sama ajo suoritti erillisinä manifestiohjattuina uusinta-ajoina sekä perustaseen että 50 MW lämpökeskusrajoitteen varastoskenaarion ja tallensi molemmat tulokset yhteen artefaktiin (artifact ID 15726127463). Molempien vertailu täsmäsi manifestien vertailuarvoihin 0,0005:n absoluuttisella toleranssilla. Aiemmat epäonnistuneet väliajot paljastivat liian tiukan vertailun pyöristettyihin raporttilukuihin ja vanhentuneen testin tiedostomääräodotuksen; molemmat korjattiin ennen onnistuneita ajoja.

Seuraava vaihe on laajentaa oppimissilmukkaa lähde- ja laitoskohtaisiin käyttörajoitteisiin. Varastoskenaarion oletuksia ei saa siirtää havaintotietoon: 50 MWth, 800 MWhth, 85 MWth ja nollahäviö ovat tämän kokeen näkyviä parametreja. Perustase säilyy muuttumattomana vertailukohtana.
