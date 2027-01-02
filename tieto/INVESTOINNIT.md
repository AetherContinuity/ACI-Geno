# Investoinnit: hakemisto ja säävarman tuotannon rekisteri

**Perustettu 15.12.2026** (Marko: "olemme varsin monta kertaa hakeneet tulevat investoinnit"). Ylläpitäjä: Claude-istunnot.

**Sääntö:** investointeja, kapasiteettia tai hankkeita koskevassa kysymyksessä luetaan ensin tämä tiedosto. Uusi löydös
kirjataan tänne lähteineen ja tarkistuspäivineen samassa PR:ssä, jossa sitä käytetään. Keskusteluun jäävä luku ei ole
tallennettu. Lähteetön luku merkitään [?] eikä sitä käytetä johtopäätöksessä.

**Aikasarjasääntö (15.12.2026):** usein toistuvat luvut (liittymissopimukset, liityntäkyselyt, tarvearviot) kirjataan
aikasarjana: päivä, luku, määritelmä, lähde. Uusi luku lisätään uutena rivinä, ei korvaa vanhaa. Johtopäätöksessä
käytetään vain riviä, jonka määritelmä sopii kysymykseen, ja luku esitetään aina päivän ja määritelmän kanssa.

Tila-asteikko: **käytössä** > **rakenteilla** > **FID** (lopullinen investointipäätös) > **luvitus/YVA** > **esisuunnittelu** > **lopetettu**.

## 1. Hakemisto: missä muu investointitieto on

| Aineisto | Paikka | Sisältö | Päivitetty |
|---|---|---|---|
| Kulutuksen liityntäsuppilo (Fingrid) | ogas3 `data/q015/` (+ `ennakkorekisteroinnit/verkko-ennakko/q015.md`) | liityntäkyselyt, liittymissopimukset, toteutuneet liitynnät 2022–2026; lukittu Q-015 | 14.12.2026 |
| Verohyvityshankkeet (P2X, teollisuus, varastot) | sivuston repo `tools/data/ekasvu/hankkeet-2026-11-17.md` | 40 hanketta, teho, tila, lähde rivikohtaisesti | 17.11.2026 |
| YVA-hankkeet | ogas3 `snapshots/yva-rekisteri.json` (kuukausikaappaus) | 785 hanketta (1.10.2026); päivittyy 1.1.2027 | 1.10.2026 |
| Datakeskushankkeet | `tieto/analyysit/datakeskukset-2026/` | 19 YVA-datakeskusta, MW, kaasuluokka, sitoumustarve HE 354/2026 | 15.12.2026 |
| Voimalaitosrekisteri (kaikki koot) | `tieto/analyysit/kapasiteettirekisteri/` (Energiavirasto, ensisijainen; ENTSO-E A71 ≥ 100 MW toissijainen) | säävarma 15 634 MW maksimi, 1 027 MW käyttövalmiudesta poistettu (22.5.2026); A71 ei näytä sulkemisia | 15.12.2026 |
| Kuopion hankkeet (Satama, SMR, VolagHy, Mustakorpi) | `tn-025-scenario-lab/S0-*`, `S1-*` | nimellistehot, YVA-tila, polttoainevarastot | 12/2026 |

## 2. Säävarma tuotanto Suomessa (uusi kapasiteetti)

| Hanke | Sijainti | MW | Tila | Päivä | Lähde | Tarkistettu |
|---|---|---|---|---|---|---|
| Tornion Voima / EPV, kaasumoottorit | Tornio, Röyttä (Outokummun tehdasalue) | 43 | **käytössä** | aloitti 4/2026 | Yle 74-20220675; Yle 74-20234287; Vaasan Sähkö (FID-tiedote) | 15.12.2026 |
| EPV Energia, kaasumoottorit | Lappeenranta, Mertaniemi | 40–45 (Wärtsilä: 43, 4 × 34SG) | **FID** 7/2026; Wärtsilä-tilaus Q4/2026 | – | Lappeenrannan Energia; Äänekosken Energia 25.9.2026; Wärtsilä 12.11.2026 | 15.12.2026 |
| Suomen Voima, kaasumoottorit | Kotka, Mussalo | noin 40 (laajennus noin 80) | esisuunnittelu → luvitus; FID luvituksen jälkeen | 15.6.2026 | suomenvoima.fi | 15.12.2026 |
| Kuopion Energia, Satama (moottorit) | Kuopio | 200 (nimellinen) | YVA; LNG-varasto noin 49–54 h | – | `tn-025-scenario-lab/S1-kolme-testiä.md` | 12/2026 |

**Summa:** uusi säävarma kapasiteetti, jolla on FID tai joka on käytössä: **noin 83–88 MW** (Tornio + Lappeenranta). Tämä on
yhdenmukainen Keskisuomalaisen pääkirjoituksen (27.11.2026) lähteettömän luvun "alle 100 MW" kanssa; luku on nyt johdettu
hankkeista. [T] Listaus voi olla puutteellinen: haettu 15.12.2026 yhdellä laajalla haulla; puuttuvat hankkeet lisätään.

## 3. Olemassa olevan kapasiteetin muutokset

| Laitos | Muutos | Päivä | Lähde | Tarkistettu |
|---|---|---|---|---|
| Meri-Pori (Fortum, hiili) | tilapäinen paluu markkinoille alkuvuonna 2027; ei päättymispäivää; ollut Huoltovarmuuskeskuksen kriisireservissä 2026 loppuun | – | Fingrid, sähkön riittävyys talvikaudella 2026–2027; ACER ERAA 2025 Annex Ig (FI-kommentti) | 15.12.2026 |
| ENTSO-E A71 -rekisteri | listaa 2026 yhä suljetut Hanasaaren (210), Salmisaaren (155) ja Martinlaakson (167) = vähintään 532 MW | 15.12.2026 | `tieto/analyysit/kapasiteettirekisteri/README.md` | 15.12.2026 |
| Haapaniemi 2 (Kuopion Energia) | poistuma noin 2035; käyttöiän jatko skenaariomuuttuja | – | `tn-025-scenario-lab/S0-baseline.md` | 12/2026 |

### 3.1 Päästökaupan laitokset, joiden päästöt ovat loppuneet (ehdokaslista, 16.12.2026)

`tieto/analyysit/ets-eutl/sulkemiset.py` → `sulkemiset-fi.json`: EUTL-paketin (Zenodo 24013118) suomalaiset sellu-, paperi- ja
polttolaitokset, joiden lupa on peruttu tai todennetut päästöt loppuneet ennen vuotta 2025. 120 laitosta (poltto 102,
sellu ja paperi 18).

**Tämä ei ole sulkemisrekisteri.** Tunnuksen päästöjen loppuminen voi tarkoittaa sulkemista, lupien yhdistämistä toiseen
tunnukseen tai siirtymää biopolttoaineeseen (biopolttoaineen päästöt eivät näy). Esim. listalla on toiminnassa olevia
tehtaita, joiden luvat on ilmeisesti yhdistetty. Jokainen rivi tarkistetaan laitoskohtaisesta lähteestä ennen käyttöä.

Suurimmat ehdokkaat 2018 jälkeen (huippupäästö ≥ 50 000 t CO₂); kuusi suurinta tarkistettu 16.12.2026:

| Laitos | Paikkakunta | Viimeinen päästövuosi | Lupa peruttu | Huippupäästö t | Tarkistus |
|---|---|---|---|---|---|
| Hanasaari B | Helsinki | 2023 | 16.5.2023 | 1 501 492 | **suljettu** 1.4.2023 (Helsingin kaupunki; Helen 31.3.2023) |
| Kristiinan voimalaitos | Kristiinankaupunki | 2020 | 12.3.2021 | 1 393 806 | **suljettu**, hiili- ja öljylauhdelaitosten purku alkoi 6/2020 (PVO 2.6.2020) |
| Haapaveden voimalaitos | Haapavesi | 2020 | 7.5.2021 | 989 090 | **suljettu**: turvelauhdelaitos, tehoreservissä 7/2017–6/2020; alueesta käytetään nimeä "entinen turvevoimalaitos" (Kaleva, NordFuel) |
| Veitsiluodon tehtaat | Kemi | 2022 | 25.4.2023 | 433 313 | **suljettu**: sellu- ja paperitehdas, viimeinen paperikone pysäytettiin 2021 (Yle); saha suljettu myöhemmin (Kaleva) |
| Vuosaaren A-voimalaitos | Helsinki | 2021 | – | 425 105 | **ei vahvistettu**: Helenin sivu listaa yhä A- (1991) ja B-laitoksen (maakaasu); tunnus todennäköisesti yhdistetty |
| Kaipolan paperitehdas | Jämsä | 2021 | 4.3.2022 | 139 060 | **suljettu** joulukuun puoliväliin 2020 mennessä (UPM 15.10.2020); tehdasalueella oma voimalaitos |
| Porin tehdas | Pori | 2020 | 8.3.2022 | 270 092 | tarkistamatta |
| Titaanidioksiditehdas | Pori | 2018 | 23.9.2019 | 97 472 | tarkistamatta |

Kaksi seitsemästä tarkistetusta ei ole sulkemisia (Vuosaari A; aiemmin havaittu Kirkniemi, Jämsänkoski). Ehdokaslistaa ei siksi
käytetä sellaisenaan.

Tontin uusi käyttö: Summan tehdas (Hamina; päästöt loppuivat 2008, lupa peruttu 26.3.2010) → Googlen datakeskus 2009
(ACI, Beyond Investment, viite 44). Muita ei ole tarkistettu.

## 4. Tarve ja ennusteet (vertailuluvut)

| Luku | Lähde | Taso |
|---|---|---|
| Noin 1 000 MW säävarmaa kapasiteettia vuosikymmenen vaihteeseen | Fingrid, johdon katsaus 1.1.–30.9.2026 | ensisijainen |
| Aiempi arvio noin 800 MW uutta säätövoimaa vuoteen 2030 | Fingrid, kehitysnäkymät Q3/2026, s. 13 (alaviite 19: TEM:n työryhmän loppuraportti) | ensisijainen |
| Toteutuvaksi arvioitu uusi säätövoima vuoteen 2030: "vain muutamia satoja megawatteja"; joustava kapasiteetti 2030-luvulla sääntelyn tukemana | Fingrid, kehitysnäkymät Q3/2026, s. 13 | ensisijainen (ennuste) |
| Sähkövarastot yli 1 000 MW (purkuaika 1–2 h; ei viikon kestävyyttä) | Fingrid, uutinen 2026 | ensisijainen; luku ja päivä tarkistettava |
| Talvienergiatuki: investointitukeen 8 M€ (talousarvio 2027); Bioenergia ry: asetus rajannee 8 + 8 M€ vuosille 2027–2028 | Energiateollisuus, lausunto TA 2027; bioenergia.fi 7.11.2026 | ensisijainen / järjestön arvio |
| TEM072:00/2026 asetus alkuvuodesta 2027 (tarjouskilpailu, GBER, Energiavirasto); TEM039 HE syksyllä 2027 | Hankeikkuna | ensisijainen |

## 5. Aikasarjat

### 5.1 Datakeskusten liittymissopimukset (Fingrid)

| Ajankohta | Luku | Määritelmä | Lähde | Tila |
|---|---|---|---|---|
| 30.6.2026 | yli 3 GW | suunniteltu lopullinen kokonaislaajuus; lause ei kerro, onko jakeluverkko mukana | Fingrid, puolivuosikatsaus 1–6/2026 (ogas3 Q-015 § 3) | tarkistettu (Q-015) |
| elokuun puoliväli 2026 | lähes 5 GW | suunniteltu lopullinen kokonaislaajuus, nimellisteho; sisältää jakeluverkon (alaviite 2) | Fingrid, kehitysnäkymät Q3/2026, s. 3 | tarkistettu 15.12.2026 (sanatarkka lause) |
| lokakuun puoliväli 2026 | yli 5 GW | sisältää jakeluverkkoihin liittyvät | Fingrid, tiedote "Liittymissopimushakemusten käsittely ruuhkautunut" (Q-015 § 3) | tarkistettu (Q-015) |

Hyppy 3 → 5 GW (6/2026 → 8/2026) voi olla osin määritelmän muutos (jakeluverkko mukaan), ei pelkkää kasvua.
Q-015:n lähteettömyysmerkintä korjattu poikkeamalla 1 (ogas3 `ennakkorekisteroinnit/verkko-ennakko/poikkeama_1.md`).

### 5.2 Kulutuksen liityntäkyselyt (Fingrid, kumulatiivinen)

| Ajankohta | Luku | Määritelmä | Lähde |
|---|---|---|---|
| 31.12.2025 | yli 100 GW, josta yli puolet datakeskuksia | kulutuksen liityntäkyselyt kumulatiivisesti | Fingrid, tilinpäätöstiedote 2025 (Q-015 § 3) |
| 30.6.2026 | yli 145 GW, josta datakeskuksia noin 100 GW | sama | Fingrid, puolivuosikatsaus 1–6/2026 PDF (Q-015 § 3; ogas3 `data/q015/h2-ehdokkaat.json`) |

### 5.3 Uuden säävarman kapasiteetin tarve ja ennuste

| Julkaistu | Luku | Määritelmä | Lähde |
|---|---|---|---|
| 5/2025 | noin 800 MW | uutta säätövoimaa tarvitaan vuoteen 2030 | TEM:n fossiilittoman jouston työryhmän loppuraportti (Fingridin Q3/2026 alaviite 19) |
| 20.9.2026 | noin 1 000 MW | säästä riippumatonta säätövoimaa tarvitaan vuoteen 2030 | Fingrid, MTV-haastattelu (Espoon Sanomat 20.9.2026) |
| 10/2026 | noin 1 000 MW | säävarmaa energiaa tuottavaa kapasiteettia vuosikymmenen vaihteeseen | Fingrid, johdon katsaus 1.1.–30.9.2026 |
| 9/2026 | muutamia satoja MW | toteutuvaksi ennustettu uusi säätövoima vuoteen 2030 (ennuste, ei tarve) | Fingrid, kehitysnäkymät Q3/2026, s. 13 |
| 15.12.2026 | noin 83–88 MW | FID tai käytössä (Tornio, Lappeenranta) | tämä tiedosto § 2 |

Tarve (800 → 1 000 MW), ennuste (muutamia satoja MW) ja toteuma (noin 85 MW) ovat eri kysymyksiä; ne eivät ole ristiriidassa.

### 5.4 Datakeskusinvestoinnit (yhtiöiden ilmoitukset)

| Ajankohta | Luku | Määritelmä | Lähde | Tila |
|---|---|---|---|---|
| 9.9.2026 | 13 mrd € | Googlen investointi datakeskuksiin ja tukevaan infrastruktuuriin Suomessa 2027–2028; Hamina, Muhos, Vaala, Kajaani | World Nuclear News 9.9.2026; Fortum tiedote 9.9.2026 | ilmoitettu; ei sähkötehoa eikä kytkentävuosia |

Investointisumma ei kerro sähkötehoa eikä verkkoon tuloa. Rivi ei korvaa § 5.1:n liittymissopimuksia.

### 5.5 Talvienergiatuki (TEM072:00/2026)

| Ajankohta | Luku | Määritelmä | Lähde | Tila |
|---|---|---|---|---|
| 10/2026 | 8 M€ | investointituki, talousarvio 2027 | Energiateollisuus, lausunto TA 2027 | ensisijainen (§ 4) |
| 7.11.2026 | 8 + 8 M€ | arvio asetuksen rajauksesta 2027–2028 | bioenergia.fi | järjestön arvio (§ 4) |
| 22.12.2026 | 16 M€ | myönnettävissä yhteensä 2027–2028, tarjouskilpailuina | TEM, muistio VN/33611/2026 (luonnos), Hankeikkuna | tarkistettu 24.12.2026 |
| 22.12.2026 | 30–160 MW | ministeriön arvio tuettavasta sähkötehosta, jos tuki on 0,1–0,5 M€/MW | sama muistio | ministeriön arvio |

Asetusluonnos (lausunnolla 23.12.2026–3.2.2027; ruotsinkielinen 9.2.2027; voimaan 8.3.2027–31.12.2028). Seurantatilan neljä
ehtoa (`tn-025-scenario-lab/TUTKIMUSLINJAUS-2026-12-15.md`):

- **MW:** vähintään 5 MW tuettavaa nettosähkötehoa (6 §); tuki enintään 45 % hyväksyttävistä kustannuksista (15 §).
- **Kesto:** kapasiteetin on oltava sähkömarkkinoilla vähintään 10 vuotta käyttöönotosta, vähintään 90 % tehokokeen tehosta;
  ei tehoreserviin (21 §). Tehokoe 72 h talvikaudella, pienin 15 min keskiarvo (18 §).
- **Ympärivuotisuus:** ei vaadita. Talvikausi 1.11.–31.3. (2 §); suunnitellut huoltoseisokit sen ulkopuolelle (21 §); talvikauden
  käyttö raportoidaan vuosittain (22 §).
- **Aktivointi:** ei ajovelvoitetta eikä aktivointiehtoa; riittää, että kapasiteetti on markkinoilla. Lisäksi saarekekyky ja
  käytönpalautuksen vaatimukset (6 §).

Muut: kohteet uusi uusiutuva säätökykyinen tuotanto, uusi tehokas CHP, lämpölaitoksen muutos CHP:ksi ja näiden uudistaminen;
ei varastoja, jätteenpolttoa, pelkkää sähköä tuottavaa metsäbiomassalaitosta, fossiilista eikä vesivoimaa (5 §). Ei
teollisuuslaatuista raakapuuta, kantoja eikä juuria (7 §). Uudistaminen kelpaa vain, jos sähköteho kasvaa tai tuotanto
päättyisi ilman sitä viiden vuoden kuluessa tarjousajan päättymisestä (5 §). Pisteet: hinta €/MW 80, eteläisin alue 10,
pimeäkäynnistys 10 (13 §). Ensimmäinen tarjouskilpailu 2027. Pysyvän tuen rahoitus valmistellaan 2027 (TEM039:00/2026).
Asiakirjojen tiivisteet `tieto/loki/haut.jsonl` (haut 2026-12-24T22:40–22:42Z); kopioita ei tallennettu.

### 5.6 Pohjois-Ruotsin teollisuuskuormat (SE1)

| Ajankohta | Luku | Määritelmä | Lähde | Tila |
|---|---|---|---|---|
| 10/2024 | 2040-luku | LKAB siirsi Kiirunan rautasienihankkeen; Malmbergetin Hybrit-suunnitelma ennallaan | Affärer i Norr 10/2024; NSD | lehtitieto |
| 14.4.2026 | 1,4 mrd € | Stegran uusi rahoituskierros Bodenin tehtaan valmistumiseen | ESG Today 14.4.2026 | lehtitieto |
| 22.12.2026 | 2028; vaje enintään noin 30 mrd SEK | Stegran tuotannon aloitus ja rahoitusvaje | Fokus 22.12.2026 (viittaa Dagens Industrin lähteisiin) | nimettömiä lähteitä; yhtiön vahvistusta ei löytynyt |
| 31.12.2026 | noin 10 TWh/v | Stegran arvioitu kulutus, jos tehdas toteutuu suunnitellusti | Yle 31.12.2026 | lehtitieto |
| 6/2026 | 9 → 11 → 30 → 37 TWh/v (2025, 2026, 2030, 2035) | SE1:n teollisuuden sähkönkäyttö; yritysten suunnitelmiin perustuva kysely, vuodet 2030–2035 osin interpoloitu | SKGS, Industrins elbehov till 2035, s. 21 | suunnitelma, ei toteuma |

SE1:n toteutunut kulutus ja ylijäämä: `tieto/analyysit/wem-seuranta/se1-tase.json`. Lämpötilakorjattu muutos 2025 → 2026 on −61 MW (−4,8 %): `se1-lampokorjaus.json` samassa kansiossa.

## 6. Avoimet

- Pohjoismaiden ja Baltian uusi säävarma kapasiteetti (esim. Elering 1 200 MW black start -tarjouskilpailu, Fingrid Current
  3.9.2026) puuttuu.
- Datakeskusten toteutunut sähkönkulutus: VTT kokoaa Datakeskusyhdistyksen kanssa alan vaikutusten kokonaiskuvaa, myös sähkönkulutusta
  (Huomo, VTT, 8.12.2026, "AI investment is flowing – Through Finland or to Finland's benefit?"). Ei vielä julkaistu; kirjataan § 5:n
  aikasarjaan, kun julkaistaan. Nyt tiedossa vain liittymäsopimukset ja nimellistehot.

## 7. Sähkönostosopimukset (PPA)

**Perustettu 16.12.2026.** PPA ei siirrä fyysistä sähköä markkinan ohi: laitos myy edelleen pörssiin, sopimus siirtää
hintariskiä. WEM:n kannalta olennaista on sopimukseen liittyvä uusi kulutus ja jousto; OGAS3:n kannalta kuka kantaa
hintariskin. Kirjataan: osapuolet, laitos, osuus, kausi, tyyppi, lähde.

| Allekirjoitettu | Myyjä → ostaja | Laitos | Osuus / teho | Kausi | Tyyppi ja liitännäiset | Lähde |
|---|---|---|---|---|---|---|
| 9.9.2026 | Fortum → Google | Loviisa (ydinvoima) | alkaa 2028 pienemmällä osuudella; enintään 50 % kapasiteetista 2030–2049 | 22 v (elinikäjatko 2050 asti) | mahdollistaa elinikäjatkon ja noin 10 MWe tehonkorotuksen; MoU uudesta tuotannosta; Fortum optimoi Googlen 94 MW akun Kajaanissa | Fortum, sisäpiiritieto 9.9.2026; World Nuclear News 9.9.2026 |
