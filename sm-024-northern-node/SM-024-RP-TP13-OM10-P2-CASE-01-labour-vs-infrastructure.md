# Aether Continuity Institute

Work Package · SM-024-RP / TP 1.3 · OM-10-P2 · CASE-01 · Alueellinen tutkimusohjelma

| | |
|---|---|
| Status | Empirical comparison case, working version 0.1 |
| Language | FI |
| Date | 2026-11-30 |
| Parent | SM-024-RP-TP13-OM10-P2-dependency-register.md |
| Relates to | SM-024-RP-TP13-OM10-P1-pilot.md; SM-024-RP-TP13-OM10-P3-capacity-check.md; SM-024 (Working Draft v0.4, § 02) |
| Method | Two parallel disruption scenarios (announced labour disruption vs. sudden node loss); empirical anchor in Finnish labour-disruption data 2023–2024; five measured properties on a 72 h / 7 d / 14 d timeline; hypothesis and falsifiability stated. |
| Hypothesis (P2-H1) | Järjestelmän kyky selvitä ennakoitusta häiriöstä ei osoita sen kykyä ylläpitää jatkuvuutta äkillisessä, yhteisiä riippuvuuksia katkaisevassa häiriössä. |

# P2-CASE-01 — Labour Disruption vs. Infrastructure Loss

## § 0 Metodinen varaus: lakko ei rajoitu yhteen solmuun

Lakon vaikutusalue voi olla laaja: se voi ulottua satamista johtaviin kuljetusketjuihin, terminaaleihin, jakeluun ja teollisuuteen. Ratkaiseva ero skenaarioiden välillä ei siten ole häiriön maantieteellinen laajuus vaan kolme ominaisuutta: **ennakoitavuus, rajallisuus ja oletus toiminnan palautumisesta.** Skenaariot erottavat häiriöt näiden perusteella, eivät sijainnin perusteella.

## § 1 Kaksi rinnakkaista skenaariota

### Skenaario A — ennakoitu työtaisteluhäiriö (vertailutapaus)

* Häiriöstä ilmoitetaan etukäteen.
* Kesto on rajattu tai ainakin arvioitavissa.
* Operaattorit voivat siirtää tavaraa, muuttaa aikatauluja ja kasvattaa varastoja.
* Palautumisen oletetaan tapahtuvan häiriön päätyttyä.

### Skenaario B — äkillinen solmun menetys (stressitesti)

* Keskeinen solmu poistuu käytöstä ilman varoitusta.
* Kestoa tai palautumisajankohtaa ei tunneta.
* Korvaavat kuljetusketjut käynnistyvät kesken normaalin toiminnan.
* Omistajuus, vastuut ja kustannusten jako voivat jäädä epäselviksi.

## § 2 Kolme tavaravirtaluokkaa

| Luokka | Lakon aikana | Äkillisessä katkoksessä |
|---|---|---|
| A – massarahti | Varastoidaan, siirretään tai odotetaan | Tuotanto voi joutua rajoittamaan tai pysäyttämään |
| B – kappaletavara | Reititetään uudelleen, toimitukset viivästyvät | Terminaalien ja kuljetusketjujen kapasiteetti voi loppua |
| C – aikakriittinen | Priorisoidaan ja lähetetään vaihtoehtoisesti | Toimituksen viive voi aiheuttaa välittömän toiminnallisen menetyksen |

## § 3 Testiprotokolla: 72 h / 7 d / 14 d

72 tuntia on alkuvaiheen tarkastelujakso, ei oletus häiriön päättymisestä; testi jatkuu 7 ja 14 vuorokauden kohdalle. Mitataan viisi asiaa:

1. **Havaitseminen:** kuinka nopeasti häiriö tunnistetaan ja sen vaikutusalue ymmärretään?
2. **Korvaavan ketjun käynnistys:** kuinka kauan kestää löytää oikeasti käyttökelpoinen vaihtoehto?
3. **Kapasiteetti:** kuinka paljon alkuperäisestä tavaravirrasta voidaan siirtää?
4. **Päätöksenteko:** kuka saa päättää reitityksestä, priorisoinnista ja lisäkustannuksista?
5. **Palautuminen:** kuinka nopeasti järjestelmä saavuttaa riittävän toimituskyvyn, jos alkuperäinen solmu ei palaudu?

**Mittarit.** *TFR (Time to First Replacement):* aika ensimmäiseen korvaavaan toimitukseen — se kertoo, milloin vaihtoehtoinen ketju tuottaa todellisen toimituksen, ei milloin vaihtoehto on paperilla tunnistettu. Sen rinnalla mitataan *korvaavan kapasiteetin osuus alkuperäisestä tavaravirrasta*: ensimmäinen rekka ei vielä tarkoita, että toimitusjärjestelmä olisi korvattu.

## § 4 Empiirinen ankkuroidu: työtaistelut 2023–2024

### 4.1 Helmikuu–maaliskuu 2023: AKT:n työtaistelu ulottui satamista maantiekuljetuksiin

15.2.–1.3.2023; ahtaajien lisäksi mukana tiettyjä autoalan työntekijäryhmiä. Vaikutukset: tuontihedelmien ja tuoretuotteiden kuljetukset, jätehuolto ja kierrätyspisteiden tyhjennys, kuljetus- ja terminaalihäiriöt, Postin paketti- ja kirjeliikenne (PAU:n tukilakko). Lääkkeet ja osa turvallisuuskriittisistä tehtävistä rajattiin työtaistelun ulkopuolelle. Ahtaajien kaksiviikkoinen lakko päättyi 1.3.2023 AKT:n ja Satamaoperaattorien sopimukseen [M].

OM-10:n kannalta: tämä ei ollut puhdas satamasolmun menetys vaan usean kuljetusketjun työvoimaperusteinen häiriö, jossa maantiekuljetus ja jakelu olivat mukana.

### 4.2 Maaliskuu–huhtikuu 2024: laaja poliittinen työtaistelu

11.3.–7.4.2024. AKT:n toimet koskivat ahtaustyötä ja alihankintatöitä Suomen satamissa, Viking Linen rahdinkäsittelyä Helsingissä ja Turussa, vetomestarinkuljettajia, liikenteenohjaajia ja rekkaselvittäjiä sekä Nesteen varastojen operaattoreita; samanaikaisesti useita muita SAK:n liittoja, vaikutukset myös teollisuudessa, terminaaleissa ja rautatiekuljetuksissa [M].

Tärkeä tarkennus: kaikki maantiekuljetukset eivät pysähtyneet. Helsingin sataman matkustaja-autolauttojen kuljettajalliset rekat jatkoivat; konttilaivojen lastinkäsittely pysähtyi ahtaajien lakon vuoksi [M].

### 4.3 Tilastollinen jälki (maaliskuu 2024 vs. maaliskuu 2023)

Tilastokeskuksen ennakkotiedot, ulkomaan meriliikenne: kokonaismäärä 6,1 Mt, **−26 %**; vienti −42 % (2,5 Mt); tuonti −9 % (3,7 Mt) [M]. Saman vertailun mukaisesti raportoidut jakoluvut: konttikuljetukset **−65 %**, perävaunukuljetukset tonneissa **−57 %**, kuorma-autokuljetukset **+14 %** [M].

Tulkinta: kuorma-autoliikenteen kasvu ei korvannut kontti- ja perävaunuliikenteen romahdusta, mutta osoittaa, että kuljetusmuotojen ja reittien välillä tapahtui sopeutumista.

### 4.4 Täydentävä kysely- ja alanaineisto

* **SKAL:n kysely (583 kuljetusyrittäjää):** 51 % ilmoitti kuljetettavan määrän vähentyneen; 72 % ulkomaanliikenteen määrien laskeneen; 69 % kappaletavaran määrien laskeneen; 23 % joutui seisottamaan ajoneuvoja; osa rautatiekuljetuksista siirtyi maanteille [M].
* **Palta:** lakkojen synnyttämää tavararuuhkaa purettiin vielä pitkälle kesään [M]. **Häiriön päättyminen ei ole sama kuin toimituskyvyn palautuminen.**
* **DACHSER:** dokumentoi uudelleenreitityksiä (mm. Baltian ja muiden Euroopan satamien kautta, kiireelliset lentorahdit), mutta totesi, etteivät järjestelyt soveltuneet kaikille lähetyksille [M].
* **DHL:** järjesti rajoitetusti maantiekuljetuksia erikoisjärjestelyin; kapasiteetti rajallinen, kustannukset normaalia korkeammat [M].
* **CMA CGM (3.4.2024):** Suomen satamiin tarkoitettuja kontteja purettiin Tallinnassa; asiakas saattoi noutaa tavaran Tallinnasta tai odottaa toimittamista Suomeen lakon päätyttyä (jälkimmäinen: 350 € lisämaksu/kontti) [M]. Kaikki Tallinnassa purettu rahti ei jatkanut Via Balticaa — osa jäi odottamaan jatkokuljetusta.
* **Ahola Transport (3/2024):** toiminta jatkui varsin normaalisti; kansainvälisyys mahdollisti mm. polttoaineen tankkauksen Suomen ulkopuolella; häiriöt näkyivät kuljetustasapainossa, lauttaliikenteessä ja aikatauluissa [M].

## § 5 Neljä empiiristä ilmiötä

| Ilmiö | Lakkoaineiston havainto | OM-10:n merkitys |
|---|---|---|
| Solmun toiminnan pysähtyminen | Konttien käsittely pysähtyi | Infrastruktuurin sijasta myös operatiivinen toiminto voi olla kriittinen |
| Kuljetusmuodon vaihto | Osa rautatiekuljetuksista siirtyi maanteille | Korvauskyky on todellinen, mutta rajallinen |
| Ketjun sivuvaikutukset | Terminaalit, jakelu ja teollisuus kärsivät | Riippuvuudet ulottuvat alkuperäistä häiriösolmua laajemmalle |
| Palautumisviive | Ruuhkaa purettiin pitkälle kesään | Häiriön päättyminen ei ole sama kuin toimituskyvyn palautuminen |

## § 6 Lakko ei ole infrastruktuurin menetys

Vuoden 2024 tapauksessa kuljetusyritykset tiesivät häiriön olevan poliittista työtaistelua ja pystyivät suunnittelemaan vaihtoehtoja (Baltia, Keski-Eurooppa, lentorahti). Äkillisessä sataman tai terminaalin tuhoutumisessa tilanne on toinen: vaihtoehtoiset satamakapasiteetit voivat olla jo käytössä, laivareitit eivät muutu välittömästi, varastot voivat olla täynnä, tie- ja ratayhteydet voivat olla saman häiriön vaikutusalueella, ja palautumisajankohta on tuntematon.

## § 7 Ulkoinen korvausverkko (ESN, External Substitution Network)

**Määritelmä (ehdotus):** ESN mittaa, kuinka paljon kotimaan kriittisten kuljetusketjujen toimintaa voidaan korvata Suomen rajojen ulkopuolisten reittien ja operaattorien avulla.

Historiallinen vertailuankohta (anekdoottitaso, ei näyttöluokkaa): 1990-luvulla poikkeusketju Saksa–Tanska–Ruotsi–Haaparanta–Suomi järjestettiin yksittäisenä toimenpiteenä koko matkalla maanteitse [A, omakertomus]; 2024 vastaava korvaus kulki vakiintunutta Via Balticaa ja kansainvälistä kuljetusverkostoa pitkin. Korvaavan kapasiteetin organisointikustannus on laskenut; samalla se on ulkoistettu kansainvälisille markkinoille, joiden käyttämät yhteydet voivat häiriintyä samanaikaisesti.

Via Baltican riippumattomuus on häiriöluokittainen:

| Häiriö | Vaikutus Via Balticaan |
|---|---|
| Suomen satamien lakko | Reitti voi toimia korvaavana ketjuna (todistettu 2024) |
| Suomenlahden paikallinen turvallisuushäiriö | Reitti voi toimia rajoitetusti |
| Suomenlahden ylitysten laaja keskeytys | Reitti menettää Suomen ja Viron välisen yhteytensä (meriyhteys on osa ketjua) |

Neljäs vaihtoehto — kiertäminen Ruotsin kautta Haaparantaan — on edelleen fyysisesti mahdollinen, mutta sen kapasiteetti, kustannukset ja kuljetusajat on arvioitava erikseen (ks. OM-10-P3: ketjun pohjoispäässä ei ole vaihtoreittiä Vännäs–Luleå).

Tavaralajittainen soveltuvuus: kuljettajalliset rekat kiertävät joustavimmin; kuljettajattomat puoliperävaunut riippuvat laivojen lastaus- ja purkukyvystä; kontit voidaan ohjata Tallinnaan, mutta jatkokuljetus ja uudelleenlastaus voivat muodostua pullonkaulaksi; massatavara ja suuret teolliset virrat eivät siirry samalla joustavuudella.

## § 8 Vuoden 2026 konteksti: turvallisuusympäristö vs. operatiivinen häiriö vs. keskeytys

* **Sotilaalliset vaaratilanteet lähellä kaupallisia reittejä:** venäläinen rahtialus Sparta II joutui drooni-iskun kohteeksi Suomenlahdella Suursaaren länsipuolella, syttyi tuleen ja ajautui Suomen aluevesille; suomalaiset viranomaiset osallistuivat pelastustoimiin [M]. Lisäksi raportoitiin iskusta venäläiseen sotalaivaan Ust-Lugan suunnan operaatioissa [M].
* **Paikannushäiriöt jatkuvat:** Traficom ilmoittaa GNSS- ja AIS-häiriöiden jatkuneen Suomenlahdella keväästä 2024 lähtien, erityisesti itäisellä Suomenlahdella; keväällä 2026 häiriöilmoitukset lisääntyivät selvästi, ja Suomi ja Viro antoivat yhteisen merivaroituksen; häiriöt ovat aiheuttaneet läheltä piti -tilanteita [M].
* **Meriliikenne toimii kuitenkin edelleen:** Suomen Varustamot ry:n ja Haminan-Kotkan sataman mukaan (Yle 23.11.2026) drooni-iskut eivät ole muuttaneet rahti- tai matkustajaliikennettä, eikä Suomenlahtea ole määritelty korkean sotariskin alueeksi [M].

Erotettavat tasot: (1) turvallisuusympäristön heikkeneminen, (2) meriliikenteen operatiiviset häiriöt, (3) kaupallisen liikenteen tosiasiallinen keskeytys. Nämä eivät ole sama asia, eikä niitä saa summata samaksi riskiksi.

## § 9 P2-H1:n falsifiointiehto

Jos yritykset pystyvät osoittamaan dokumentoiduilla toimitustiedoilla, sopimuksilla ja kapasiteettivarauksilla, että korvaavat ketjut käynnistyvät myös äkillisessä (skenaario B) häiriössä ja säilyttävät riittävän toimituskyvyn, P2-H1 heikkenee.

**Avoin keskeinen kysymys:** kuinka suuri osa vuoden 2024 sopeutumisesta perustui todelliseen vapaaseen kapasiteettiin ja kuinka suuri osa siihen, että tuotantoa pysäytettiin ja tavaravirtoja jätettiin kuljettamatta? Järjestelmä voi näyttää sopeutuvan, vaikka se siirtää häiriön kustannukset teollisuudelle, varastoihin ja myöhäisempiin toimituksiin. Tämä ero on OM-10:n kannalta ratkaiseva, ja se erottaa TFR-mittarin pelkältä reittien lukumäärältä.

OM-10 ei tässä pyri todistamaan pohjoisen järjestelmän haavoittuvuutta. Se selvittää, missä haavoittuvuus todella sijaitsee — ja missä sitä ei ole.

## § 10 Lähteet

* Tilastokeskus — Ulkomaan meriliikenne 2024, maaliskuu (ennakkotiedot, 8.5.2024): 6,1 Mt, −26 %, vienti −42 %, tuonti −9 %
* AKT — lakon päättymistiedote 1.3.2023; AKT-lehti: 3–4/2024 työtaistelutoimien kuvaus
* Helsingin Satama — lakon vaikutukset (kuljettajalliset rekat vs. konttilaivojen lastinkäsittely)
* SKAL — kuljetusyrittäjäkysely (583 vastaajaa); Kuljettaja.fi
* Palta — tavararuuhkan purkaminen
* DACHSER, DHL, CMA CGM (3.4.2024, Tallinnan kiertopiste, 350 €/kontti), Ahola Transport — operaattori-ilmoitukset maaliskuussa 2024
* Reuters — Sparta II -alusisku Suomenlahdella (11/2026); atkins/atlins-raportointi Ust-Lugan operaatioista
* Traficom — GNSS- ja AIS-häiriöt Suomenlahdella (tiedonannot merenkulkijoille 2026, mm. TM 18/2026; Suomen ja Viron yhteinen merivaroitus)
* Yle — 23.11.2026: Suomen Varustamot ry ja HaminaKotka: ei muutoksia rahti- tai matkustajaliikenteessä

*Merkinnät: [M]/[L]/[A]/[—] SM-024-RP:n käytännön mukaisesti; näyttötasot E1–E3 P1:n määritelmien mukaisesti. Tilastojakoluvut (kontit −65 %, perävaunut −57 %, kuorma-autot +14 %) nojaavat samaan Tilastokeskuksen maaliskuun 2024 julkaisuun; sivuviite täydennettävä. Vuoden 1990-luvun reittikuvaus on omakertomusaineistoa ja merkitään [A]. Tämä työpaperi ei muuta SM-024:n emomuistion todetuiksi johtopäätöksiksi.*
