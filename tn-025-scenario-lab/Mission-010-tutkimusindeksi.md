# Mission 010 — Economic & Structural Intelligence
2026-12-05 | tutkimusindeksi ja siirtoloki | ei hyväksyttyjä uusia mallisyötteitä

Aloita tästä sekä [SMR-lähderekisteristä](S1-SMR-lahteet.md), [omistusaineistosta](S1-energiaomistus-2026-12-04.md) ja [aineistorekisteristä](S0-S1-aineistorekisteri.md). Käytä README:n O/P/S/A/H/?-luokkia. Ennen hakua tarkista tunnisteet; hae vain puuttuva tai vanhentunut tieto. Päivitä sama tietue, säilytä vanha arvo ja muutossyy Git-historiassa. Kirjaa URL, julkaisupäivä, sivu, yksikkö, kustannusrajaus, hintavuosi, epävarmuus ja tarkistustila. Tallenna sallittu alkuperäisaineisto ja SHA-256, kun saatavilla. Pelkkä keskusteluväite ei ole varmennus.

## Siirretyt havainnot
Alla aiemman keskustelun löydökset; alkuperäisiä PDF:iä ei tässä tallennusvaiheessa avattu eikä arkistoitu. Älä käytä aktiivisina syötteinä ennen lähdetarkistusta. Tarkista erityisesti kustannusrajaukset ja hintavuodet.

| ID | Kohde | Arvo | Luokka | Lähde / tarkistustila |
|---|---|---|---|---|
| M010-001 | LDR-50 sarjamoduuli | 75–150 M€/50 MWth | A | [Steady 18.9.2026](https://investors.steadyenergy.com/files/documents/3North%20Partners%20Plc%20-%20Company%20Description%2018%20September%202026.pdf), s.98; alkuperäislähde tarkistettu 5.12.2026, s.98 ja 105; asiakkaan EPC-hankintahinta |
| M010-002 | Steady ensimmäinen laitos | 200–360 M€/laitos | A | sama, s.35 ja 107; tarkistettu 5.12.2026; moduulimäärä ja tarkka rajaus avoin |
| M010-003 | Calogena Cadarache | 35 MWth; 104 M€; +40–100 % epävarmuus | A | [CNDP](https://www.debatpublic.fr/reacteur-nucleaire-smr-et-son-raccordement-au-reseau-de-chaleur-du-site-du-cea-de-cadarache) ja [hankeyhtiö](https://www.calogena-cadarache-concertation.fr/blog/4112/le-cout-et-le-calendrier-du-projet), tarkistettu 5.12.2026 |
| M010-004 | Darlington BWRX-300 | 7,7 mrd CAD ensimmäinen 300 MWe; 20,9 mrd CAD neljä | A | OPG Q1/2025 ja Q3/2026 tarkistettu 5.12.2026; alkuperäinen budjetti, jonka ensimmäinen yksikkö ei enää odotetusti alita |
| M010-005 | NuScale UAMPS | 5,3 → 9,3 mrd USD (2021–2023), hanke peruttu 2023 | A | alkuperäiset budjetit ja kapasiteettirajaus tarkistettava |
| M010-006 | JRC SMR-vertailu | kansainvälinen kustannusaineisto | ? | [JRC147810](https://publications.jrc.ec.europa.eu/repository/bitstream/JRC147810/JRC147810_01.pdf#page=40), liite A8 tarkistettava |
| M010-007 | Kuopion Energia 2025 | emoyhtiön oma pääoma 102,1 M€; konserni 156,7 M€; pitkäaikainen vieras pääoma 213,9/242,8 M€; liikevaihto 91,4 M€; liikevoitto 5,27 M€ | ? | keskustelussa ilmoitetut luvut, alkuperäinen tilinpäätös ja tunnuslukujen rajaukset puuttuvat |
| M010-008 | Omistajaohjaus | 7,5 % tuottotavoite; 35 % omavaraisuus; kasvava tuloutus | S | [olemassa oleva lähderekisteri](S1-energiaomistus-2026-12-04.md); soveltamisala tarkistettava |
| M010-009 | Teknologiakatalogit | moottorit, PtX, varastot | ? | https://ens.dk/technologydata |
| M010-010 | WEM 2.16.6 | 29.11.2026 raportti; markkinaniukkuus ja CHP/sähkökattila | ? | alkuperäinen raportti ja aikasarjat paikannettava |

## Laskennallinen havainto (H/A, ei ennuste)
150 MWth, 4500 h/v, 40 v, 5 % laskentakorko, 35 % uutta omaa pääomaa. CAPEX 225/450/675/900/1125 M€; uusi oma pääoma 78,75/157,5/236,25/315/393,75 M€. Pääomakustannus = CAPEX * r/(1-(1+r)^(-n))/(MWth*h). Ei OPEXia, rakentamisaikaisia korkoja eikä toteutunutta tasetta. 225 M€ on kolmen sarjamoduulin alarajan aritmeettinen summa, ei kokonaislaitoksen tarjous. FOAK-kertoimet ovat stressitestejä, eivät todennäköisyysarvioita.

## Seuraavat tehtävät
1. Arkistoi ja tarkista M010-001–006 alkuperäislähteet; älä tee uutta yleishakua jo tunnistetuille lähteille.
2. Kuopion Energia ja kaupungin tilinpäätökset 2015–2025; emoyhtiö ja konserni erikseen.
3. CAPEX/OPEX, rakentamisaika, rahoitus, HaaS, takaukset, velanhoito, tuloutus ja keskeytysriski; sama toimitusvelvoite kaikille teknologioille.
4. OGAS3/Intel/Corvus-inventaario ja yhteys WEM:iin; vältä rinnakkaisia rekistereitä.
5. Vasta tämän jälkeen aktivoi lähteistetyt malliparametrit. Ei tietopyyntöjä.

Tallennuksen tila: keskustelutiedot siirretty, alkuperäistiedostot ja koneelliset syötteet vielä puuttuvat. Ei uusia koeajoja.

## 2026-12-05 — M010-001/002 lähdetarkistus
Alkuperäinen 213-sivuinen Company Description, 18.9.2026, avattu. Painettu s.98 (PDF s.101) ja s.105 (PDF s.108): 75–150 M€ on asiakkaan arvioitu EPC-hankintahinta yhdelle sarjavalmisteiselle reaktorille. Painetut s.35 ja 107 (PDF s.38 ja 110): 200–360 M€ on ensimmäisen kaupallisen laitoksen rakentamismenojen arvio vuosille 2029–2032, sisältää CAPEXin ja muita rakentamismenoja. Ei sitova tarjous eikä toteuma. S.100: EPC ja HaaS eroavat omistuksessa ja rahoituksessa; s.105–106: sopimuksesta tuotantoon arvio 5–7 vuotta, FOAK tavoite 2034. S.35: lisärahoitus ja kustannusylitys mahdollisia. Kuopion tilaajan kokonaisvastuu, liittymät, rahoituskorkojen sisältyminen ja FOAK-moduulimäärä eivät näistä kohdista selviä. Lähde varmennettu tekstinä; PDF-binääriä ei arkistoitu eikä SHA-256 laskettu. Ei aktiivista mallisyötettä. Jakelurajoitukset asiakirjan kansilehdellä ja s.i: säilytetään julkinen lähdelinkki, ei julkaista PDF-kopiota ilman oikeuksien tarkistusta.

## 2026-12-05 — M010-003 Calogena
CNDP:n hankesivu (päivitetty 15.9.2026): 35 MWth, mahdollinen 40 MWth, alustava hankekustannus 100–200 M€. Hankeyhtiön kuulemissivu 11.9.2026: ulkopuolisen konsultin arvio 104 M€, epävarmuus +40–100 %, korkea skenaario 208 M€; tavoitehinta 60 EUR/MWh, tyypillinen lämpösopimus 30 v; rakentaminen 2029, käyttöönotto 2032 ehdollisia luville. Johdannaiset 35 MWth: 2,971 / 4,160 / 5,943 M€/MWth (104 / 145,6 / 208 M€). Ei toteuma, ei sitova tarjous eikä kustannuskatto. Konsultin raporttia, kustannuserittelyä, hintavuotta ja rahoituskorkojen sisältymistä ei varmennettu. CNDP julkaisee hankearvion, ei riippumatonta kustannusauditointia. https://www.calogena.com/en/press-release-page/ (5.11.2026): 40 M€ Innovation Fund -tuki koskee erillistä Pierrelatten hanketta, ei Cadarachea tai Kuopiota. Alkuperäiset verkkosivut tarkistettu, PDF-kuulemisaineisto ja SHA-256 vielä puuttuvat. Ei aktiivista mallisyötettä. Kuopion vertailussa enintään neljä moduulia: 4 x 35 = 140 MWth, ei 150 MWth; 40 MWth vaihtoehto ei ole vahvistettu toteuma.

## 2026-12-05 — M010-004 Darlington
OPG Q1/2025, 13.5.2025: https://www.opg.com/news-resources/newsroom/release/opg-reports-2025-first-quarter-financial-results/ ; alkuperäinen neljän 300 MWe yksikön budjetti 20,9 mrd CAD sisältää korot, kustannusnousun ja riskivaraukset. Unit 1 6,1 mrd, yhteiset järjestelmät 1,6 mrd, yhteensä 7,7 mrd (release-quality estimate). Muut kolme 13,2 mrd johdannainen, määrittelyvaihe. Ominaiskustannukset 20,33 / 25,67 / 14,67 / 17,42 M CAD/MWe (ensimmäinen ilman yhteisiä / niiden kanssa / seuraavat keskimäärin / kaikki). Ei toteuma eikä vertailukelpoinen lämpöreaktorin EPC-hintaan.
OPG Q3/2026: https://www.opg.com/releases/opg-reports-2026-third-quarter-financial-results/ ; ensimmäisen yksikön 7,7 mrd CAD budjetti ja lokakuun 2030 kaupallinen käyttöönotto eivät enää odotettavasti toteudu. https://www.opg.com/projects-services/projects/nuclear/smr/darlington-smr/ ; uusi arvio olennaisilta osin valmis tavoitteen mukaan 2027 puolivälissä; keskeneräinen suunnittelu, FOAK-kompleksisuus, rakentaminen ja toimitusketjut. Ylityksen määrä tuntematon, ei keksittyä kerrointa. Luokka O ilmoituksen olemassaololle, A budjetille ja tulevalle aikataululle.
Rahoitus 23.10.2025: https://www.opg.com/releases/cgf-and-bof-announce-innovative-equity-investment-in-world-leading-opg-smr-project/ ; CGF enintään 2 mrd CAD, BOF enintään 1 mrd CAD, vähemmistöomistukset; OPG enemmistö ja operointi. Säännelty kustannusten kattaminen OEB:n valvonnassa, ei automaattista kaikkien ylitysten hyväksyntää. Kuopion mallissa erotettava EPC, kokonaisbudjetti, rahoituskulut, yhteiset järjestelmät, vaiheistus, omistajan vastuut ja kustannusten siirtomahdollisuus. Ei suoraa CAD/MWe -> EUR/MWth muunnosta. Verkkolähteet tarkistettu; PDF-kopio ja SHA-256 puuttuvat. Ei aktiivista mallisyötettä. Päivityspiste: OPG uusi budjetti 2027 puolivälissä.
