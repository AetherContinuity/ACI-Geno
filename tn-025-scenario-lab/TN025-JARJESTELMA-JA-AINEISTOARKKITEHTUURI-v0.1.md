# TN-025 järjestelmä- ja aineistoarkkitehtuurin inventaario

**Versio:** 0.1  
**Päiväys:** 2026-12-03  
**Tarkastelun kohde:** PR #45, haara `learning-platform/tn025-s1-foundation`  
**Tarkasteltu HEAD:** `13a0b15678a5be18df4fac2fbc7110bf8f7a422e`  
**Tarkastelutapa:** read-only-repon inventaario; tämä tiedosto ei muuta laskentamallia eikä todista fyysistä käyttövarmuutta.

## 1. Tarkoitus ja rajaus

Tämä dokumentti yhdistää TN-025 Sataman kuusi järjestelmäkokonaisuutta nykyisen `tn-025-scenario-lab`-toteutuksen aineistoihin, moduuleihin, kokeisiin ja puuttuviin rajapintoihin.

Inventaarion tarkoitus on estää päällekkäinen työ ja erottaa toisistaan:

- **Toteutettu ja testattu:** koodi tai aineiston käsittely on olemassa ja sille on testit tai toistettava koe.
- **Testattu, mutta validoimaton:** laskenta toimii teknisesti, mutta lähtöoletusten tai tuloksen vastaavuutta todelliseen järjestelmään ei ole vahvistettu.
- **Dokumentoitu / analysoitu:** lähteet, menetelmä tai tulokset on kuvattu, mutta vastaavaa integroitua laskentaa tai raakadataa ei ole osoitettu tässä haarassa.
- **Puuttuu:** toteutusta tai riittävää aineistoa ei löytynyt tarkastetusta haarasta.

Luokat eivät ole keskenään vaihtoehtoisia koko komponentille: sama kokonaisuus voi sisältää sekä testattua koodia että validoimattomia oletuksia. Testin läpäisy osoittaa ohjelmiston sisäistä toimintaa, ei mallin ennustetarkkuutta tai laitoksen todellista käytettävyyttä.

Tarkastus koskee vain edellä mainittua haaraa ja commitia. Se ei ole koko GitHub-organisaation eikä muiden ACI-repositorioiden täydellinen inventaario.

## 2. Yhteenveto

| TN-025-järjestelmä | Nykyinen tila | Keskeinen puute |
|---|---|---|
| Sähköjärjestelmä ja markkinakytkentä | Dokumentoitu, osittain aineistettu | Yhtenäinen tuntitason sähkö- ja rajasiirtomalli puuttuu |
| Kaukolämpö | S1-lämpötase toteutettu ja testattu | Todellinen yksikkökohtainen käytettävyys ja hydrauliset rajoitteet validoimatta |
| Polttoaineet | Yleinen varastomoduuli toteutettu ja testattu | Polttoainevirrat ja laitosten dispatch-kytkentä puuttuvat |
| Hiilen kierto | Dokumentoitu ja osin laskennallisesti arvioitu | Virtojen yhteinen laskentamoduuli puuttuu |
| Markkina ja politiikka | Dokumentoitu skenaariotasolla | Tuntihintojen, kustannusten ja kapasiteettituotteiden laskentakytkentä puuttuu |
| Omistus ja toimitusvastuu | TN-025:ssa analysoitu | Koneellisesti käsiteltävä vastuu- ja ostajamalli puuttuu |

**Kokonaisarvio:** S1:n lämpötase on ensimmäinen toistettava laskentamoduuli. TN-025:n koko Satama-järjestelmä ei vielä ole integroitu tuntimalli. Seuraava tekninen pullonkaula on yhteinen orkestrointi- ja tietorajapinta, ei uusi rinnakkainen lämpötase.

## 3. Aineistokerros

### 3.1 Repossa olevat raaka-aineistot

| Aineisto | Sijainti / tunniste | Havaittu tila | Huomautus |
|---|---|---|---|
| FMI Kuopio-Savilahti 2024 | `tieto/syotteet/kuopio-savilahti-fmi-2024.csv` | 8 784 tuntia, manifesti ja SHA-256 aiemmin tarkastettu | Reanalyysi/havaintoa korvaava syöte on luokiteltava oikein; ei automaattinen mallikytkentä |
| Fingrid ID 33 | `evidence/raw/fingrid/2024/33_2024-01-01T0000_2024-12-31T2355.json` | Raakatiedosto | mFRR alas-säätöenergia |
| Fingrid ID 34 | `evidence/raw/fingrid/2024/34_2024-01-01T0000_2024-12-31T2355.json` | Raakatiedosto | mFRR ylös-säätöenergia |
| Fingrid ID 106 | `evidence/raw/fingrid/2024/106_2024-01-01T0000_2025-01-01T0000.json` | Raakatiedosto | mFRR alas-säätöenergian hinta |
| Fingrid ID 244 | `evidence/raw/fingrid/2024/244_2024-01-01T0000_2025-01-01T0000.json` | Raakatiedosto | mFRR ylös-säätöenergian hinta |

Fingridin neljä sarjaa eivät ole day-ahead-spot-hintoja eivätkä rajavirtoja. Niitä ei saa käyttää näiden korvikkeena.

### 3.2 Johdetut aineistot

- `evidence/derived/fingrid-mfrr-energy-2024/` sisältää manifestin, validointiraportin ja 12 kuukausitiedostoa.
- Johdetussa aineistossa on 8 783 havaittua tuntiparia ja yksi puuttuva tuntipari.
- Validointitila on `PASS_WITH_ONE_MISSING_INTERVAL`.
- Puuttuvaa tuntia ei ole interpoloitu eikä nollatäytetty. Tämä on säilytettävä myös jatkokäsittelyssä.
- `evidence/TN025-EVIDENCE-FINGRID-MFRR-2024-001.json` toimii näyttörekisterinä.

### 3.3 Dokumentoidut, mutta tässä haarassa raaka-aineistona osoittamattomat kokonaisuudet

| Kokonaisuus | Repossa oleva näyttö | Tila |
|---|---|---|
| Rajasiirtojen datasetit 31, 60, 55 ja 140 | `cross-border-acquisition-plan-v0.1.md`, `cross-border-market-mechanism-matrix-v0.1.md` | Suunnitelma ja menetelmä; täydellisiä raakasarjoja ei osoitettu |
| Day-ahead-hinnat | Sähkömarkkinakytkennän dokumentaatio ja ulkoiset lähdeviitteet | Ei osoitettua raakaa tuntisarjaa tässä inventaariossa |
| SM-020:n 14 400 tunnin rajavirta-/hintatarkastelu | Dokumentoitu analyysitulos | Analyysiä ei pidä sekoittaa repossa olevaan alkuperäiseen aikasarjaan |
| SP-001 tuulettomien kylmäjaksojen analyysi | Dokumentoitu tulos ja menetelmäviite | Ei tässä tarkastuksessa uudelleen laskettu |

### 3.4 Hankintaprototyyppi

`infra/fingrid-proxy/` sisältää Worker-prototyypin, hankinta-asiakkaan, testit ja tekniset portit.

README määrittää rajoitteiksi muun muassa:

- katalogimetatietoa ei vielä sidota hankintakuittiin;
- API-vastauskuori ja sivutus on vahvistettava dataset-kohtaisesti;
- R2:n säilytys-, varmistus- ja palautuskäytäntö puuttuu;
- testit ovat mockattuja eivätkä osoita live-yhteyttä tai Cloudflare-julkaisua;
- talteen tallennettu osavastaus on `stored_pending_validation`, ei täydellinen aineisto.

**Johtopäätös:** hankintaprototyyppiä ei pidä käyttää vielä todisteena aineistojen kattavuudesta tai tuotantovalmiista ingest-putkesta.

## 4. Laskentamoduulien inventaario

### 4.1 Kaukolämpö ja kysyntä

**Löytyneet toteutukset**

- `malli/demand/temperature_demand.py`: lämpötilaan perustuva kysyntäprofiili.
- `malli/heat/dispatch.py`: prioriteettiperusteinen lämpölähteiden dispatch.
- `malli/heat_balance/balance.py`: lämpötase ja lämpövaraston käsittely.
- `malli/s1_hourly.py`: yhden tunnin sovitin.
- `malli/s1_annual.py`: koko vuoden sekventiaalinen ajo ja varaston varaustilan siirto.
- `malli/test_s1_hourly_integration.py` ja `malli/test_s1_annual_integration.py`: integraatiotestit.

**Testattu:** 8 784 tunnin S1-vuosiajo, herkkyyskokeet ja lämpövaraston tilan siirtyminen tuntien välillä.

**Validoimatta / oletukset**

- Kysyntä on lämpötilasta kalibroitu profiili, ei mitattu tuntikulutus.
- Haapaniemen 300 MWth on laitosalueen ilmoitettu huipputeho, ei todistettu tuntikohtainen käytettävyys.
- Lämpökeskusten 362,1 MWth on aggregoitu nimellisarvo, ei samanaikaisesti taattu kapasiteetti.
- Varaston 800 MWh ja 85 MW ovat toissijaisiin lähteisiin perustuvia nimellisarvoja; käytettävä energiasisältö, alkutila ja häviöt eivät ole vahvistettuja.
- Yhden keskusverkon tase ei sisällä hydraulisia siirtorajoja eikä paikallisverkkoja.

**Tila:** laskennan sisäinen toiminta testattu; fyysisen järjestelmän validointi kesken.

### 4.2 CHP ja sähköntuotannon kytkentä

- `malli/chp_envelope.py` tarjoaa lähteistettyjen nimellispisteiden lineaarisen skaalauksen ja erillisen lämmöntalteenoton käsittelyn.
- Moduulin dokumentaatio sanoo nimenomaisesti, ettei kyseessä ole mitattu CHP:n käyttöalue.
- `heat/dispatch.py` johtaa CHP-sähkön ja polttoaineen lineaarisesti toimitetusta lämmöstä, jos tarjousarvot annetaan.

**Puuttuu:** validoitu yksikkökohtainen lämpö-sähkö-käyttöalue, minimi-/maksimikuormat, käynnistys- ja alasajoajat, rampit, käyttökatkot sekä sähköntuotannon ja sähköverkon yhteinen tuntitase.

### 4.3 Polttoainevarastot

- `malli/fuel/storage.py` toteuttaa yhden polttoainevaraston alkutilan, toimitusnopeuden, kulutuksen ja loppuvaraston laskennan.
- Yksikkötesti `test_storage.py` on olemassa.

**Puuttuu:** polttoaineiden todelliset paikalliset virrat, sopimuksiin sidottu osuus, varastointimuodot, kuljetuslogistiikka, toimituskatkot, polttoaineiden vaihtoehtoiskustannus sekä polttoainevaraston kytkentä laitoksen tuotantoon ja sähkö-/lämpödispatchiin.

### 4.4 Hiilen kierto ja synteettiset polttoaineet

TN-025 dokumentoi biokaasun, biometa­anin, CO₂:n talteenoton, elektrolyysin, e-metaanin ja polton välisiä potentiaalisia virtoja.

**Puuttuu laskentakoodista:** yhtenäinen massatase ja energiatase, joka käsittelee vähintään CO₂-lähteen, talteenoton, vedyn, synteesin, varastoinnin, häviöt, metaanivuodot, käytön ja hiilen lopullisen päätymisen.

TN-025:n 21 kt CO₂:n yläraja ja siitä johdetut e-metaanipotentiaalit ovat skenaariolaskelmia, eivät osoitettu vapaana oleva raaka-ainevirta. Biometaanin nykyiset sopimukset ja vaihtoehtoiskäyttö on mallinnettava ennen kuin sitä voi käsitellä Sataman käytettävissä olevana polttoaineena.

### 4.5 Sähkömarkkinat ja siirtoyhteydet

**Dokumentoitu:** Kuopion sähkömarkkinakytkentä, rajasiirtojen aineistonkeruusuunnitelma, markkinamekanismimatriisi ja SM-020:n analyysitulokset.

**Osittain aineistettu:** mFRR:n vuoden 2024 sarjat.

**Puuttuu laskentamallista:**

- day-ahead-hinnan tuntisarja;
- Suomen ja naapurialueiden sähköntuotannon ja kulutuksen tuntitase;
- kaupallisten siirtojen ja fyysisten rajavirtojen erillinen käsittely;
- flow-based-kapasiteetti ja sen vaikutus markkina-alueiden väliseen siirtoon;
- siirtorajoitteiden, tuontitarjousten ja aluehintojen kytkentä Kuopion sähkökuormiin;
- sähkökattilan ja CHP:n taloudellinen dispatch spot-hinnan ja verkkorajoitteiden perusteella.

**Mallinnusvaatimus:** SE3, SE1, FI ja EE on pidettävä erillisinä markkina-/siirtoalueina silloin, kun käytettävä aineisto ja mekanismi niitä erottavat. Alueen energiatase, kaupallinen siirtokapasiteetti ja fyysisesti toteutunut virta eivät ole sama suure.

### 4.6 Markkina, politiikka ja kustannukset

`S1-Kuopio-politiikka-ja-talouden-skenaariot-v0.1.md` dokumentoi ulkoisia ajureita ja falsifioitavia testejä.

**Puuttuu:** kustannuslaskennan yhteinen rajapinta, joka laskee samalla toimitusvelvoitteella vaihtoehtojen CAPEXin, OPEXin, polttoaineet, ETS-vaikutuksen, sähkömarkkinatulot, lämpöhyödyt, varastoinnin ja toimitusvarmuuden kustannukset.

TN-025 §05:n vertailuperiaate on säilytettävä: vaihtoehtoja ei verrata nimellistehon tai hyötysuhteen perusteella, vaan samalla luotettavan toimituksen velvoitteella, kestolla ja käynnistettävyydellä.

### 4.7 Omistus, ostaja ja vastuu

TN-025 §06 analysoi erillisiä hyötyjiä ja mahdollisia ostajia: sähköjärjestelmän riittävyys, huoltovarmuus, kunnan kaukolämpö, markkinahinnan suojaus ja alueellinen osaaminen.

**Puuttuu:** koneellisesti käsiteltävä vastuumalli, joka nimeää vähintään tuotteen ostajan, omaisuuden omistajan, operaattorin, toimitusvelvoitteen, häiriötilanteen päätösvallan, polttoainevastuun ja varautumisvastuun.

Ostajavaje on TN-025:ssa hypoteesi, ei todettu markkinavirhe. Malli ei saa olettaa markkinamekanismin puutetta ennen kuin vaihtoehtoisen toimituksen kustannus ja yhteiskunnallinen lisähyöty on arvioitu.

## 5. Hankkeet ja omaisuuserät: tilaluokitusvaatimus

Hankkeita ei saa lisätä nykyiseen kapasiteettiin pelkän suunnitelman, YVA-ohjelman, investointipäätöksen tai liittymävarauksen perusteella. Jokaiselle omaisuuserälle tarvitaan vähintään tila, käyttöönottopäivä, tekninen kapasiteetti, energiamuoto, käytettävyysnäyttö, polttoaine, liittymärajoite ja lähde.

| Omaisuuserä | TN-025:n käsittelyperiaate |
|---|---|
| Haapaniemi 2 | Nykyinen CHP vuoden 2024 vertailussa; tuleva poistuma omana skenaarioakselinaan |
| Haapaniemi 3 | Eri yksikkö; ei saa yhdistää HP2:n ominaisuuksiin |
| 60 MW sähkökattila | Tuotantovalmis kesäkuussa 2026 käyttäjän vahvistuksen ja yhtiötiedon mukaan; käyttö tuntikohtaisesti ehdollinen |
| Pitkälahti biokaasukattila | Erotettava olemassa olevasta kaatopaikkakaasukattilasta; käyttöönotto ja käytettävyys tarkistettava |
| VolagHy | Suunniteltu sähkökuorma ja mahdollinen hukkalämpö; joustavuus ja toimitusvelvoite skenaarioina |
| Mustakorpi | Hanke, ei nykyinen tuotanto; datakeskuskuorma, varavoima ja mahdollinen 200 MW kaasumoottorivaihtoehto erotettava toisistaan |
| LDR-50 | Lämpöä tuottava SMR-vaihtoehto; ei sähköntuotantoa ilman erillistä sähköntuotantokonfiguraatiota |
| Biometaani ja CO₂ | Virrat ja sopimussidonnaisuus erikseen; kokonaispotentiaali ei ole vapaa kapasiteetti |

Vuoden 2024 historiallinen vertailumalli on säilytettävä muuttumattomana. Vuoden 2026+ kokoonpano tarvitsee oman konfiguraation, jotta kesäkuussa 2026 tuotantovalmiiksi tullut 60 MW sähkökattila ei muuta historiallista vertailua.

## 6. Arkkitehtuurin selkeät rajapintavelat

1. **Runner:** `malli/runner/CONTRACT.md` määrittelee vastuita, mutta tarkastetussa puussa ei ole vastaavaa toteutusta. Sopimus ja toteutus eivät vielä kohtaa.
2. **Koneluettava omaisuusrekisteri:** `S1-tuotantorekisteri.md` on dokumentti; tarvitaan lähteistetty koneellinen rekisteri, jossa tila ja aikaleimat ovat eksplisiittisiä.
3. **Sähkötase:** lämpömallin sähkötehon sivuvaikutukset eivät muodosta sähköjärjestelmän tasetta.
4. **Aineistojen yhteinen aikakanta:** UTC-aikaleimat, paikallinen aika, kesä-/talviaika, resoluutio, puuttuvat jaksot ja lähdeversiot tarvitsevat yhteisen sopimuksen.
5. **Kustannusrajapinta:** hinnat, polttoaineet, verot, ETS, huolto ja lämpöhyödyt eivät vielä muodosta vertailukelpoista kustannuslaskentaa.
6. **Oppimisalustan todistusketju:** kokeen koodi, syötteet, parametrit, tulos, rajoitukset ja seuraava falsifioiva koe on pidettävä sidottuna samaan manifestiin.

## 7. Korjattavat dokumentaatioristiriidat

- `malli/README.md` kuvaa sähkökattilan pois käytöstä, koska käyttöönottoa ei ollut vahvistettu. Myöhempi `S1-Kuopio-sahkomarkkinakytkenta-v0.1.md` sekä käyttäjän vahvistus kertovat sen olevan tuotantovalmis kesäkuussa 2026. Rekisterin ja README:n tilatiedot on päivitettävä myöhemmässä, erikseen hyväksyttävässä muutoksessa.
- `S1-tuotantorekisteri.md` sisältää vielä sähkökattilan käyttöönottoa koskevan tarkistustarpeen, joka on ristiriidassa myöhemmän vahvistuksen kanssa.
- `malli/runner/CONTRACT.md` kuvaa rajapinnan, mutta toteutusta ei löytynyt tarkastetusta tiedostopuusta.
- Perustaseen kokeen, manifestin ja oppimistietueen artefaktiviitteet tulee tarkistaa ja yhtenäistää ennen kuin niitä käytetään auditointikelpoisena toistettavuusketjuna.

Näitä ristiriitoja ei korjata tässä inventaariomuutoksessa, jotta dokumentaation auditointi pysyy erillään lähdetietojen muuttamisesta.

## 8. Suositeltu toteutusjärjestys

1. **Tee inventaariosta koneellisesti luettava rekisteri.** Yksi rivi per aineisto, omaisuuserä ja laskentakomponentti; lähde, ajanjakso, resoluutio, yksikkö, näyttöluokka, tiedostopolku, SHA-256 ja tila.
2. **Tarkenna yhteinen tunti- ja yksikkösopimus.** Aikaleimat, aikavyöhyke, MW/MWh, MWth/MWhth, polttoaineen LHV/HHV, puuttuvat tunnit ja provenance.
3. **Toteuta runner vasta sopimusten perusteella.** Ensimmäinen kytkentä: lämpökysyntä → lämpödispatch → CHP:n sähkö- ja polttoainevaikutukset → sähkökattilan kulutus → polttoainevaraston tila.
4. **Lisää sähkömarkkinan syötteet vaiheittain.** Ensin day-ahead-hinta ja aluekohtaiset rajavirrat, sitten siirtokapasiteetti ja flow-based-mekanismi. Säilytä hinnat, kaupalliset siirrot ja fyysiset virrat erillisinä.
5. **Lisää hiilen kierto omana taseenaan.** Älä yhdistä sitä ennen kuin CO₂:n, vedyn, metaanin ja biometa­anin lähteet sekä sopimussidonnaisuus on määritelty.
6. **Toteuta §05:n vaihtoehtolaskenta.** Sama toimitusvelvoite, samat säävuodet ja sama häiriötilanne kaikille vaihtoehdoille.

## 9. Rajaukset ja avoimet kysymykset

Tämä inventaario ei ratkaise seuraavia kysymyksiä:

- Onko SE1–FI-siirtoa käytettävissä tulevina talvina riittävästi?
- Mikä osa Kuopion biometaanista on tosiasiassa vapaana nykyisten sopimusten jälkeen?
- Onko Mustakorven tai muiden kaasumoottorien saarekekäyttö teknisesti toteutettavissa?
- Kuinka paljon hukkalämpöä voidaan käyttää juuri talven huipputunteina?
- Mikä on sähköstä sähköksi -ketjun todellinen hyötysuhde määritellyillä järjestelmärajoilla?
- Onko Satamalle ostajavaje vai onko vaihtoehtoinen ratkaisu yksinkertaisesti edullisempi?

Näitä ei saa muuttaa mallin oletusarvoiksi ilman erillistä näyttöä tai eksplisiittistä skenaarioparametria.

## 10. Tarkastuksen todennettavuus

PR #45:n tarkastetulla HEAD-commitilla CI:n seuraavat työnkulut olivat onnistuneet:

- `tn025-testit`, run #188
- `Fingrid acquisition Worker tests`, run #48

Nämä tulokset osoittavat testien onnistuneen kyseisellä commitilla. Ne eivät osoita live-Fingrid-hankinnan onnistumista, proxy-palvelun tuotantovalmiutta, aineistojen täydellisyyttä tai mallin fyysistä validiteettia.

**Muutoksen rajaus:** tämä tiedosto lisää arkkitehtuuri- ja aineistoinventaarion. Se ei muuta laskentakoodia, aineistoja, mallin parametreja eikä historiallista baselinea. PR #45 pysyy avoimena ja yhdistämättömänä.
