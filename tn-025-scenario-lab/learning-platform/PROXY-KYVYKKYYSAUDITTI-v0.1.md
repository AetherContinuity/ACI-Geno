# TN-025 — olemassa olevien proxyjen kyvykkyysauditointi v0.1

**Päiväys:** 2026-12-03  
**Tila:** dokumenttipohjainen auditointi; ei uusi proxy eikä live-testiraportti  
**Perusta:** `tieto/PROXYOPAS.md`, `tieto/proxyt.json`, proxy-repositorioiden saatavilla olleet README:t sekä TN-025-haara  
**Tarkoitus:** tunnistaa, mitä julkisista lähteistä voidaan jo hakea, millä reiteillä, millaisin rajoittein ja mitä aineistoa on jo tallessa.

## 1. Rajaus ja tulkintasäännöt

Tämä on oppimisalustan tiedonhankinnan inventaario. Se ei ole tietopyyntömenettely, uusi proxyarkkitehtuuri eikä väite siitä, että kaikki dokumentoidut reitit toimivat juuri nyt.

Auditoinnissa erotetaan:

- **Dokumentoitu:** reitti tai rajoite on kuvattu oppaassa tai proxyn README:ssä.
- **Live-testattu (dokumentin mukaan):** lähdedokumentti kertoo onnistuneesta live-testistä. Testiä ei tässä auditoinnissa toistettu.
- **Osittain testattu:** vain osa reitistä, parametreista tai lähdealueista on testattu.
- **Ei varmennettu:** dokumentaatio ei anna riittävää näyttöä.
- **Aineisto repossa:** raw- tai johdannaisaineisto on jo tallennettu tähän haaraan.
- **Ei sama asia:** eri lähteiden mittarit, kaupalliset/mitatut virrat tai nimelliset/operatiiviset kapasiteetit eivät ole keskenään vaihdettavia.

Proxyopas kertoo proxyjen dokumentaation olevan havaintopohjaista; päivämäärä ei ole toimintatakuu. Proxyn olemassaolo tai HTTP 200 ei yksin todista vastauksen oikeellisuutta, kattavuutta tai ajantasaisuutta.

## 2. Kyvykkyysmatriisi

| Proxy / lähde | Julkinen sisältö ja käyttötarkoitus | Reitti / haku | Rajoitteet ja ansat | Dokumentoitu tila |
|---|---|---|---|---|
| `aci-fingrid-proxy` | Fingrid: kulutus, tuotanto, tuuli, CHP, rajavirrat, säätömarkkina | GET `?ds=&start=&end=&size=`; dataset-ID ratkaisee suureen | Enintään 400 riviä/kutsu; peräkkäiset haut, vähintään 1,8 s; 429 voi tulla HTTP 200 -rungossa; `page` ei välity; DS 105 palauttaa vakionollaa; monivuotiset haut eivät toimi proxyllä | Käytössä PROXYOPASin mukaan; parametrit testattu 29.8.2026, rajoitteet 21.9.2026. Proxyn oma README/repo ei ollut tässä tarkastuksessa saatavilla. |
| `aci-entsoe-proxy` | ENTSO-E: day-ahead-hinnat, tuotanto, fyysiset rajavirrat, kapasiteetti, siirto- ja tuotantokeskeytykset, vesivarannot | `/day-ahead-price`, `/wind-generation`, `/generation-by-type`, `/cross-border-flow`, `/transmission-unavailability`, `/generation-unavailability`, `/balance` | API-token; FI-hinta 15 min 1.10.2025 alkaen, aiemmin 60 min; fyysinen rajavirta on eri asia kuin kaupallinen siirto; rajavirta tekee kaksi suuntapyyntöä; A78/A80 sivutus ja revisiot huomioitava; A11:n harvat Point-elementit täydennetään proxyn carry-forward-logiikalla | README on vanhentunut ja ristiriidassa integraatiosuunnitelman kanssa. `tools/entsoe-integration-plan.md` dokumentoi `/cross-border-flow`-reitin live-testin 24.7.2026: FI→SE1 ja SE1→FI kumpikin 96/96 pistettä 24 h ikkunassa korjauksen jälkeen. `/wind-generation` live-testattu 24.7.2026. `/generation-unavailability` live-testattu 30.11.2026; `/transmission-unavailability` live-testattu EE–LV-esimerkillä. Nykyistä deployta ei testattu tässä auditointiajossa. Uudemmat reitit lisätty 1.–2.12.2026. |
| `aci-pxweb-proxy` | Tilastokeskus StatFin ja Verohallinto | `?up=statfin|vero&p=<tietokantapolku>`; GET metatietoihin, POST PxWeb-kyselyyn | json-stat2:n `category.index` on koodi→indeksi-sanakirja, ei lista; muuttujakoodit muuttuneet 8.6.2026; tyhjä query ei kelpaa; 300 000 solun raja | Käytössä PROXYOPASin mukaan; rajapinta todettu 31.8.2026. README:tä ei saatu tässä tarkastuksessa. |
| `aci-policy-proxy` | Hankeikkuna, Eduskunta, Finlex ja Digitrafficin talvimerenkulun koosteet | `?hi=`, `?hi_since=`, `?asia=`, `?edk_search=`, `?fx=`, `?votes=`, `?meri=` | Hankeikkunan haku suodattaa vain `teksti`-kentällä; vastausobjektit sisäkkäisiä; Eduskunnan `search` järjestää eikä välttämättä suodata; MP-työhistoria itse ilmoitettua ja usein puuttuu; Digitrafficista julkaistaan vain aggregaatit | Käytössä. README dokumentoi reitit ja useita testattuja ansakohtia; Hankeikkunan kuukausikaappaus on olemassa. |
| `aci-ecb-proxy` | ECB, Eurostat, Suomen Pankki, Valtiokonttori; korot, inflaatio, valtion velka ja budjettikirjanpito | `?ecb=`, `?series=`, `?bof=`, `?vk=`, `?vkdebt=`, `?vkapi=` | Valtiokonttorin aikaraja enintään 3 vuotta; momenttitunnuksen tarkka muoto `27.01.29.`; ECB:n vanha ICP-dataflow poistunut; Eurostatin desimaalitarkkuus muuttui 2025-01 | Käytössä. README kuvaa reitit ja havaitut hiljaiset tyhjät vastaukset. |
| `aci-yva-proxy` | YVA-hankkeet, ympäristövaikutusten arviointimenettelyt | `?index=`, `?filter=`, `?project=` | HTML-jäsennin, ei vakaa API; lähdesivun muutos voi muuttaa tulosta; yksi hakija; 2.12.2026 havaittu 406 rinnakkaishaussa | Käytössä; indeksin kaappaus ja snapshot dokumentoitu. |
| `aci-avoimuus-proxy` | VTV:n Avoimuusrekisteri | `?spec=`, `?r=terms_all`, `?term_route=`, `?report=` | 403/429 ovat volyymirajoja; 403/429 jälkeen ei uutta yritystä; kevyt käyttö; sama tulos käytetään 30 vrk; massahakureitti poistettu | Käytössä, testattu 11.9.2026. Käyttöä rajoitettava erityisen tiukasti. |
| `aci-nve-proxy` | NVE-vesivarannot, SYKE-hydrologia ja Open-Meteo-historia/ERA5-tyyppinen sääaineisto | `/syke`, `/era5`, `/era5/hourly?lat=&lng=&start=&end=` | ERA5-reitti käyttää Open-Meteon oletusyhdistelmää (ERA5, ERA5-Land, ECMWF IFS), ei puhdasta ERA5:ttä; enintään 400 vrk; aikaleimat UTC:tä ilman Z-merkkiä; null-arvot aukkoja; asemahavainto ja reanalyysi pidettävä erillään | /era5/hourly testattu Kuopion koordinaateilla 2.12.2026; oppaan mukaan. README:n näkyvä versio kuvaa vain vanhempaa NVE-hydro-reittiä: dokumentaatioversioiden välinen ristiriita. |
| `aci-corine-proxy` | Sentinel Hub -johdannaiset: CORINE, NDVI, MNDWI, NDCI | `?polygon=` | TN-025-käyttöä, käyttörajoitteita ja tulosten validointia ei ole dokumentoitu riittävästi | Käytössä BEM:ssä; ei TN-025:n nykyinen tarve. |
| `aci-metsa-proxy` | Metsäkeskus WFS, Sentinel-2/Earth Search, Ryhti, Ruokavirasto | `?typeName=`, `props=`, `src=` | TN-025-käyttöä, kattavuutta ja validointia ei ole dokumentoitu riittävästi | Käytössä BEM:ssä; ei TN-025:n nykyinen tarve. |
| `aci-baltic-proxy` | Elering, ENTSOG ja Baltic Transparency Dashboard: sähkö-/kaasuvirrat, kaasupisteet, tasapainotus | `?el=`, `?el_spec=1`, `?eg=`, `?eg_points=`, `?btd=` | ENTSOG oletusraja 100 riviä ellei `limit=-1`; aikavyöhyke `WET` luotettavin; pistekoodit haettava eikä arvattava; Eleringin polut tarkistettava OpenAPI-kuvauksesta; BTD:n käyttöehdoissa ei lisenssiä näkyvissä; Viron aFRR-data puutteellista 31.8.2026 alkaen | README kertoo live-testauksesta 3.11.2026; osa Elering-polkuja ja Balticconnector-pistekoodeja varmennettu. Proxyopas merkitsee kortin puutteelliseksi. |
| `aci-transmission-proxy` | Fingridin uusi rajapinta: NTC, fyysiset ja kaupalliset virrat, siirtorajoitteet, intraday-vapaa kapasiteetti | `?ds=&start=&end=`, `?catalog=`, `?meta=`, `&raw=1` | Vaatii `FINGRID_NEW_API_KEY`; katalogihaussa noin 8 s kutsuväli; useat datasetit merkitty inactive-tilaan vaikka historialliset arvot yhä palautuvat; DS 142 tunnettu uskottavan näköisestä vanhentuneesta vakiosta | README kertoo live-testauksesta 3.11.2026. PROXYOPASin kortti on puutteellinen. Käytetään katalogia ja metatietoa ennen dataset-ID:tä. |

## 3. Muut jo olemassa olevat tiedonkeruureitit

| Reitti | Mitä se tekee | Tila ja huomio |
|---|---|---|
| FMI WFS `tieto/tools/fmi_savilahti.py` | Kuopio Savilahden havaintoasema, tuntihavainnot | Erillinen suora avoimen datan haku, ei yksi 12 proxystä. Vuoden 2024 sarja repossa 8 784 tunnin mittaisena täydennettynä johdannaisena; alkuperäinen havaintoriviarkisto ja täydennysraportti säilytetty. Interpolointi on merkittävä johdannaiseksi, ei havaintodataksi. |
| Open-Meteo / ERA5 `tieto/tools/era5_tuntisarja.py` | Säävuosien tuntisarja | Käyttää aci-nve-proxya. Ei pidä nimetä puhtaaksi ERA5-aineistoksi, koska proxyn mallivalinta on oletusyhdistelmä. |
| Fingridin uusi keruu-Worker `infra/fingrid-proxy/` | Raakavastauksen arkistointi R2:een, receipt, SHA-256 ja UTC-viipaleistus | Erillinen prototyyppi. README sanoo nimenomaisesti: ei tuotantoon, ei live-varmennettu, R2 round-trip ja Fingrid-vastauskuori/sivutus vahvistamatta. Ei korvaa käytössä olevaa legacy-proxya. |
| ENTSO-E:n suora proxykäyttö OGAS3:ssa | Hinnat, tuotanto, rajavirrat ja keskeytykset | Useita valmiita työkaluja OGAS3:ssa; README:n reittikohtainen live-status ratkaisee, mitä voidaan pitää varmennettuna. |

## 4. Aineisto, joka on jo repossa

### Varmennettuja nykyisiä aineistopaketteja

1. **Fingrid mFRR 2024, datasetit 33 ja 34**
   - Raw-tiedostot repossa ja johdannaiset kuukausiosissa.
   - Validointi: `PASS_WITH_ONE_MISSING_INTERVAL`.
   - 8 783 / 8 784 odotettua Suomen paikallisen vuoden tuntia.
   - Puuttuva tunti: 31.12.2024 21:00–22:00 UTC.
   - Ei interpolointia eikä nollatäyttöä tässä aineistossa.
   - Datasetit ovat tunnin säätöenergiaa (MWh/h), eivät vuoden 2025 jälkeisen 15 minuutin aktivoidun tehon kanssa sama suure.

2. **Kuopio Savilahti FMI 2024**
   - Täydennetty tuntisarja repossa, 8 784 riviä.
   - Lähdehavaintoja 8 776 ja lineaarisesti interpoloituja 8.
   - Alkuperäinen hakuriviarkisto, osittainen raakadata, täydennysraportti ja manifestit ovat säilytettyinä.
   - Käytettäessä erotettava havaittu ja interpoloitu osa.

3. **Rajasiirrot**
   - Hankintasuunnitelma tunnistaa Fingridin datasetit 60, 31, 55 ja 140.
   - Suunnitelma kertoo, että raw-lataukset odottavat manuaalista hankintaa tai erillistä testattua keruureittiä.
   - Näitä neljää täydellistä raw-sarjaa ei tämän tarkastuksen puunäkymässä löytynyt. Niitä ei siis käsitellä jo kerättyinä.

4. **ENTSO-E / SM-020**
   - Proxyopas viittaa OGAS3:n valmiisiin hinta- ja Itämeren työkaluihin sekä SM-020-aineistoon.
   - Tämä auditointi ei varmistanut niiden kaikkien raw-tiedostojen nykyistä sijaintia TN-025-haarassa. OGAS3:n aineistoja ei pidä merkitä TN-025-repossa oleviksi ilman tiedostotason tarkistusta.

## 5. Tärkeimmät rakenteelliset havainnot

### 5.1 Fingridillä on kaksi erillistä keruupolkua

- Käytössä oleva `aci-fingrid-proxy` on legacy-reitti, jonka käyttörajoitteet on dokumentoitu PROXYOPASissa.
- `tn-025-scenario-lab/infra/fingrid-proxy/` on uusi R2-arkistointiprototyyppi.
- Prototyypin mocked-testit eivät todista live-yhteyttä, R2-tallennusta tai sivutuksen oikeellisuutta.
- Näitä ei saa sekoittaa toisiinsa eikä prototyyppiä nimetä tuotantokelpoiseksi.

### 5.2 Rajavirtojen analyysiin on useampi täydentävä lähde

- Fingrid: datasetit 60/55 fyysisiin virtoihin, 31/140 kaupallisiin siirtoihin (suuntakonventiot ja yksiköt varmennettava metadatasta).
- ENTSO-E: A11 fyysisiin virtoihin; scheduled commercial exchange on erillinen suure.
- aci-transmission-proxy: NTC ja congestion income sekä muut siirtoverkon suureet.
- aci-baltic-proxy: Eleringin sähkö- ja kaasurajavirrat sekä ENTSOG/BTD-aineisto.
- Flow-based-laskentaa tai rajakapasiteetin sitovuutta ei voi päätellä pelkästä toteutuneesta fyysisestä virrasta tai kaupallisesta siirrosta.

### 5.3 Oppimisalustan ensimmäinen työ ei ole uuden proxykerroksen koodaus

Ensimmäinen työ on käyttää olemassa olevia reittejä lähde kerrallaan, lukea vastauksen todellinen rakenne, tallentaa raaka-aineisto ja tarkistaa:
- aikaleimat, aikavyöhyke ja rajojen inklusiivisuus;
- resoluutio, yksikkö ja suuntakonventio;
- rivimäärä, kattavuus, duplikaatit ja puuttuvat jaksot;
- lähteen revisiot ja mahdollinen hiljainen katkaisu;
- raw-vastauksen ja johdannaisen välinen jäljitettävyys.

## 6. Ehdotettu etenemisjärjestys

1. **ENTSO-E:n reittikohtainen tarkistus:** tarkista olemassa olevien reittien nykyinen live-status ja vastausmuoto; aloita A11:n FI–SE1-rajavirrasta ja rinnakkaisena A75:n FI-tuotannosta. Aiempi A11-live-testi on dokumentoitu 24.7.2026, joten kyse ei ole testaamattomasta reitistä. Uusi koe tarkistaa, toimiiko nykyinen deploy ja vastaako se odotettua rakennetta.
2. **Fingridin rajasiirtoaineisto:** tarkista dataset-ID:t katalogista ja metatiedoista; käytä ensin jo käytössä olevaa polkua tai dokumentoitua data.fingrid.fi-latausta. Älä käynnistä koko vuoden raskasta hakua ennen pientä koetta.
3. **ENTSO-E:n tuotanto- ja keskeytystiedot:** yhdistä saatavuus, toteutunut tuotanto ja rajavirrat vasta kun lähdekohtainen kattavuus on validoitu.
4. **Baltian sähkö- ja kaasudata:** käytä aci-baltic-proxya, mutta tarkista Eleringin polut OpenAPI-kuvauksesta ja ENTSOGin sivutus/aikavyöhyke.
5. **Kuopion lämpötilan ja sähköjärjestelmän yhteisanalyysi:** yhdistä FMI-havainto, sääproxy, Fingridin kulutus/tuotanto ja ENTSO-E:n markkina-/rajadata vasta yhteisen UTC-aika-akselin ja resoluutiotarkistuksen jälkeen.

Jokainen vaihe on oma oppimiskokeensa. Haku voi päättyä myös siihen, että lähde ei tarjoa riittävää tietoa tai tulos jää epävarmaksi.

## 7. Avoimet varmennukset

- `aci-fingrid-proxy`-repositorion README ja nykyinen Worker-koodi eivät olleet tässä tarkastuksessa luettavissa GitHub-yhteyden kautta. PROXYOPASin dokumentaatio on siksi toissijainen suhteessa nykyiseen lähdekoodiin.
- `aci-pxweb-proxy`-repositorion README ei ollut tässä tarkastuksessa saatavilla; PROXYOPASin reittikuvaus on käytettävissä.
- `aci-nve-proxy`-README näyttää vanhempaa reittivalikoimaa kuin PROXYOPASin 2.12.2026 tarkistettu `worker.js)-kuvaus. Lähdekoodi ja deployed Worker on sovitettava yhteen ennen toistuvaa keruuta.
- ENTSO-E:n README-status on vanhentunut: se väittää /cross-border-flow-reitin olevan testaamaton, mutta integraatiosuunnitelma dokumentoi onnistuneen live-testin 24.7.2026 (96/96 pistettä kumpaankin suuntaan). Nykyistä deployta ei voitu tässä ajossa kutsua, joten nykyhetken toimivuus jää avoimeksi.
- Proxyopas ja `proxyt.json` eivät yksin kuvaa kaikkien reittien nykyisiä parametreja, sivutusta, lisenssejä tai testikattavuutta.
- Live-testit, jotka eivät ole tämän auditoinnin aikana tehtyjä, on merkitty dokumentista peräisin oleviksi eikä tämän ajon todisteiksi.

---

**Johtopäätös:** TN-025:llä on jo käyttökelpoinen joukko julkisen tiedon hakureittejä ja joitakin valmiita aineistoja. Keskeinen puute ei ole proxyjen määrä vaan reittikohtainen varmennus, aineistojen kattavuus ja niiden välinen jäljitettävyys. Seuraava järkevä askel on pieni, rajattu live-haku olemassa olevalla reitillä — ei uuden keruujärjestelmän rakentaminen.

## 8. ENTSO-E-reitin tarkennus ja tämän ajon testiraja

Aiempi auditointiteksti nojasi liikaa aci-entsoe-proxyn README:hen. README:n tilaosio on vanhentunut suhteessa saman projektin integraatiosuunnitelmaan ja nykyiseen lähdekoodiin.

- Nykyinen src/index.js sisältää /cross-border-flow-reitityksen ja tekee kaksi A11-pyyntöä, yhden kumpaankin suuntaan.
- tools/entsoe-integration-plan.md dokumentoi 24.7.2026 tehdyn live-testin: FI→SE1 ja SE1→FI palauttivat kumpikin 96/96 varttipistettä 24 tunnin ikkunassa harvan Point-koodauksen korjauksen jälkeen.
- Sama suunnitelma dokumentoi /wind-generation-reitin live-testin. README:n yleinen tila ei siis ole luotettava nykyisen kyvykkyyden lähde.
- Proxy muodostaa tiheän aikasarjan täyttämällä ENTSO-E:n pois jättämät muuttumattomat Point-positiot edellisellä tunnetulla arvolla (carry-forward). Tämä on lähteen harvan koodauksen tulkinta, ei itsenäinen havainto. Proxy-vastauksesta ei näe alkuperäistä XML:ää eikä sen alkuperäisiä Point-elementtejä. Johdannaisen tulee säilyttää tieto tästä muunnoksesta.
- /cross-border-flow-vastauksen kaksi suuntaa ovat erillisiä sarjoja. Niitä ei saa summata tai käsitellä nettovirtana ilman erikseen määriteltyä suuntakonventiota. A11 kuvaa fyysisiä virtoja, ei kaupallisia siirtoja.

**Tämän keskustelun live-koe:** nykyisen Cloudflare Worker -osoitteen ja testiparametrien löytäminen onnistui lähdekoodista. Tämän suoritusympäristön verkkoyhteys ei kuitenkaan päästänyt workers.dev-osoitteeseen (selaintyökalu ilmoitti osoitteen saavuttamattomaksi ja suora verkkoyhteys epäonnistui DNS-resoluutioon). Siksi tässä ajossa ei syntynyt uutta HTTP-vastausta eikä uutta live-testitulosta. Tätä ei merkitä proxyn virheeksi: kyse on testausympäristön rajoitteesta.

Nykyisen deployn uudelleentarkistuksen URL:t:
- Status: https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev/status
- FI–SE1, 24 h 15.1.2024 UTC: https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev/cross-border-flow?from=FI&to=SE1&periodStart=2024-01-15T00%3A00%3A00Z&periodEnd=2024-01-16T00%3A00%3A00Z
- FI:n tuotanto samalla aikavälillä: https://aci-entsoe-proxy.ruotsalainen-marko.workers.dev/generation-by-type?bzn=FI&periodStart=2024-01-15T00%3A00%3A00Z&periodEnd=2024-01-16T00%3A00%3A00Z

Näitä kutsuja ei ole tässä ajossa suoritettu. URL:t ovat testipyyntöjä, eivät tulostodisteita.
