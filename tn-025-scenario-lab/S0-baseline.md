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
| Sähkön tuotanto | 195,7 | GWh | O | Raportin taulukkoarvo; ei pidä nimetä bruttotuotannoksi ilman erillistä vahvistusta |
| Sähkön hankinta | 14,7 | GWh | O | Raportin taulukkoarvo |
| Sähkön kokonaishankinta | 210,4 | GWh | A | 195,7 + 14,7; raportin esittämä kokonaismäärä |
| Polttoaineiden käyttö | 1 284,4 | GWh | O | Raportin taulukkoarvo |

**Tasehuomio:** tuotannon ja myynnin erotusta 73,4 GWh ei nimetä sellaisenaan lämpöhäviöksi. Verkon oma käyttö, mittausrajat ja raportin eri esitystapojen erot on tarkistettava. Raportin lämpökaavion ja taulukon välillä on aiemmin havaittu pieniä täsmäytyseroja. S0 ei väitä lämpö- tai polttoainetaseen olevan täysin suljettu.

Sähköntuotannon 195,7 GWh ja sähkön hankinnan 14,7 GWh summa vastaa 210,4 GWh:n kokonaishankintaa. Sähkön bruttotuotannon ja laitosten omakäytön erittelyä ei ratkaista tällä taulukolla.

## 4. Tuotantolaitokset ja käyttötilan muutokset

| Kohde | Tunnettu tieto | Tila S0:ssa | Avoin tarkistus |
|---|---|---|---|
| Haapaniemi 2 | Käyttöönotto 1982; poistumaksi on ilmoitettu noin 2035; sähkötehon työarvio noin 65 MW | Käytössä baseline-ajankohdan lähtökohtana, poistuma erillisenä tulevana muutoksena | Nettoteho, lämpöteho, käytettävyys, polttoainerajat ja jatkamisen tekninen arvio |
| Haapaniemi 3 | Jatkaa tuotantojärjestelmän osana | Nykyjärjestelmän osa | Laitoskohtainen teho, tuotanto, polttoainejakauma ja käytettävyys |
| Sähkökattila | 60 MW lämpötehoa; käyttöönotettu ennen tarkastelujaksoa | Nykyinen lämpöjärjestelmän joustoresurssi | Tuntikäyttö, sähkötehon toteuma, käyttötunnit ja lämpövaraston tiedot |
| Pitkälahti | Biokaasumoottorin sähköntuotanto päättyi 31.5.2026; uusi noin 4 MW:n lämpökattila tuottaa arviolta 3–4 MW lämpöä | Ei enää sähköntuotantolaitos S0:n 2.12.2026 käyttötilassa; lämpökattila mukana | Kattilan toteutunut käyttö, hyötysuhde ja biokaasun kulutus |
| Lämpövarasto | Kuopion Energian sähkökattilaan liittyvä lämpöakku on mainittu | Olemassaolo kirjataan, kapasiteettia ei aseteta | MWh, lataus-/purkuteho, lämpötilatasot ja käyttöstrategia |

Haapaniemi 2:n noin 65 MW sähkötehoa käytetään tässä vain alustavana nimellistehon työarviona. Sitä ei saa käsitellä varmana nettotehona tai kriittisen tunnin toimituskykynä.

Pitkälahden sähköntuotannon päättymisen jälkeen Gasumin biokaasun paikallinen käyttö on siirtynyt lämpökattilaan. Gasumin toimitussopimuksen on ilmoitettu jatkuvan 31.5.2029 asti. Tämä on toimitussuhteen aikaraja, ei näyttö kaasun täydestä vuosittaisesta määrästä tai kattilan käyttöasteesta.

## 5. Paikalliset polttoainevirrat

| Virta | Tunnettu tieto | Baseline-käsittely |
|---|---|---|
| Gasum Kuopio | Biokaasulaitoksen kapasiteetiksi on ilmoitettu noin 35 GWh/v; kaasu toimitetaan paikallisesti Kuopion Energian tuotantoon | Kapasiteetti ei ole toteutunut tuotanto. Vuoden 2026 käyttö Pitkälahden lämpökattilassa erotetaan aiemmasta moottorikäytöstä |
| Suomen Lantakaasu / Kiuruvesi | Noin 125 GWh/v LBG-tuotantokapasiteettia koskeva hankekokonaisuus | Ei kirjata Kuopion Energian käytettävissä olevaksi polttoaineeksi ilman toimitusnäyttöä |
| Kiuruveden CO₂-talteenotto | Rahoitettu suunniteltu kapasiteetti 17 500 t/v | Ei nykyinen toteutunut CO₂-virta eikä automaattisesti Sataman käytettävissä |
| Haapaniemen polttoaineet | Vuoden 2024 raportin polttoaineiden kokonaiskäyttö 1 284,4 GWh | Polttoainelajit, laitoksittainen kohdistus ja varastot täydennettävä raportin taulukoista |

Samaa biokaasu- tai biometaanierää ei saa kirjata useaan käyttökohteeseen. Kapasiteetti, toteutunut tuotanto, sopimuksilla sidottu määrä ja vapaa määrä pidetään erillisinä kenttinä.

## 6. Sähköverkon konteksti

Kuopion sähköverkon vuoden 2024 huipputehoksi on aiemmin kirjattu 121,17 MW. Tämä kuvaa jakeluverkon mitattua huippua kyseisellä rajauksella. Se ei ole koko Kuopion kaupungin kaikkien sähkönkäyttäjien täydellinen kuormitusprofiili eikä Kuopion Energian tuotannon mitoitusarvo.

S0:n sähköpuolen puuttuvat keskeiset tiedot:
- tuntikohtainen Kuopion alueen kulutus ja tuotanto;
- Haapaniemen laitosten nettosähköteho ja omakäyttö;
- sähkökattilan tuntikäyttö ja markkinakytkentä;
- verkon siirtorajoitteet ja liittymäkapasiteetit;
- sähkön tuonnin ja viennin tuntikohtainen määrä.

## 7. Mitä S0:sta voidaan jo sanoa — ja mitä ei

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

## 8. Seuraavat tietopyynnöt ja laskennan porttiehdot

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

## 9. Lähde- ja provenance-rekisteri

Tässä luonnoksessa käytetyt arvot on siirretty TN-025:n aiemmasta lähdeinventaarioista. Seuraavassa tarkistuskierroksessa jokaiselle arvolle lisätään suora lähde-URL, sivu/taulukko, julkaisu- tai mittauspäivä ja mahdollinen laskentamuunnos.

| Lähdeavain | Aineisto | Käyttö |
|---|---|---|
| SRC-KUE-2024 | Kuopion Energia, vuoden 2024 vuosiraportti | Vuositason tuotanto-, hankinta- ja polttoaineluvut |
| SRC-KUE-PITKALAHTI-2026 | Kuopion Energian 1.6.2026 tiedote Pitkälahden muutoksesta | Moottorin sähköntuotannon päättyminen ja uuden lämpökattilan käyttöönotto |
| SRC-GASUM-KUOPIO | Gasum Kuopion biokaasulaitoksen tiedot ja toimitussopimus | Biokaasun kapasiteetti ja toimitusraami |
| SRC-KUOPIO-ENERGY-BOILER | Kuopion Energian sähkökattilaa koskeva aineisto | 60 MW lämpöteho ja käyttöjärjestely |
| SRC-KUOPIO-GRID-2024 | Kuopion Sähköverkon vuoden 2024 huipputehotieto | Alueellisen sähköverkon konteksti |

Lähdeavaimet ovat toistaiseksi sisäisiä tunnisteita, eivät itsenäisiä lähdeviitteitä. Niitä ei saa tulkita valmiiksi lähdeketjuksi.
