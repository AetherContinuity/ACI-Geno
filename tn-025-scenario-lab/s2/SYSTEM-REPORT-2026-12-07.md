# ACI · TN-025 Satama S2 — järjestelmä- ja tutkimusraportti
7.12.2026 | v0.4 | Kuopio | tutkimus, ei investointisuositus

## Tiivistelmä
Satama on kronologinen oppimisalusta, ei valmis voimalaitossuunnitelma. Se tutkii sähkön, lämmön, hiilen ja kemiallisen varannon yhteistoimintaa sekä yrityksen taloutta, kaupungin omistajariskiä ja kansallista kestokykyä. Satama Light lisää vaiheittaisen investoinnin ja mahdollisuuden olla laajentamatta. Kahdeksan investointitestiä läpäisty [ajossa 47719191040](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47719191040). Kannattavuutta ei ole osoitettu.

## 1. Institutionaalinen rakenne
TN-018:n adaptiivisen alustan ajatusta sovelletaan siten, että koordinoiva instituutio säilyy, teknologiat ja sopimukset vaihtuvat. Kuopion Energia voisi olla integraattori, ei välttämättä kaikkien moduulien omistaja. Kaupunki asettaa omistajatavoitteet ja rahoitusraamit. Ulkoiset lämpö- ja CO2-toimittajat ovat itsenäisiä yrityksiä. Sopimukset eivät itsessään takaa fyysistä toimitusta. CORVUSin tavoiterooli on havaintojen välitys, TIKKA:n tutkimusnäyttö, Hakan aineistoyhteydet ja WEM:n toimintaympäristö; automaattista yhteistoimintaa ei ole osoitettu. TN-018:n alkuperäistä tekstiä ei tässä katselmuksessa tarkistettu.

## 2. Fyysinen järjestelmä
Sähköverkko -> elektrolyysi -> H2-puskuri -> metanointi (+ CO2) -> CH4-varanto -> moottorit -> sähkö ja lämpö. Talteenotettu lämpö, CHP, sähkökattila, lämpövarasto ja verkostopuskuri palvelevat kaukolämpökysyntää. HP2:n jatko, modernisointi ja poistuma, HP3, SMR, Mustakorpi ja VolagHy ovat erillisiä vaihtoehtoja. Ulkoinen lämpö ei ole automaattisesti ilmaista eikä aina käytettävissä. Biometaani ja ostettu kaasu erotettava alkuperältään. Hiilen kierto ei tarkoita nollapäästöjä: CO2-lähde, metaanivuodot, sähkö ja elinkaari ratkaisevat.
S1 säilyy referenssinä. S2:n O-kerros laskee kronologisen käytön, R käyttää samaa ydintä häiriöissä, I kuvaa investointien ajoitusta. I on vielä osittainen. Tuntitilan varannot siirtyvät seuraavaan tuntiin. Lämpö- ja sähköpäätökset kytkeytyvät CHP:n kautta. Nykyinen ohjaus on heuristinen, ei todistettu optimi tai MPC.

## 3. Aineisto ja toistettavuus
2024 ja 2025 sää- ja hintareplay, paikallinen kysyntä mallinnettu eikä mitattu tuntisarja. Sää-, markkina- ja laitosvuosi erotetaan. Historiallinen replay ei ole ennuste. FMI:n interpoloinnit ja hintaproxyn mahdollinen carry-forward dokumentoitava. Reserviaineiston aukot säilytetään näkyvinä. Käytetään olemassa olevia aineistorekistereitä, ei päällekkäisiä hakuja. Tuntiaineiston pysyvä arkisto puuttuu; Actions-artefaktit vanhenevat.

## 4. Tutkimusnäyttö
Lähteet: [kumulatiivinen synteesi](RESEARCH-SYNTHESIS.md), [havaittu sää ja hinta / synteettinen stressi](verified-observed-results-2026-12-06.json), [ulkoinen lämpö](verified-external-heat-control-results-2026-12-06.json), [K00](verified-k00-annual-results-2026-12-07.json).
* Synteettinen 753 h stressi: vertailuvaje 6312.42 MWh, hintakäyttö 4876.35 MWh, varanto-ohjaus 35.17 MWh. Ei saariverkkonäyttöä; 50 MW stressiraja, +25 % kysyntä. Jäännösvajeen mekanismi avoin.
* Kolme 18.434 MW moottoria ja 15 GWh kiinnostava mitoitus aiemmassa stressiseulassa, ei yleinen riittävyystakuu. 20 MW elektrolyysi / 1000 kg/h metanointi kiinnostava, ei todistettu optimi.
* Verkostopuskuri 0–75.6 MWh kasvatti yksinkertaisella hintasäännöllä ostosähkökustannusta 0–54034 euroa. Polttoainesäästö ja loppulämpö arvostamatta. Ei hydraulista validointia.
* Reservivaste 20 MW tapauksessa 764.30 MWh ylös ja 836.58 MWh alas aiemmassa parivertailussa. Hypoteettinen pyyntö, ei hyväksytty kauppa. Dynaaminen tarjouskoe uusittava korjatulla laskennalla.
* Ulkoisen lämmön 12 tapausta: kolme ohjausta identtisiä kussakin lämpötasossa. 10/35/60/110 MW tarjonnalla ostosähkökustannus 25.488/26.611/28.358/32.873 M€. Ei nettoarvoa; CHP:n syrjäytyminen mahdollinen mekanismi, ei todistettu polttoainesäästö. Ei lämpöpumppu- tai sopimusmallia.
* K00: 8784 h, 2024, 20 MW ALK, 3 moottoria, 15 GWh, tyhjä alku, Mustakorpi 50 MW ja VolagHy 10 MW, ei reservireplayta. Vertailu 540.026 GWh ostosähköä, 26.960 M€; Satama 632.972 GWh, 28.235 M€, loppuvaranto 14.942 GWh. Lisäostosähkö 92.946 GWh ja 1.276 M€. Molemmissa lämpövaje nolla ja sähkövaje numeerinen. Diagnostiikan on/off yhtäläisyys tässä kokeessa; 150 MW ei sitonut. Normaaliajon keinotekoinen raja poistettu, numeerinen katto ei ole verkkokapasiteetti. Ei täyttä regressiota eikä kannattavuustulosta.

## 5. Talous ja Satama Light
Tuntitalous: ostot, myynnit, polttoaine, CO2, lämpö, verot, siirto, päästöt, käynnistykset, huolto ja varantojen vaihtoehtoiskustannus. Nykyinen diagnostiikka on osittainen: puuttuva kustannus on null, ei nolla. Täysi nettoarvo, reservitilitys, CAPEX ja elinkaari kesken. Ehdokasparametrit passiivisia; 940 EUR/kW moottorivoimalan vertailuhinta ei varmennettu toimitussisältö. Kaasuvaraston teknologia ratkaisee hinnan. Ei eri vuosien tariffien sekoitusta.
Light 1/2/3: 10/20/30 MW elektrolyysi, 500/1000/1500 kg/h metanointi, 1/2/3 moottoria, 5/10/15 GWh CH4. Tutkimuskoot, ei mitoitussuositus. 750 EUR/kW moottorioletuksella 13.8255 M€ ensimmäinen yksikkö, 41.4765 M€ kolme heti; vaiheittain vuosina 0/3/6 ja 10 % laajennuslisällä 44.2416 M€ nimellisesti. Ei koko ketjun kustannus eikä sama palvelu eri vuosina. Diskonttaus 5 % tutkimusoletus. Sopimuspohjainen laajennus ja lykkäys vertailuun; sopimuspolkua ei vielä toteutettu.
Investointigate: kaksi positiivista vuosikassavirtaa, käytettävyys >=95 %, lisäinvestoinnin NPV >0, rahoitus riittää. Puuttuva näyttö -> defer. Ehdot täyttävä -> eligible_for_review, ei automaattinen hyväksyntä. Rajat alustavia. Kahdeksan testiä onnistui; vuosilaskentakytkentä puuttuu.
SMR:n 50 MWth moduuli ja Sataman 18.434 MWe moottori eivät ole sama palvelu. Moottorin osainvestointia ei verrata koko SMR-laitokseen kannattavuusväitteenä. SMR ja Satama voivat täydentää toisiaan.

## 6. Ohjaus ja käyttöliittymä
Kiinteä sääntö, hetkellinen talousohjaus, kausaalinen 24/72/168 h ennakointi ja todistettu täydellisen tiedon vertailuraja ovat erillisiä kokeita. Nykyinen ennakointi käyttää historiapohjaista heuristiikkaa. Lämpöohjausten identtisyys on vastanäyttö erottelukyvystä kyseisessä kokeessa. Päätösten aktivaatio ja sitovat rajoitteet vielä puutteellisesti kirjattu. HTML-vuosiraportti ja tuntiraportti olemassa, [tuntiartifakti](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47715160484#artifacts); ei vielä auditoitu interaktiivinen energiapeli.

## 7. Päivitetty tutkimusjärjestys
[Protokolla v0.2](experimental-protocol-v0.2.md) säilyttää K00–K06 järjestyksen. K00 osittainen, ennen K01 täydennetään tuntitalous ja päätösmuuttujat. K01 72 h erottelukoe; K02 historiallinen normaalivuosi; K03 tuotantorakenne ja elinkaaritalous, mukaan Light ja sopimuspolut; K04 tulevaisuus ja markkinat; K05 häiriöt luonnollisesta varannosta; K06 varautumisen kustannus ja maksaja. Ei uusia kaupunkeja.
## 8. Johtopäätös
Kronologinen tutkimusydin toimii useissa kokeissa. Taloudellinen ja institutionaalinen integraatio on keskeneräinen. Sataman arvo voi syntyä joustosta, lämmöstä, varannosta ja päätösvapaudesta, mutta niiden kustannus ja vaihtoehtoinen arvo on osoitettava. Negatiiviset tulokset säilytetään. Ei investointipäätöstä, ei todistettua pääomakeveyttä koko järjestelmälle.
