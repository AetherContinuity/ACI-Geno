# TN-025 — S1: Kolmen ristikkäistestin laskentapohja

**Tila:** työluonnos 0.1  
**Päiväys:** 2026-12-02  
**Haara:** `s0-tarkistus`  
**Tarkoitus:** testata S1-kokoonpanoa kolmesta erillisestä näkökulmasta: sähkötehon riittävyys, lämmön vastaanottokyky ja kaasumoottorivoimalan polttoainekesto. Tämä ei ole tuntisimulaatio eikä toteutumisennuste.

## 1. S1:n rajaus

S1:n peruskokoonpano:
- Mustakorven datakeskus: 500 MW suunniteltua sähkötehoa.
- VolagHy: 250 MW suunniteltua sähkötehoa; ilmoitettu vuosikulutus 1 992 GWh.
- Mustakorven VE2-kaasumoottorivoimala: 200 MW sähkötehoa; polttoaineteho 465–515 MW.
- LNG-varasto: noin 1 800 t.
- Haapaniemen sähkökattila: 60 MW sähkökuorma / 60 MW lämpöteho; olemassa oleva laite, ei S1:n uusi hanke.
- Pienydinvoimala: enintään 150 MW lämpöä; erillinen yhdisteltävä herkkyysmuuttuja, ei S1:n peruskokoonpanon automaattinen osa.
- Mustakorven hukkalämpö: YVA-ohjelma kuvaa mahdollisuuden johtaa lämpöä ulkopuoliselle vastaanottajalle (S); kasvihuone on käyttäjän esittämä valinnainen skenaariohypoteesi (H), ei vahvistettu hanke; malliparametrit määritellään erikseen. YVA mainitsee lisäksi 10–20 %:n ehdollisen lämmityskauden hyödyntämisosuuden.
- VolagHyn 640 GWh/v hukkalämpö on suunniteltu vuosienergia, ei jatkuva 73 MW:n toimituslupaus.

S1:n uudet nimelliset sähkönkulutuskuormat ovat 500 + 250 = **750 MW**. Sähkökattilan kanssa samanaikainen nimelliskuorma olisi **810 MW**, mutta 60 MW on nykyjärjestelmän erillinen kuorma. Kaasumoottorien 200 MW on tuotantoa, ei kuormaa. Jos kaikki kuormat ja tuotanto olisivat samanaikaisesti täydellä teholla samalla sähköjärjestelmän tarkastelurajalla, niiden aritmeettinen nettovaikutus olisi 750 − 200 = **550 MW lisäkuormaa** (tai 610 MW, jos 60 MW sähkökattila lisätään). Tämä on nimellistehojen erotus, ei todellinen liittymäteho, tehovaje tai toimitusvarma nettokuorma.

## 2. Testi A — sähkötehon riittävyys

### 2.1 Nimikilpitehojen tarkistus

| Erä | Teho | Luonne |
|---|---:|---|
| Mustakorpi | 500 MW | Suunniteltu kuorma |
| VolagHy | 250 MW | Suunniteltu kuorma |
| **Uusi hankekuorma yhteensä** | **750 MW** | Johdettu nimellisarvo |
| Sähkökattila | 60 MW | Olemassa oleva, ehdollinen kuorma |
| Kaasumoottorivoimala VE2 | 200 MW | Suunniteltu tuotanto |
| **Uusi hankekuorma − VE2-tuotanto** | **550 MW** | Aritmeettinen erotus, ei tehovaje |

Mustakorven 500 MW:n ja VolagHyn 250 MW:n nimellisarvot eivät vielä kerro samanaikaisesta tuntikuormasta. Mustakorven kuormaprofiili, VolagHyn vähimmäiskuorma ja joustopotentiaali sekä liittymien sijainti ja siirtorajoitteet puuttuvat.

### 2.2 Vuosienergian tarkistus

- Mustakorpi: 500 MW × 8 760 h = **4 380 GWh/v**, jos kuorma olisi koko vuoden nimellisteholla. Tämä on ylärajalaskelma, ei kulutusennuste.
- VolagHy: ilmoitettu 1 992 GWh/v. Suhde 1 992 GWh / 250 MW = **7 968 täyden tehon tuntia/v**, eli noin **91,0 %** 8 760 tunnista. Tämä on nimellistehon ja vuosienergian välinen johdettu ekvivalentti, ei välttämättä todellinen käyttöprofiili.
- Yhteensä: **6 372 GWh/v** vain sillä ehdolla, että Mustakorpi käy 500 MW:n keskiteholla ympäri vuoden ja VolagHyn ilmoitettu vuosienergia toteutuu. Tätä ei pidä nimetä hankkeiden ennustetuksi yhteiskulutukseksi.

### 2.3 Testattavat käyttötilanteet

| Tapaus | Mustakorpi | VolagHy | VE2 | Sähkökattila | Mitä testi kertoo |
|---|---:|---:|---:|---:|---|
| A0: nimelliskuorma, ei VE2-tuotantoa | 500 | 250 | 0 | 0 | Kuormien bruttovaikutus 750 MW |
| A1: nimelliskuorma + VE2 | 500 | 250 | 200 | 0 | Aritmeettinen nettovaikutus 550 MW |
| A2: A1 + sähkökattila | 500 | 250 | 200 | 60 | Nettovaikutus 610 MW |
| A3: VolagHy keskeytetty | 500 | 0 | 200 | 0 | Nettovaikutus 300 MW |
| A4: VE2 pois käytöstä | 500 | 250 | 0 | 0 | Nettovaikutus 750 MW |

Kaikki taulukon arvot ovat MW nimellisarvoilla ja kuvaavat hetkellistä samanaikaisuustestiä, eivät vuosikeskiarvoa tai normaalia käyttötilaa. YVA-ohjelman alle 500 h/v (kolmen vuoden liukuva keskiarvo) käyttöoletus rajoittaa VE2:n vuotuista käyttöä: jos 200 MW olisi nettosähköteho ja laitos kävisi täydellä teholla 500 tuntia, tuotanto olisi alle 100 GWh/v. Todellinen nettotuotanto olisi tätä pienempi, jos 200 MW on bruttoteho tai käyttö jää alle 500 tunnin. A3:n VolagHy-keskeytettävyys ei ole vahvistettu; se on testattava vaihtoehto, ei oletus. Taulukko ei huomioi muuta Kuopion tai Suomen sähköjärjestelmää, tuontia, vientiä, verkon pullonkauloja eikä olemassa olevan tuotannon muutoksia.

### 2.4 Sähkötestin puuttuvat syötteet

1. Mustakorven todellinen verkosta otettava kuormaprofiili, IT-kuorman ja jäähdytyksen erottelu sekä vaiheittainen käyttöönotto.
2. VolagHyn kuormaprofiili, minimikuorma, keskeytyksen enimmäiskesto, rampit, uudelleenkäynnistys ja sopimusperusteinen jousto.
3. Molempien liittymien sijainti, liittymäteho ja mahdolliset verkon vahvistukset.
4. VE2:n nettoteho, käynnistysaika, minimikuorma, rampit, käytettävyys, käynnistysten määrä ja markkina-/sopimusrajoitteet.
5. Onko VE2:n tuotanto tarkoitettu pääosin markkinoille vai onko sillä fyysinen/sopimuksellinen yhteys datakeskuksen sähkönhankintaan. Älä oleta suoraa omakäyttöä.
6. Kuopion alueen ja kantaverkon samanaikainen huipputilanne sekä Haapaniemi 2:n poistuman ajallinen suhde hankkeiden käynnistymiseen.

**Tulos tällä tietopohjalla:** S1:n suunniteltu uusi hankekuorma on nimellisarvoilla suuri (750 MW), mutta paikallista tehovajetta ei voi laskea ennen tuntikuormia, liittymärajoja ja verkkomallia. VE2:n 200 MW:n nimellistuotanto pienentää aritmeettista nettokuormaa vain silloin, kun voimalaitos on käytettävissä ja tuotanto osuu samaan tarkasteluhetkeen.

## 3. Testi B — lämmön vastaanottokyky

### 3.1 Lämmön lähteet eivät ole sama asia kuin toimitettu lämpö

| Lähde | Ilmoitettu arvo | Oikea tulkinta | Avoin tieto |
|---|---:|---|---|
| VolagHy | 640 GWh/v | Suunniteltu hukkalämmön vuosienergia kaukolämpöön | Kuukausi-/tuntiprofiili, lämpötilataso, toimituksen käytettävyys ja verkon vastaanottoraja |
| Pienydinvoimala | enintään 150 MW lämpöä | Suunniteltu lämpöteho, erillinen hankevaihtoehto | Käyttöprofiili, säätökyky, sijainti, liityntä ja kesäajan minimikuorma |
| Mustakorpi | YVA:ssa 10–20 % ehdollinen lämmityskauden hyödyntämisosuus; nimelliskuormalla 500 MW → laskennallisesti 50–100 MWth | Ulkopuoliselle vastaanottajalle johtamisen mahdollisuus sisältyy YVA-kuvaukseen; kasvihuone käyttäjän esittämä hypoteettinen vaihtoehto | Ei vahvistettua vastaanottajaa, toimitussopimusta, talteenottotehoa, lämpötilaa, COP:ia tai kasvihuoneen kuormaa |
| Haapaniemen järjestelmä | 300 MW huipputeho | Nykyisen kaukolämmön ilmoitettu huipputeho | Tuntikuorma, kesäminimi ja laitosten todellinen käyttöjärjestys |

VolagHyn 640 GWh/v vastaa laskennallisesti noin 73,1 MW:n vuosikeskitehoa (640 GWh / 8 760 h). Tämä ei tarkoita 73,1 MW:n tasaista toimitusta eikä sitä, että koko määrä mahtuisi verkkoon kaikkina tunteina. Mustakorven YVA-ohjelman 10–20 %:n hyödyntämisosuus on ehdollinen lämmityskauden oletus. Jos sitä sovelletaan 500 MW:n nimelliseen hukkalämpövirtaan, herkkyystapaukset ovat 50 ja 100 MWth. Ne eivät ole hankkeen ilmoitettuja toimitustehoja eivätkä vuosikeskitehoja.

Pienydinvoimalan 150 MW on enimmäislämpöteho. Jos se kävisi täydellä teholla koko vuoden, energia olisi 1 314 GWh/v; tämä on nimellistehon teoreettinen vuosiraja, ei tuotantoennuste.

### 3.2 Kesäkuorman kilpailu ja erilliset lämpönielut

S1:n lämpötesti on ajettava vähintään kahdella eri verkko-/nielurajauksella:

- **B1: kaukolämpöverkko.** VolagHy, mahdollinen pienydinvoimala, Haapaniemen tuotanto ja Mustakorven kaukolämpöön tarjottava hukkalämpö kilpailevat samasta tuntikohtaisesta kysynnästä ja siirtokapasiteetista. Yhden lähteen lisäys voi vähentää toisen tuotantoa, ei lisätä myytyä lämpöä.
- **B2: hypoteettinen kasvihuone.** Kasvihuone voidaan ottaa erilliseksi, valinnaiseksi lämpönieluksi käyttäjän skenaarioideana. Sitä ei saa laskea kaukolämmön kysynnäksi. Vastaanottokyky asetetaan vain näkyvänä mallioletuksena, ei hanketietona.

Jos skenaariossa oletetaan Mustakorven lämmön toimitus kasvihuoneeseen, vaikutus voi olla erilainen kuin kaukolämpöön toimitettavan lämmön. Mallioletuksina on tällöin määriteltävä ympärivuotinen lämpökuorma, tavoitelämpötila, lämpöverhon/eristyksen ratkaisu, huippu- ja varalämpö sekä mahdollinen hukkalämmön lämpötilan nosto. Nämä eivät ole todetun hankkeen ominaisuuksia.

### 3.3 Lämmön laskentasääntö

Jokaiselle tunnille t ja lähteelle i:
- tarjottu lämpö: Q_offer(i,t) [MWth]
- teknisesti siirrettävissä oleva lämpö: Q_transfer(i,t) [MWth]
- vastaanottajan kysyntä: Q_demand(j,t) [MWth]
- verkon/putken kapasiteetti: Q_limit(i,j,t) [MWth]

Hyväksytty lämpövirta ei voi ylittää pienintä näistä rajoista: lähteen tarjonta, siirtokyky, vastaanottajan kysyntä ja verkon kapasiteetti. Lämpöä ei lasketa hyödyksi, jos se vain syrjäyttää toisen lähteen tuotantoa ilman erikseen määriteltyä kustannus- tai päästöhyötyä.

### 3.4 Lämpötestin puuttuvat syötteet

1. Kuopion kaukolämmön tuntikuorma: kylmä talvi, välikausi ja kesä.
2. Haapaniemen tuntikohtainen tuotanto, minimikuorma ja käyttöjärjestys.
3. VolagHyn 640 GWh/v profiili, toimituslämpötila ja talteenoton käytettävyys.
4. Pienydinvoimalan todellinen suunnitteluteho, säätöalue ja suunniteltu sijainti.
5. Mustakorven hukkalämmön talteenotto- ja siirtoratkaisun tiedot: lämpömäärä, lämpötilatasot, jäähdytysratkaisu, lämpöpumput, sähköteho, siirtomatka, mahdollisen vastaanottajan kysyntäprofiili ja kaukolämpöliityntä. YVA ei yksilöi vastaanottajaa.
6. Lämpöakun teho ja energiasisältö sekä verkon siirto-/pumppausrajoitteet.

**Tulos tällä tietopohjalla:** VolagHyn vuosilämpö ja pienydinvoimalan lämpöteho ovat eriluonteisia suureita. Niitä ei voi summata eikä verrata suoraan Haapaniemen 300 MW huipputehoon. Kasvihuone on vain valinnainen hypoteettinen nielu, jonka vaikutusta ei voi kvantifioida ennen kuin mallioletukset määritellään.

## 4. Testi C — VE2:n LNG-kesto

### 4.1 Laskenta

Syötteet:
- LNG-varasto: noin 1 800 t (suunniteltu).
- LNG:n energiasisältö oletuksena: 13,9 MWh/t (A; lämpöarvon peruste ja alempi/ylempi lämpöarvo tarkistettava).
- Polttoaineteho: 465–515 MW (suunniteltu).

Varaston energia tällä oletuksella:
- 1 800 t × 13,9 MWh/t = **25 020 MWh ≈ 25,0 GWh**.

Täyden polttoainetehon kesto:
- 25 020 MWh / 515 MW = **48,6 h**.
- 25 020 MWh / 465 MW = **53,8 h**.
- Keskipisteellä 490 MW: **51,1 h**.

Siis laskennallinen täyden tehon kesto on noin **2,0–2,2 vuorokautta**, jos koko ilmoitettu varasto on käyttökelpoinen ja moottorit käyttävät polttoainetta ilmoitetulla polttoaineteholla yhtäjaksoisesti.

### 4.2 Mitä tämä ei kerro

- Ei kerro, onko 1 800 t käyttökelpoinen nettovarasto vai säiliöiden nimellistilavuudesta johdettu määrä.
- Ei huomioi säiliöiden minimitasoa, boil-off-kaasua, höyrystimien kapasiteettia, polttoaineen toimituksen aikataulua tai muuta LNG-kulutusta.
- Ei kerro varaston täyttöaikaa, toimitusvarmuutta, LNG-kuljetusten reittiä tai vaihtoehtoisia polttoaineita.
- Ei tarkoita, että 200 MW sähköteho olisi jatkuvasti käytettävissä 48,6–53,8 tuntia: sähkötehon nettomäärä, apukulutus, käytettävyys ja lämpötila-/ympäristöderatointi on tarkistettava.
- Ei ole sama asia kuin datakeskuksen varavoimageneraattorien polttoainevarasto. Näitä varastoja ja käyttötarkoituksia ei yhdistetä.

### 4.3 Polttoainekeston herkkyystestit

| Käyttöaste suhteessa nimelliseen polttoainetehoon | Arvioitu kesto keskipisteellä 490 MW |
|---:|---:|
| 100 % | 51,1 h |
| 75 % | 68,1 h |
| 50 % | 102,1 h |
| 25 % | 204,2 h |

Käyttöasteen pienentäminen pidentää kestoa, mutta myös sähköntuotanto pienenee. Taulukko ei kuvaa reservikäyttöä, jossa käynnistykset ja osakuorma voivat vaikuttaa hyötysuhteeseen.

### 4.4 VE2:n vuotuinen käyttöraja ja polttoainekesto ovat eri asioita

YVA-ohjelman alustava oletus on alle 500 käyttötuntia vuodessa kolmen vuoden liukuvana keskiarvona. Se ei ole sitova lupaehto, mutta se muuttaa VE2:n roolia S1:n sähköjärjestelmässä:

- 200 MW × 500 h = 100 GWh. Jos 200 MW olisi nettosähköteho, alle 500 tunnin käyttö tarkoittaisi alle 100 GWh:n vuotuista sähköntuotantoa.
- Tämä on alle 1,6 % S1:n 6 372 GWh:n ehdollisesta vuosikulutuslaskelmasta (Mustakorpi 500 MW jatkuvasti + VolagHy 1 992 GWh/v). Vertailu on mittakaavavertailu, ei tuotanto- tai kulutusennuste.
- VE2 voi silti olla merkityksellinen yksittäisinä tunteina tai rajattuina jaksoina. Vuosienergian pieni osuus ei poista hetkellisen tehon arvoa, mutta sitä ei pidä tulkita jatkuvaksi 200 MW:n nettokompensaatioksi.
- LNG-varaston 49–54 tunnin täyden tehon laskelma kuvaa yhtäjaksoista polttoainekestoa, ei YVA:n mukaista vuotuista käyttötuntimäärää.

### 4.5 Polttoainetestin puuttuvat syötteet

1. LNG-varaston käyttökelpoinen määrä ja lämpöarvon määritelmä.
2. Moottorien polttoainekäyrä eri sähkötehoilla ja nettosähköhyötysuhde.
3. LNG:n höyrystys- ja kaasunsyöttökapasiteetti.
4. Toimitusketju, täydennysaika, sopimus ja vaihtoehtoinen toimitusreitti.
5. Käyttöoikeus ja polttoaineen vaihtoehtoinen markkinahinta/varastointikustannus.
6. Mahdollinen sähköntuotannon ja datakeskuksen välisen toimituksen sopimuksellinen suhde.

**Tulos tällä tietopohjalla:** 1 800 tonnin varasto vastaa noin 25 GWh:n polttoaine-energiaa oletetulla lämpöarvolla. Täyden polttoainetehon laskennallinen kesto on noin 49–54 tuntia. Tämä on lyhytkestoinen polttoainepuskuri, ei pitkäaikainen huoltovarmuusratkaisu.

## 5. Yhteenveto: kolme testiä eivät saa sulautua yhdeksi luvuksi

| Testi | Tällä hetkellä laskettavissa | Ei vielä laskettavissa |
|---|---|---|
| Sähkö | 750 MW suunniteltu uusi nimelliskuorma; 550 MW aritmeettinen nettovaikutus, jos VE2 käy 200 MW | Todellinen tuntikohtainen tehovaje, liittymien riittävyys ja toimitusvarma teho |
| Lämpö | VolagHy 640 GWh/v ≈ 73,1 MW vuosikeskitehona; pienydinvoima enintään 150 MWth | Kesäajan hyväksytty lämpö, syrjäytyvä tuotanto ja valinnaisen kasvihuoneskenaarion oletettu vastaanottokyky |
| Polttoaine | LNG 25,0 GWh; noin 49–54 h täydellä polttoaineteholla | Todellinen käyttöpäivien määrä, toimitusvarmuus ja täydennyslogistiikka |

## 6. Seuraava tiedonhankinnan järjestys

1. **Mustakorven hukkalämmön talteenotto- ja siirtoratkaisun tekniset tiedot.** Ne ratkaisevat, kuinka paljon lämpöä voidaan siirtää ulkopuoliselle vastaanottajalle, millä lämpötilatasolla ja millä sähkö- ja verkkorajoitteilla. YVA:n yleinen mahdollisuus ei vielä osoita toteutunutta toimitusketjua.
2. **VolagHyn jousto- ja lämpöprofiili.** 1 992 GWh/v sähköä ja 640 GWh/v lämpöä eivät yksin kerro samanaikaisesta tehosta tai kesäkuorman kilpailusta.
3. **VE2:n LNG- ja moottoriparametrit.** Varaston käyttökelpoinen energiasisältö, polttoainekäyrä ja toimitusketju määrittävät, mitä 200 MW tarkoittaa käytännössä.
4. **Sähköliittymien ja alueverkon rajat.** Vasta niiden jälkeen voidaan arvioida, missä 750 MW:n uusi kuorma fyysisesti näkyy ja milloin se rajoittaa muuta käyttöä.

## 7. Rajaus ja tulkinta

YVA-ohjelman alle 500 h/v käyttöoletus ja LNG:n 49–54 tunnin varastokesto kuvaavat eri rajoitteita: ensimmäinen rajaa alustavasti vuotuista käyttöä, jälkimmäinen yhtäjaksoisen täyden tehon jakson pituutta.\n\nS1 ei vielä vastaa kysymykseen, onko Mustakorpi hyvä tai huono hanke. Se vastaa rajatumpaan kysymykseen: mitä järjestelmän osia on mitattava, jotta Mustakorven, VolagHyn, kaasumoottorien ja lämpövirtojen yhteisvaikutus voidaan laskea.

Kaikki laskelmat ovat nimellisarvoihin tai ilmoitettuihin vuosienergioihin perustuvia ehdollisia johdannaisia. Skenaariomallin seuraava tekninen vaihe on tuntitason aikasarjojen lisääminen ja samojen sää-/kuormajaksojen ajaminen S0- ja S1-kokoonpanoilla.
