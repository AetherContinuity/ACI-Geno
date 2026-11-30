# Aether Continuity Institute

Work Package · SM-024-RP / TP 1.3 · OM-10-P1 · Alueellinen tutkimusohjelma

| | |
|---|---|
| Status | Pilot, completed 30.11.2026 |
| Language | FI |
| Date | 2026-11-30 |
| Parent | SM-024-RP (Published Working Draft v0.2), TP 1.3 |
| Relates to | SM-024 (Working Draft v0.4, § 08 insurance section) |
| Method | Limited pilot: (1) route-level recoding of the New North 2025 survey and its questionnaire appendix; (2) mapping of publicly reported infrastructure dependencies in four firms' reports. Observed / inferred / unknown are separated; no resilience scoring and no imputation of missing data. |
| Evidence levels | E1 = named in a public report without detail; E2 = risk and mitigation described in general terms; E3 = named physical infrastructure dependency with documented consequences |

# OM-10-P1 — Ensimmäinen aineistopilotti

Rajattu pilotti: suomalaisten pohjoisen kuljetusreitin toimijoiden julkiset infrastruktuuririippuvuudet sekä New North -aineiston reittikohtainen uudelleenkoodaus.

## § 0 Metodinen lähtökohta ja sen raja

New Northin kysely mahdollistaa reittiriippuvuuksien **osittaisen** uudelleenkoodauksen, mutta ei yrityskohtaisten riippuvuusverkkojen rekonstruointia. Kyselyssä on 49 vastaajaa 45 yrityksestä, mutta kansainvälisten kuljetusten reittitiheyttä kysyttiin vain 32 vastaajalta ja kuljetusketjujen rakennetta vielä pienemmältä joukolta. Julkaistu aineisto on aggregoitua, ei vastaaja–reitti-tason raakadataa [M].

Tämä ei estä pilottia. Se rajaa sen, mitä päätellään.

## § 1 Kyselyn osat ja otoskoot

| Kyselyn osa | Otos | Mitä se mittaa |
|---|---|---|
| Koko kysely | 49 vastaajaa / 45 yritystä | Yritysten tausta ja yleiset näkemykset |
| Kansainvälisten kuljetusten reittitiheys | 32 | Kuljetusten määrän frekvenssi alueittain |
| Kuljetusketjujen rakenne | Alueesta riippuen 10–22 | Käytettyjen kuljetusmuotojen yhdistelmät |
| Satamien käyttö | 15 saapuville, 17 lähteville | Ilmoitetut kotimaan satamat |
| Kriisisuunnitelmat | Raportissa 44 % / 46 % / 10 % | Onko yrityksellä logistinen kriisisuunnitelma |

Lähde: alkuperäisen raportin (New North, Interreg Aurora, 27.5.2025) liite 1 [M]. Kysely ei ole yksi 49 yrityksen reittiaineisto; jokainen osa käsitellään eri otoksena.

## § 2 Reittikoodaus A: satamariippuvuudet

Prosenttiosuudet vastaajista, jotka ilmoittivat käyttävänsä kyseistä satamaa. Useita satamia on voinut ilmoittaa; luvut eivät ole toisensa poissulkevia osuuksia [M].

| Satama-alue | Saapuva tavara (n=15) | Lähtevä tavara (n=17) |
|---|---|---|
| Helsinki | 80 % | 59 % |
| Oulu | 33 % | 41 % |
| Muu Perämeri | 20 % | 29 % |
| Kokkola | 7 % | 18 % |
| Vaasa / lähialue | 7 % | – |
| HaminaKotka | 33 % | 24 % |

Lapin vastaajista: saapuvissa kuljetuksissa Helsinki 4/6 ja Oulu 3/6; lähtevissä Helsinki 4/7 ja Oulu 3/7; muu Perämeri 2/6 saapuvissa ja 3/7 lähtevissä [M].

**Havainto 1 (näytetty):** maantieteellinen sijainti ei yksin määritä yrityksen logistista riippuvuutta. Pohjoisen alueen yritysten kansainvälinen kuljetus voi edelleen nojata eteläiseen satamaan; Helsingin satamat ovat kyselyn suurin yksittäinen riippuvuus myös pohjoisilla vastaajilla.

## § 3 Reittikoodaus B: kuljetusmuotojen riippuvuudet

Pohjoismaihin suuntautuvien kuljetusten otos n=22. Luvut eivät summaudu sataan, koska vastausluokat eivät ole toisensa poissulkevia [M].

| Kuljetusketjun rakenne | Osuus |
|---|---|
| Suora maantiekuljetus | 73 % |
| Maantie + laiva, ajoneuvo mukana | 32 % |
| Maantie + laiva, ajoneuvo puretaan | 14 % |
| Rautatie + maantie + laiva | 5 % |

**Havainto 2 (näytetty):** pohjoismaisen kaupan ketjuissa maantie on keskeinen osa. Pelkkä rautatieverkon redundanssin mittaaminen ei tavoita koko järjestelmän riippuvuuksia (OM-1, OM-2).

## § 4 Reittikoodaus C: kriisivalmius

31 % vastaajista ilmoitti olevan valmis siirtämään kuljetuksia kalliimmalle reitille, jos se toimisi kriisissä; 22 % ei ollut valmis; 47 % ei osannut sanoa [M].

**Havainto 3 (näytetty rajaus):** kriisisuunnitelman olemassaolo ei osoita, että suunnitelman vaihtoehtoinen reitti olisi fyysisesti olemassa tai toimintavalmis (OM-10D).

## § 5 Yritysten julkiset raportit (esiotos n=4)

Otos on valittu pohjoisen teollisen kuljetusjärjestelmän kannalta olennaisten toimijoiden joukosta. Tarkoitus ei ole väittää, että neljä yritystä muodostaa koko järjestelmän, vaan testata, mitä julkisista raporteista voidaan todella tunnistaa.

| Toimija | Julkisesti tunnistettu riippuvuus | Tiedon taso |
|---|---|---|
| LKAB | Malmbanan on keskeinen; kaikki rautamalmikuljetukset kulkevat sitä pitkin Narvikiin tai Luulajaan | E3 |
| Metsä Group | Kuljetuskapasiteetin saatavuus, keskeisten kauttakulkureittien epävakaus ja kuljetushintojen nousu tunnistettu riskeiksi; tehtailla, liiketoiminnoissa ja konsernin johdossa jatkuvuussuunnitelmat; vakuutusyhtiöiden riskinarviointeja tukena | E2 |
| Outokumpu | Kriittisten koneiden, toimittajien ja sähköverkkokumppanuuksien riippuvuudet, vaihtoehtosuunnitelmat ja vakuutusyhteistyö tunnistettu | E2 |
| SSAB | Raahe–Luleå-akseli osana pohjoismaista tuotantojärjestelmää; globaali toimitusketjuriski tunnistettu | E1–E2 |

### LKAB: nimetty fyysinen infrastruktuuririippuvuus (E3)

Ruotsin valtiontalouden tarkastusvirasto toteaa Malmbananin olevan ratkaiseva LKAB:n toiminnalle. Vuoden 2023 joulukuun ja 2024 helmikuun suistumiset pysäyttivät Malmbananin liikenteen yhteensä 76 päiväksi; LKAB ilmoitti tulonmenetykseksi noin 100 Mkr/vrk ja arvioi kapasiteetti- ja luotettavuusongelmien voivan aiheuttaa jopa 5 mrd kruunun **vuotuisen** tulonmenetyksen (yhtiön oma vuotuisprosointi päiväluvusta) [M]. LKAB vähensi tuotantoa ja harkitsi henkilöstöleikkauksia. Tämä ei ole yleinen toimitusketjuriski vaan nimetty fyysinen infrastruktuuririippuvuus dokumentoiduilla seurauksilla.

### Metsä Group: yrityskohtainen riskienhallinta näkyvissä, infrastruktuuri nimettömänä (E2)

Yhtiö raportoi kuljetuskapasiteetin saatavuudesta, kauttakulkureittien epävakaudesta ja kuljetushinnoista riskeinä, ja sillä on jatkuvuussuunnitelmat tehtailla, liiketoiminnoissa ja konsernin johdossa; vakuutusyhtiöiden riskinarviointeja käytetään tukena [M]. Julkinen raportti ei kuitenkaan nimeä niitä pohjoisia infrastruktuuripisteitä, joiden kautta eri tuotantoyksiköt ovat riippuvaisia.

### Outokumpu: vaihtoehtosuunnitelma ei ole vaihtoehtoinen reitti (E2)

Yhtiö kertoo kriittisten koneiden, toimittajien ja sähköverkkokumppanuuksien riippuvuuksista ja vaihtoehtosuunnitelmista sekä vakuutusyhteistyöstä [M]. Vahva näyttö yrityksen omasta riskienhallinnasta, mutta ei näyttöä siitä, että Tornion tuotannon kuljetusketjujen yhteisvikautuminen olisi kartoitettu alueellisella tasolla.

### SSAB: tuotantopaikka tunnistettu, yhteinen riippuvuus ei (E1–E2)

SSAB nimeää Raahe–Luleå-akselin osaksi tuotantojärjestelmäänsä; globaali toimitusketjuriski ja kuljetusten ympäristöarviointi raportoidaan, mutta julkinen raportointi ei yksilöi yhteisiä kriittisiä kuljetusreittejä tai niiden korvaavuutta [M].

## § 6 Tulosten erittely

### Havaittu (näytetty pilotissa)

* Pohjoisen yritysten satamariippuvuudet ulottuvat myös eteläiseen Suomeen (Helsinki suurin yksittäinen satamariippuvuus sekä saapuvissa että lähtevissä virroissa).
* Kuljetusketjut ovat monimuotoisia, mutta maantie on niiden keskeinen osa (73 % suora maantie, rautatie vain 5 % osana ketjua).
* Yritykset raportoivat kriisisuunnitelmistaan, mutta suunnitelman olemassaolo ei todista vaihtoehdon toimintakykyä.
* Yrityskohtainen raportointi tunnistaa kuljetus- ja toimitusketjuriskejä, mutta infrastruktuurin tarkkuustaso vaihtelee (E1–E3).
* LKAB:n Malmbanan-riippuvuus on konkreettisesti dokumentoitu (76 päivän katko, 100 Mkr/vrk, jopa 5 mrd kruunun vuosimenetys).

### Ei vielä osoitettu

* Kuinka moni suomalainen yritys on riippuvainen samasta pohjoisesta ratayhteydestä.
* Kuinka moni yritys käyttää samaa terminaalia tai operaattoria vaihtoehtoisista reiteistä huolimatta.
* Kuinka suuri osa vaihtoehtoiseksi ilmoitetusta kapasiteetista on todella vapaana häiriötilanteessa.
* Onko vakuuttajilla yhteinen kuva useiden vakuutettujen keskinäisistä infrastruktuuririippuvuuksista.

### Metodinen rajoitus

Julkinen raportointinäkyvyys ei ole sama asia kuin yrityksen sisäinen riskienhallinta. Metsä Groupin suunnitelmat voivat olla yksityiskohtaisia, vaikka julkinen raportti ei kerro niiden sisältöä. Vastaavasti kyselyaineiston aggregointi estää vastaajien tunnistamisen ja siten riippuvuusverkkojen rekonstruoinnin.

## § 7 OM-10:n ensimmäinen versio: neljä osamittaria

Yhtä yhdistettyä OM-10-lukua ei tämän aineiston perusteella lasketa. Mittari jaetaan neljään osaan, jotta yksittäinen hyvä yrityskohtainen jatkuvuussuunnitelma ei nosta alueellisen järjestelmän resilienssipisteitä.

| Osamittari | Mitattava asia | Pilotin tila |
|---|---|---|
| OM-10A | Toimijoiden yhteiset infrastruktuuririippuvuudet | Osittainen (LKAB/Malmbanan E3; muut E1–E2) |
| OM-10B | Riippuvuuksien julkinen tunnistaminen | Osittainen (Metsä Group, Outokumpu, SSAB yleisellä tasolla) |
| OM-10C | Yhteisvikautumisen tunnistaminen | Heikko näyttö (ei yhdessäkään esiotoksen raportissa) |
| OM-10D | Vaihtoehtoisen kapasiteetin toimintavalmius | Avoin (kysely mittaa halukkuutta, ei valmiutta) |

## § 8 Pilotin varsinainen tulos: tiedollinen katkos kolmen aineistoluokan välillä

* Kysely kertoo reittien käytöstä, mutta ei tunnista kaikkia vastaajia (aggregoitu aineisto).
* Yritysraportti kertoo riippuvuuksista, mutta ei välttämättä nimeä infrastruktuuria (E1–E2 vs. E3).
* Infrastruktuuriraportti kertoo kapasiteetista, mutta ei sen käyttäjien keskinäisestä riippuvuudesta.

Näiden kolmen aineistoluokan yhdistäminen on OM-10:n varsinainen tutkimustehtävä. Sitä varten seuraava työvaihe on **infrastruktuurikohtainen riippuvuusrekisteri** ainakin seuraaville yhteyksille: Malmbanan, Haaparanta–Boden, Oulun ja Kemin satamat sekä Merenkurkun yhteys. Kullekin yhteydelle etsitään vähintään kaksi toisistaan erillistä käyttäjää ja tarkistetaan, onko niiden vaihtoehtoinen kapasiteetti todellista (OM-10A–D).

## § 9 Lähteet (pilotin lisäaineisto)

* New North (Interreg Aurora, Pohjois-Karjalan ja Lapin liitot) — Detailed analysis of the rail transport, port infrastructure and logistics in general from North Karelia and East & North Finland to Sweden and Norway (27.5.2025) ja kyselyliite 1; lapinliitto.fi
* Riksrevisionen — Malmbanan-raportointi (LKAB:n riippuvuus, kapasiteetti ja luotettavuus)
* LKAB — Crisis on the Malmbanan railroad (4/2024): suistumisten aiheuttama 76 päivän liikennekatko, ~100 Mkr/vrk tulonmenetys, jopa 5 mrd kruunun vuotuinen arvio, tuotannon vähentäminen; lisäksi Mining Weekly / MINING.COM / Arctic Today (4/2024)
* Metsä Group — vuoden 2025 riskiraportointi (kuljetuskapasiteetti, kauttakulkureitit, jatkuvuussuunnitelmat, vakuuttajien riskinarvioinnit)
* Outokumpu — riskiraportointi (kriittiset koneet, toimittajat, sähköverkko, vaihtoehtosuunnitelmat, vakuutusyhteistyö)
* SSAB — vuoden 2025 riskiraportointi (Raahe–Luleå, globaali toimitusketjuriski, kuljetusten päästöarviointi)

*Varaus: yritysraporttilähteet on tunnistettu yleisellä tasolla; suorat sivuviittaukset (sivunumerot) täydennetään ennen arvioitua julkaisua. Merkinnät noudattavat SM-024-RP:n käytäntöä [M]/[L]/[A]/[—] sekä tässä pilottissa lisättyä näyttötasoa E1–E3.*
