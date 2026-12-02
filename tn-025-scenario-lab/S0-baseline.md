# TN-025 — S0: Kuopion nykyjärjestelmän baseline

**Tila:** työluonnos 0.1  
**Päiväys:** 2026-12-02  
**Rajaus:** Kuopion Energian nykyinen paikallinen sähkö- ja kaukolämpöjärjestelmä sekä siihen liittyvät tunnetut polttoainevirrat.  
**Tarkoitus:** muodostaa S1–S6-skenaarioiden yhteinen vertailutaso. Tämä ei ole kaupungin täydellinen energia- tai huoltovarmuustase.

---

## 1. Baseline-ajatus

S0 kuvaa järjestelmää ilman uusia Mustakorven datakeskushanketta, VolagHy-hanketta, Mustakorven kaasumoottorivaihtoehtoa tai uutta pienydinvoimaa.

S0:ssa on erotettava kaksi aikatasoa:

- **Toteutunut vuositaso:** viimeisin tässä työssä koottu yhtenäinen toteutunut vuosiaineisto on vuodelta 2024.
- **Toiminnallinen tilanne 2.12.2026:** vuoden 2024 jälkeen tapahtuneet muutokset merkitään erikseen. Vuoden 2024 lukuja ei esitetä sellaisinaan vuoden 2026 käyttötilana.

Ensimmäinen baseline on vuositasoinen inventaario. Se ei vielä osoita kriittisen talvitunnin tehoa, polttoaineiden toimitusvarmuutta eikä tuntikohtaista lämpönielua. Näitä varten tarvitaan tunti- ja laitostasoinen aineisto.

## 2. Järjestelmäraja

Tähän S0-versioon sisällytetään:

1. Kuopion Energian kaukolämmön tuotanto ja myynti.
2. Haapaniemen voimalaitoskokonaisuus, mutta Haapaniemi 2 ja 3 eritellään, kun laitostason tiedot saadaan.
3. Sähköntuotanto, sähkön hankinta ja sähkökattila.
4. Paikalliset biokaasu- ja polttoainevirrat siltä osin kuin ne syöttävät Kuopion Energian tuotantoa.
5. Pitkälahti erillisenä lämpötuotannon ja aiemman sähköntuotannon kohteena.

S0 ei vielä sisällä koko Kuopion kaupungin kaikkien kiinteistöjen, teollisuuden ja liikenteen energiankäyttöä. Kuopion sähköverkon huipputeho kirjataan kontekstimuuttujaksi, ei Kuopion Energian tuotannon tai kaukolämmön kysynnän korvikkeeksi.

## 3. Vuoden 2024 toteutunut vuositaso

Lähde: Kuopion Energia, vuoden 2024 vuosiraportti. Raportin taulukkoarvot on siirretty TN-025:n aineistoinventaarioon. Raportin konsolidointiraja ja eri kaavioiden väliset pienet erot on säilytettävä näkyvissä; lukuja ei pidä yhdistellä eri taulukoista ilman rajauksen tarkistusta.

| Suure | Vuoden 2024 arvo | Yksikkö | Tietoluokka | Huomio |
|---|---:|---|---|---|
| Kaukolämmön tuotanto | 1 015,6 | GWh | O | Raportin ilmoittama tuotanto |
| Kaukolämmön myynti | 942,2 | GWh | O | Raportin taulukkoarvo |
| Sähkön bruttotuotanto | 247,9 | GWh | O* | Energiatasekaavion CHP-bruttotuotanto |
| Sähkön tuotanto verkkoon | 195,7 | GWh | O | Taulukon tuotantoluku ja energiatasekaavion verkkoon siirtyvä sähkö |
| CHP:n sähköomakäyttö | 52,2 | GWh | O* | Energiatasekaavion erotus bruttotuotannon ja verkkoon siirtyvän tuotannon välillä |
| Sähkön osto | 14,7 | GWh | O | Raportin taulukkoarvo |
| Sähkön hankinta / myynti | 210,4 | GWh | O | Taulukossa sekä sähkön hankinta- että myyntirivillä; ei tuotannon bruttoluku |
| Polttoaineiden käyttö | 1 284,4 | GWh | O | Raportin taulukkoarvo; polttoainelajit eritellään alla |

**Tasehuomio:** tuotannon 1 015,6 GWh ja myynnin 942,2 GWh erotusta 73,4 GWh ei nimetä sellaisenaan häviöksi. Energiatasekaavio erittelee pääverkon verkostohäviöiksi 77,3 GWh, erillisverkkojen häviöiksi 0,9 GWh ja öljylämpökeskusten lämpöpäästöksi 2,1 GWh. Kaavion verkkoon tuotetun lämmön (1 016,1 GWh) ja taulukon lämmöntuotannon (1 015,6 GWh) välillä on 0,5 GWh ero; myyntiluvut ovat 942,0 ja 942,2 GWh. Erot säilytetään lähdekohtaisina.

Sähkön taulukkoarvo 195,7 GWh on verkkoon siirtyvä tuotanto, ei CHP:n bruttotuotanto. Energiatasekaavio ilmoittaa bruttotuotannoksi 247,9 GWh ja CHP:n omakäytöksi 52,2 GWh. Tämä täsmää: 247,9 − 52,2 = 195,7 GWh. Kun ostosähkö 14,7 GWh lisätään verkkoon siirtyvään tuotantoon, saadaan 210,4 GWh, joka on taulukon sähkön hankinta/myynti.

*O*: taulukon arvot. *O*: kaavion erittelyt, mutta kaavion ja taulukon pienet erot on säilytettävä näkyvissä.

## 4. Tuotantolaitokset ja käyttötilan muutokset

| Kohde | Tunnettu tieto | Tila S0:ssa | Avoin tarkistus |
|---|---|---|---|
| Haapaniemi 2 | Käyttöönotto 1982; poistumaksi on ilmoitettu noin 2035; sähkötehon työarvio noin 65 MW | Käytössä baseline-ajankohdan lähtökohtana, poistuma erillisenä tulevana muutoksena | Nettoteho, lämpöteho, käytettävyys, polttoainerajat ja jatkamisen tekninen arvio |
| Haapaniemi 3 | Jatkaa tuotantojärjestelmän osana | Nykyjärjestelmän osa | Laitoskohtainen teho, tuotanto, polttoainejakauma ja käytettävyys |
| Sähkökattila | 60 MW sähkötehoa ja noin 60 MW lämpötehoa; vastaanotettu koekäytön jälkeen 10.6.2026 | Nykyinen lämpöjärjestelmän joustoresurssi | Tuntikäyttö, toteutunut vuosienergia, liittymän hetkellinen tehoraja ja lämpöakun MWh/MW |
| Pitkälahti | Biokaasumoottorin sähköntuotanto päättyi 31.5.2026; uusi noin 4 MW:n lämpökattila tuottaa arviolta 3–4 MW lämpöä | Ei enää sähköntuotantolaitos S0:n 2.12.2026 käyttötilassa; lämpökattila mukana | Kattilan toteutunut käyttö, hyötysuhde ja biokaasun kulutus |
| Lämpövarasto | Kuopion Energian sähkökattilaan liittyvä lämpöakku on mainittu | Olemassaolo kirjataan, kapasiteettia ei aseteta | MWh, lataus-/purkuteho, lämpötilatasot ja käyttöstrategia |

Haapaniemi 2:n noin 65 MW sähkötehoa käytetään tässä vain alustavana nimellistehon työarviona. Sitä ei saa käsitellä varmana nettotehona tai kriittisen tunnin toimituskykynä.

Pitkälahden sähköntuotannon päättymisen jälkeen Gasumin biokaasun paikallinen käyttö on siirtynyt lämpökattilaan. Gasumin toimitussopimuksen on ilmoitettu jatkuvan 31.5.2029 asti. Tämä on toimitussuhteen aikaraja, ei näyttö kaasun täydestä vuosittaisesta määrästä tai kattilan käyttöasteesta.

## 5. Vuoden 2024 polttoainejakauma

Kuopion Energian vuoden 2024 vastuullisuusraportin taulukon polttoainerivit:

| Polttoaine | 2024 | Yksikkö | Tietoluokka | Huomio |
|---|---:|---|---|---|
| Öljy Haapaniemi | 4,3 | GWh | O | Laitoskohtainen raporttirivi |
| Kivihiili | 0,1 | GWh | O | Varapolttoaine; toteutunut käyttö raportin mukaan |
| Turve | 210,2 | GWh | O | Ei uusiutuva; erotettava nopeasti uusiutuvista polttoaineista |
| Puupolttoaineet | 1 027,6 | GWh | O | Pääosa polttoainekäytöstä |
| Lämpökeskusten öljy | 18,9 | GWh | O | Erilliset lämpökeskukset |
| Biokaasu | 23,3 | GWh | O | Raportin konsernitason kokonaisluku |
| **Yhteensä** | **1 284,4** | **GWh** | **O** | Rivit summautuvat raportin kokonaismäärään |

Polttoainejakauman tärkeä tulkinta: yli 80 % biopolttoaineita ei tarkoita, että koko järjestelmän polttoainehuolto olisi kotimaista tai kriisissä automaattisesti saatavilla. Raportin mukaan kotimaisuusaste oli 98,2 % vuonna 2024; toimitusketjujen, varastojen ja kuljetuskapasiteetin kesto on erillinen S0-syöte.

## 6. Paikalliset polttoainevirrat

| Virta | Tunnettu tieto | Baseline-käsittely |
|---|---|---|
| Gasum Kuopio | Biokaasulaitoksen kapasiteetiksi on ilmoitettu noin 35 GWh/v; kaasu toimitetaan paikallisesti Kuopion Energian tuotantoon | Kapasiteetti ei ole toteutunut tuotanto. Vuoden 2026 käyttö Pitkälahden lämpökattilassa erotetaan aiemmasta moottorikäytöstä |
| Suomen Lantakaasu / Kiuruvesi | Noin 125 GWh/v LBG-tuotantokapasiteettia koskeva hankekokonaisuus | Ei kirjata Kuopion Energian käytettävissä olevaksi polttoaineeksi ilman toimitusnäyttöä |
| Kiuruveden CO₂-talteenotto | Rahoitettu suunniteltu kapasiteetti 17 500 t/v | Ei nykyinen toteutunut CO₂-virta eikä automaattisesti Sataman käytettävissä |
| Haapaniemen polttoaineet | Vuoden 2024 raportin polttoaineiden kokonaiskäyttö 1 284,4 GWh | Polttoainelajit, laitoksittainen kohdistus ja varastot täydennettävä raportin taulukoista |

Samaa biokaasu- tai biometaanierää ei saa kirjata useaan käyttökohteeseen. Kapasiteetti, toteutunut tuotanto, sopimuksilla sidottu määrä ja vapaa määrä pidetään erillisinä kenttinä.

## 7. Sähköverkon konteksti

Kuopion sähköverkon vuoden 2024 huipputehoksi on aiemmin kirjattu 121,17 MW. Tämä kuvaa jakeluverkon mitattua huippua kyseisellä rajauksella. Se ei ole koko Kuopion kaupungin kaikkien sähkönkäyttäjien täydellinen kuormitusprofiili eikä Kuopion Energian tuotannon mitoitusarvo.

S0:n sähköpuolen puuttuvat keskeiset tiedot:
- tuntikohtainen Kuopion alueen kulutus ja tuotanto;
- Haapaniemen laitosten nettosähköteho ja omakäyttö;
- sähkökattilan tuntikäyttö ja markkinakytkentä;
- verkon siirtorajoitteet ja liittymäkapasiteetit;
- sähkön tuonnin ja viennin tuntikohtainen määrä.

## 8. Mitä S0:sta voidaan jo sanoa — ja mitä ei

### Voidaan sanoa

- Vuonna 2024 Kuopion Energian raportoitu kaukolämmön tuotanto oli noin 1,016 TWh ja myynti noin 0,942 TWh.
- Raportoitu sähköntuotanto oli 195,7 GWh ja sähkön hankinta 14,7 GWh.
- Raportoitu polttoaineiden käyttö oli 1 284,4 GWh.
- Pitkälahden biokaasumoottorin sähköntuotanto on päättynyt 31.5.2026; kohteessa on tämän jälkeen lämpökattila.
- Haapaniemi 2:n suunniteltu poistuma noin 2035 on S0:n tulevaisuuden vertailussa olennainen muutos.
- Sähkökattila tarjoaa lämpöjärjestelmään sähköön perustuvaa käyttöjoustoa, mutta sen toteutunutta joustoa ei voi päätellä nimellistehosta.

### Ei voida vielä sanoa

- Kuinka monta megawattia Kuopio pystyy varmasti tuottamaan sähköä kylmänä, vähätuulisena tuntina.
- Kuinka monta vuorokautta paikallinen polttoainevaranto ylläpitää tuotantoa.
- Kuinka paljon sähkökattila todella joustaa sähkömarkkinan tai huoltovarmuuden kannalta.
- Kuinka suuri osa kaukolämmön tuotannosta on korvattavissa sähkökattilalla eri lämpötiloissa ja käyttötilanteissa.
- Kuinka paljon lämpöä voidaan siirtää, varastoida tai vastaanottaa kesällä.
- Kuinka suuri osa polttoaineiden vuoden 2024 kokonaiskäytöstä on edelleen käytössä vuoden 2026 käyttötilassa.

## 9. Seuraavat tietopyynnöt ja laskennan porttiehdot

S0:n ensimmäinen laskentaversio voidaan lukita vasta, kun seuraavat tiedot on joko saatu tai merkitty eksplisiittisesti avoimiksi:

1. Haapaniemi 2 ja 3: erilliset netto- ja lämpötehot, vuosituotanto, omakäyttö, polttoaineet ja käytettävyys.
2. Kuopion Energian vuoden 2024 polttoainetaulukon laitostason erittely sekä mahdollinen vuoden 2025/2026 päivitys.
3. Sähkökattila: tuntikäyttö, vuosienergia, hyötysuhde ja liittymän tehoraja.
4. Lämpövarasto: energiasisältö, lataus-/purkuteho ja käyttörajoitteet.
5. Kaukolämmön tuntikuorma tai vähintään kuukausi-/lämpötilaluokiteltu kuormaprofiili.
6. Pitkälahden uuden lämpökattilan toteutunut biokaasun kulutus ja tuotanto.
7. Paikallisten polttoaineiden varastot, toimitusvarmuus ja sopimuksilla sidotut määrät.
8. Sähkön tuntitase ja verkon rajoitteet.

**S0:n laskentaperiaate:** jos näitä tietoja ei saada, ensimmäinen ajo esitetään vuositasoisena inventaariona ja erillisinä kapasiteettirajoitteina. Puuttuvia tuntiprofiileja ei generoida näennäisen tarkkoina oletuksina.

---

## 10. Lähde- ja provenance-rekisteri

Tässä luonnoksessa käytetyt arvot on siirretty TN-025:n aiemmasta lähdeinventaarioista. Seuraavassa tarkistuskierroksessa jokaiselle arvolle lisätään suora lähde-URL, sivu/taulukko, julkaisu- tai mittauspäivä ja mahdollinen laskentamuunnos.

| Lähdeavain | Aineisto | Käyttö |
|---|---|---|
| SRC-KUE-2024 | [Kuopion Energia, Vastuullisuusraportti 2024, s. 15 ja 30–31](https://www.kuopionenergia.fi/wp-content/uploads/2025/06/KuopionEnergia_vastuullisuusraportti_2024.pdf) | Tuotanto-, sähkö-, lämpö- ja polttoaineluvut; taulukon ja Sankey-kaavion rajaukset |
| SRC-HPN-UNITS | [Kuopion kaupungin SaVE-loppuraportti, s. 18](https://www.kuopio.fi/uploads/sites/2/2024/06/save_loppuraportti.pdf) | Haapaniemi 2/3:n vanhemmat tekniset nimellistehot; ei nykyisen nettotehon vahvistus |
| SRC-KUE-PLANTS | [Kuopion Energia, voimalaitokset ja lämpökeskukset](https://www.kuopionenergia.fi/yritys/tuotanto-ja-jakelu/voimalaitokset-ja-lampokeskukset/) | Nykyinen laitosrakenne, polttoainekuvaus ja kaukolämpöakku; sivulla Pitkälahden moottorilaitoksen tieto on vanhentunut 1.6.2026 tiedotteen jälkeen |
| SRC-KUE-PITKALAHTI-2026 | [Kuopion Energian 1.6.2026 tiedote](https://www.kuopionenergia.fi/ajankohtaista/pitkalahden-sahkontuotanto-paattyy-biokaasun-hyodyntaminen-jatkuu-kaukolammossa/) | Moottorin sähköntuotannon päättyminen ja uuden noin 4 MW kattilan käyttöönotto; 3–4 MW lämpöteho |
| SRC-KUE-BOILER-2026 | [Kuopion Energian 10.6.2026 tiedote](https://www.kuopionenergia.fi/ajankohtaista/sahkokattila-monipuolistaa-kaukolammon-tuotantoa-joustavuus-lisaantyy-polttoaineiden-kaytto-vahenee/) | 60 MW sähkökattila ja kaukolämpöakun yhteiskäyttö |
| SRC-KUOPIO-GRID-2024 | Kuopion Energian vuoden 2024 vastuullisuusraportti, s. 15 | Jakeluverkossa siirretty energia ja 121,17 MW huipputeho |

Lähdeavaimet ovat toistaiseksi sisäisiä tunnisteita, eivät itsenäisiä lähdeviitteitä. Niitä ei saa tulkita valmiiksi lähdeketjuksi.


## 11. Lähdetarkistuksen tulokset 2.12.2026

1. Vuoden 2024 taulukossa 210,4 GWh on sähkön hankinta/myynti; 195,7 GWh on sähköntuotanto verkkoon ja 14,7 GWh ostosähkö. Energiatasekaavio ilmoittaa lisäksi CHP-bruttotuotannon 247,9 GWh ja CHP:n omakäytön 52,2 GWh. Näin 195,7 GWh ei ole bruttotuotanto.
2. Taulukon lämpötuotanto 1 015,6 GWh ja Sankey-kaavion verkkoon tuotettu lämpö 1 016,1 GWh eivät ole täysin samat. Kaavion pääverkon häviöt 77,3 GWh ja myynti 942,0 GWh eivät yksin täsmää verkkoon tuotettuun 1 016,1 GWh:oon; lisäksi kaaviossa on muita lämpövirtoja. Taseen erot jäävät näkyviin.
3. Taulukon polttoainerivit summautuvat täsmälleen 1 284,4 GWh:iin. Sankey-kaavion polttoaineiden kokonaismäärä on 1 286,3 GWh, joten kaavio ja taulukko eroavat 1,9 GWh. Tätä eroa ei korjata omalla oletuksella.
4. Haapaniemi 2:n ja 3:n 70/200 MW ja 50/100 MW ovat kaupungin vanhemman teknisen aineiston nimellisiä tuotantolukuja. Nykyinen verkkosivu ei julkaise yksikkökohtaisia nykytehoja. Niitä ei siksi käytetä vielä luotettavan nettotehon laskennassa.
5. Sähkökattila on otettu vastaan koekäytön jälkeen 10.6.2026. Sen 60 MW sähköteho on merkittävä uusi sähkökuorma ja samalla 60 MW lämpötehon joustava tuotantoresurssi, mutta vain silloin kun sähkö, lämpönielu ja lämpöakun kapasiteetti sallivat käytön.
6. Kuopion Energian yleinen voimalaitossivu listaa edelleen Pitkälahden moottorivoimalaitoksen sähköä ja lämpöä tuottavana yksikkönä. Tätä kohtaa ei käytetä nykytilan lähteenä, koska yhtiön erillinen 1.6.2026 tiedote kertoo sähköntuotannon päättyneen 31.5.2026.
