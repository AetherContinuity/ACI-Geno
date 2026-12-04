# Rajasiirtojen markkina- ja verkkomekanismimatriisi

**Tunnus:** TN-025-MATRIX-CB-001  
**Versio:** 0.1  
**Tila:** kehitysluonnos; ei vielä empiirisesti täytetty  
**Päiväys:** 2026-12-03  
**Sijainti:** TN-025 skenaariolaboratorio

## 1. Tarkoitus

Matriisi erottaa toisistaan rajasiirron kapasiteetin laskennan, kaupallisen markkinatuloksen, kaupalliset aikataulut, fyysisen sähkövirran ja käyttötilanteen aikaisen tasapainotuksen. Näitä ei saa käyttää toistensa sijaismuuttujina.

Tutkimuskysymys:

> Kuinka paljon Suomen sähköjärjestelmän tosiasiallinen toimintavapaus määräytyy kotimaisen tuotantokapasiteetin sijasta markkinakytkennän, alueellisten siirtorajoitteiden, yhteyksien käytettävyyden ja kaupallisten sitoumusten kautta?

Matriisi on havaintojen ja lähteiden rekisteri. Se ei itsessään todista sopimusperusteista vientivelvoitetta, fyysistä toimitussitoumusta eikä markkinatoimijan motiivia.

## 2. Rajaus ja periaatteet

1. Jokainen rajayhteys käsitellään erikseen ja molempiin suuntiin.
2. Kapasiteetin laskentamenetelmä kirjataan yhteys- ja ajanjaksokohtaisesti. Menetelmää ei päätellä pelkästä fyysisestä virtauksesta.
3. Kaupallinen siirto, tarjousalueen nettopositio ja fyysinen virta ovat eri muuttujia.
4. Suunniteltu tai tarjottu kapasiteetti ei ole sama asia kuin toteutunut siirto.
5. Pitkäaikainen sähkönostosopimus (esim. PPA), finanssimuotoinen siirto-oikeus (FTR), fyysinen siirtokapasiteetin allokointi ja markkinatuloksena syntyvä kaupallinen siirto pidetään erillisinä käsitteinä.
6. Puuttuva havainto säilyy puuttuvana. Nollaa ei käytetä puuttuvan arvon korvikkeena.
7. Jokaisella aikasarjalla säilytetään alkuperäinen aikavyöhyke, aikaleiman semantiikka, MTU/ajanjakso, yksikkö ja lähteen versio.
8. Tulkinnat merkitään erikseen havainnoista. Hypoteesi ei muutu tosiasiaksi toistamalla sitä johdetussa aineistossa.

## 3. Mekanismikerrokset

| Kerros | Mekanismi / suure | Rekisteröitävä tieto | Tulkintaraja |
|---|---|---|---|
| Kapasiteettilaskenta | Flow-based | CCR, voimassaolo, CNEC, PTDF, RAM, GSK, julkaistu domain | Ei yksin kerro toteutunutta virtaa eikä yksittäisen rajan käytettävissä olevaa kapasiteettia |
| Kapasiteettilaskenta | NTC/ATC tai muu koordinoitu menetelmä | Menetelmä, suunta, aikajakso, kapasiteetti, laskennan lähde | Menetelmä ja rajaus on tarkistettava kyseisen yhteyden ja ajankohdan dokumentaatiosta |
| Vuorokausimarkkina | SDAC / Euphemia | Hinta-alueiden tulokset, nettopositiot, kaupalliset siirrot, markkinatuloksen aikaleima | Markkinatulosta ei pidä sekoittaa yksittäisen johdon fyysiseen virtaan |
| Päivänsisäinen markkina | SIDC / intraday | Kaupat, kaupalliset siirrot, kapasiteetin päivitykset ja aikaleimat | Jatkuva kaupankäynti voi muuttaa aiempaa markkinatulosta |
| Pitkän aikavälin suojaus | FTR / LTTR | Tuote, suunta, määrä, voimassaolo, huutokauppa- tai sopimuslähde | Finanssituote suojaa hintaerolta; ei sellaisenaan ole fyysinen toimitus tai kapasiteettivaraus |
| Sopimusjärjestelyt | PPA, toimitussopimus, kapasiteettisopimus | Sopimustyyppi, osapuolet jos julkisia, määrä, aikaväli, toimitus-/selvitysehto, lähde | Sopimuksen olemassaolo tai sisältö merkitään vain dokumentoidun näytön perusteella |
| Fyysinen verkko | Toteutunut rajavirta | MW, suunta, mittauspiste, MTU, lähde | Fyysinen virta voi poiketa kaupallisesta siirrosta verkon fysiikan ja loop flow -ilmiöiden vuoksi |
| Käytettävyys | Yhteyden käytettävyys ja rajoitukset | Keskeytykset, derating, käytettävissä oleva kapasiteetti, syy ja aikaväli | Nimelliskapasiteetti ei ole sama kuin käytettävissä oleva kapasiteetti |
| Tasapainotus | aFRR / mFRR | Aktivointi, suunta, energia/teho, hinta, MTU, tuote | Aktivointi ja hinta ovat järjestelmän tasapainotuksen havaintoja, eivät suoraan rajasiirron syy |
| Järjestelmätila | Kuorma ja tuotanto | Kulutus, tuotanto tuotantolajeittain, tuuli, ydinvoima, vesivoima, reservit | Aikasarjojen kattavuus ja alueellinen rajaus kirjataan |

## 4. Alustava yhteyskohtainen rekisteri

Tämä taulukko on tutkimuksen työlista, ei lopullinen väite jokaisen yhteyden nykyisestä kapasiteettilaskennasta.

| Yhteys / alue | Ensisijainen tarkistettava menetelmä | Erityinen kysymys |
|---|---|---|
| SE1–FI | Nordic CCR:n flow-based-menettely sekä mahdolliset yhteyskohtaiset poikkeukset | Miten CNEC/PTDF/RAM rajaavat pohjoisen tuontia eri käyttötilanteissa? |
| FI–SE3 | Nordic CCR:n flow-based-menettely sekä yhteyskohtaiset rajoitteet | Miten eteläisen Ruotsin verkko ja pohjois-etelä-siirrot vaikuttavat Suomen kaupalliseen kapasiteettiin? |
| FI–EE | Suomen ja Viron välisen HVDC-yhteyden kapasiteetinlaskenta ja markkinakytkentä; tarkistettava ajanjaksoittain | Kuinka paljon siirtokapasiteettia tarjotaan kumpaankin suuntaan ja millä perusteilla? |
| FI–NO / FI–SE muut yhteydet | Vain jos tarkastelujakson topologia ja kaupallinen relevanssi sitä edellyttävät | Onko yhteys käytettävissä ja kuuluuko se samaan kapasiteettilaskennan kehikkoon? |

**Varoitus:** Nordic flow-based -menettelyä ei pidä yleistää automaattisesti FI–EE-yhteyteen. Myös sama yhteys voi kuulua eri menettelyyn eri ajanjaksoina. Menetelmäversio ja voimaantulopäivä on lähteistettävä.

## 5. Tietomalli

Yksi havaintorivi vastaa yhtä yhteyttä, suuntaa ja markkina-/mittausjaksoa. Eri kerrosten arvot voidaan liittää samaan aikajaksoon vain, jos niiden ajallinen semantiikka ja resoluutio on dokumentoitu.

Pakolliset kentät:

| Kenttä | Tyyppi / yksikkö | Selite |
|---|---|---|
| observation_id | string | Yksilöllinen tunniste |
| connection_id | string | Vakioitu yhteystunnus, esim. SE1-FI tai FI-EE |
| from_area / to_area | string | Suunta; fyysisen ja kaupallisen suunnan kentät pidetään erillisinä tarvittaessa |
| interval_start / interval_end | ISO 8601 | Alku ja loppu, alkuperäinen aikavyöhyke säilytettävä |
| time_basis | string | UTC, Europe/Helsinki tai lähteen oma aikaperuste |
| resolution | string | 1 min, 15 min, 1 h, day-ahead, intraday jne. |
| capacity_method | string/null | Flow-based, NTC/ATC, muu tai tuntematon |
| capacity_method_version | string/null | Menetelmän/domainin versio |
| offered_capacity_mw | number/null | Markkinalle tarjottu kapasiteetti suunnittain |
| allocated_capacity_mw | number/null | Allokoitu kapasiteetti, jos lähde tarjoaa tämän suureen |
| commercial_exchange_mw | number/null | Kaupallinen siirto; määritelmä ja lähde pakollisia |
| net_position_mw | number/null | Tarjousalueen nettopositio; ei korvaa yhteyskohtaista kaupallista siirtoa |
| physical_flow_mw | number/null | Mitattu fyysinen virta ja suuntakonventio |
| availability_mw | number/null | Käytettävissä oleva kapasiteetti |
| outage_or_derating | string/null | Keskeytys tai alennus ja syykoodi |
| day_ahead_price_from/to | number/null | Aluehinnat, EUR/MWh |
| balancing_activation_mw | number/null | Aktivointi, tuote ja suunta yksilöitävä |
| balancing_price_eur_mwh | number/null | Säätöhinta, tuote ja hintakäsite yksilöitävä |
| evidence_class | enum | O toteutunut, P sitova, S suunniteltu, A arvio, H hypoteesi, ? avoin |
| source_id | string | Lähteen pysyvä tunniste |
| source_url | string | Alkuperäinen URL tai API-resurssi |
| source_retrieved_at | ISO 8601 | Noutoaika |
| source_revision | string/null | Lähteen julkaisu-/revisiotieto |
| raw_sha256 | string/null | Alkuperäisen vastausartefaktin SHA-256 |
| transformation_id | string/null | Johdannaisen muunnosversio |
| missingness_status | enum | observed, missing, not_published, not_applicable, rejected |
| uncertainty_note | string/null | Epävarmuus, ristiriita tai tulkintarajoite |

Kenttien null-arvo tarkoittaa, ettei arvoa ole saatavilla. Se ei tarkoita nollaa.

## 6. Suuntakonventiot ja laadunvarmistus

- Fyysisen virtauksen etumerkki määritetään lähdekohtaisesti ja tallennetaan metadataan.
- Kaupallisen siirron suunta määritetään erikseen; sitä ei päätellä fyysisen virran etumerkistä.
- MW ja MWh pidetään erillään. Jakson energia voidaan johtaa tehosta vain oikealla aikapainotuksella ja kattavuudella.
- 15 minuutin ja tuntisarjoja ei yhdistetä ennen MTU-rajauksen ja aikaleimasemantiikan tarkistamista.
- Kesä-/talviajan tunnit käsitellään UTC-hetkinä ja paikallinen kalenteriaika johdetaan eksplisiittisesti.
- Rajavirtojen ja markkinatulosten eri julkaisuviiveet kirjataan; noutoaika ei ole havaintoaika.
- Tarkistetaan duplikaatit, aikaleimavälit, puuttuvat jaksot, mahdottomat arvot, suunnanvaihdot ja yhteyden nimelliskapasiteetin ylitykset.
- Fyysisen virtauksen ja kaupallisen siirron erotus ei ole automaattisesti virhe: loop flow, häviöt, aikataulumuutokset ja mittaus-/laskentarajaukset on arvioitava.

## 7. Ensimmäiset falsifioitavat testit

**T1 — Samanaikainen pohjoistuonti ja itävienti.**  
Tarkistetaan, esiintyvätkö SE1→FI-fyysinen virta ja FI→EE-fyysinen virta samanaikaisesti, millä tehoilla ja kuinka pitkään. Tämä kuvaa toteumaa, ei vielä syytä.

**T2 — Kaupallinen ja fyysinen ero.**  
Verrataan yhteyskohtaisia kaupallisia siirtoja, tarjousalueiden nettopositioita ja fyysisiä virtoja. Testi arvioi, voidaanko kauttakulku päätellä kaupallisesta tuloksesta vai onko fyysisessä toteumassa olennaisia eroja.

**T3 — Vähätuulinen pakkasjakso.**  
Valitaan ennalta määritelty sää-/kuormakriteeri ja tarkastellaan samanaikaisesti tuontia, vientiä, kapasiteettia, käytettävyyttä ja hintoja. Jakson valintakriteeri lukitaan ennen tulosten tarkastelua.

**T4 — Rajakapasiteetin sitovuus.**  
Testataan, olivatko julkaistut kapasiteettirajat tai kriittiset verkkorajoitteet sitovia tarkastelutunneilla. Pelkkä korkea rajavirta ei osoita kapasiteettirajoitteen sitovuutta.

**T5 — Hinta ilman suurta aktivointimäärää.**  
Yhdistetään mFRR-hinta ja aktivointienergia. Testataan, esiintyykö hintapiikkejä pienellä aktivoinnilla ja liittyvätkö ne rajakapasiteettiin, markkinahintaan tai muihin käyttötilanteen tekijöihin.

**T6 — Vientiprofiilin muutos pakkasella.**  
Testataan, supistuuko tai kääntyykö FI→EE-vienti ennalta määritellyillä kylmillä jaksoilla. Tätä ei oleteta etukäteen.

**T7 — Sopimussidonnaisuuden näyttö.**  
Sopimusperusteista selitystä hyväksytään vain dokumentoidun sopimus-/tuote-evidenssin perusteella. FTR, PPA, kapasiteetin allokointi ja kaupallinen aikataulu luokitellaan erikseen. Pelkkä virran pysyvyys ei riitä sopimussidonnaisuuden osoitukseksi.

## 8. Lähde- ja aineistoluokat

Ensisijainen lähdevalinta tehdään suureen mukaan:
- ENTSO-E Transparency Platform: tarjousalueiden rajavirrat, kaupalliset siirrot, nettopositiot, hinnat ja järjestelmädata; tarkista jokaisen datasetin määritelmä.
- Fingrid Open Data: Suomen järjestelmädata, rajayhteyksien fyysiset virrat, käytettävyys- ja tasapainotustiedot siltä osin kuin julkaistaan.
- Nordic RCC: flow-based-domainit, CNEC/PTDF/RAM ja kapasiteettilaskennan menetelmädokumentit.
- Fingrid, Elering ja muut TSO:t: HVDC-yhteyksien kapasiteetti, keskeytykset, käyttö- ja markkinakytkentämenettelyt.
- ENTSO-E/NEMO-markkinadokumentaatio: SDAC/SIDC-mekanismit.
- ACER ja kansalliset sääntelyviranomaiset: hyväksytyt menetelmät, ehdot ja valvontapäätökset.
- Julkiset sopimus- ja huutokauppatulokset: FTR/LTTR ja muut dokumentoidut sopimusjärjestelyt.

Jokainen lähde kirjataan tarkalla URL:lla, dataset-/dokumenttitunnuksella, versiolla, noutoajalla ja käyttöehdoilla. Yleinen verkkosivu ei riitä yksittäisen mitta-arvon alkuperätiedoksi.

## 9. Toteutusjärjestys

1. **Menetelmäinventaario:** vahvistetaan yhteyskohtaiset kapasiteettilaskentamenetelmät ja niiden voimassaoloajat.
2. **Havaintoinventaario:** kerätään ensin fyysiset rajavirrat ja niiden kattavuus; tämän jälkeen kaupalliset siirrot/nettopositiot.
3. **Kohdistus:** tarkistetaan UTC/MTU, resoluutio, etumerkit ja lähteiden julkaisuviiveet.
4. **Kapasiteettikerros:** lisätään tarjottu kapasiteetti, käytettävyys ja flow-based-parametrit siltä osin kuin julkaistu aineisto mahdollistaa.
5. **Tasapainotuskerros:** liitetään mFRR/aFRR ja hinnat, mutta säilytetään eri tuotteet ja aikaleimat.
6. **Testit:** ajetaan T1–T7 ja raportoidaan myös testit, joita aineiston puutteiden vuoksi ei voida tehdä.
7. **Johtopäätökset:** erotetaan havaittu yhteys, mahdollinen mekanismi ja osoitettu syy.

## 10. Ensimmäinen toteutettava osakokonaisuus

Ensimmäiseen data-ajoon riittää neljä suuretta:
1. SE1→FI fyysinen rajavirta;
2. FI→EE fyysinen rajavirta;
3. Suomen kulutus ja tuotanto;
4. mFRR:n ylös-/alasäätöenergia ja -hinta (Fingrid ID 33, 34, 106 ja 244 vuoden 2024 aineisto).

Tämä ensimmäinen ajo testaa T1:n ja alustavasti T5:n. Se ei vielä testaa flow-based-rajoitteen sitovuutta, kaupallisten sopimusten vaikutusta eikä kaupallisen ja fyysisen siirron eroa. Näihin tarvitaan erilliset kapasiteetti- ja markkinatulosaineistot.

**Hyväksymisehto:** ennen tulkintaa jokaiselle aikasarjalle on tarkistettu aikaväli, resoluutio, aikaleiman semantiikka, etumerkki, puuttuvat jaksot ja alkuperäisen aineiston tarkistussumma. Jos jokin ehto ei täyty, tulos merkitään alustavaksi tai jätetään tekemättä.
