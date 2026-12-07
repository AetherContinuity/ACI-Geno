# TN-025 K-PÄÄTÖS — Kuopion energiayhtiön strategiat epävarmojen hankkeiden oloissa

**Ennakkokirjaus v0.1** · 7.12.2026 · lukitaan yhdistämällä · ei ajettu

## 1. Kysymys

Mitä kaupungin kannattaa tehdä Kuopion Energialle, kun ei tiedetä, toteutuvatko Mustakorpi, VolagHy ja pienydinvoimala, ja milloin kukin vaihtoehto on lukittava?

S2 tutkii, miten Satama käyttäytyy. Tämä koe kysyy, mikä energiayhtiön strategia kestää hankkeiden toteutumisen ja toteutumatta jäämisen. Kaupungin konsernijaosto päättää 7.12.2026 energiaomistusten strategisen selvityksen käynnistämisestä; selvitys valmistuu tavoitteen mukaan kesällä 2027, eikä käynnistäminen ole päätös omistusjärjestelyistä ([S1-energiaomistus](S1-energiaomistus-2026-12-04.md)).

## 2. Strategiat

Nimet [s2/asset-transition.md](s2/asset-transition.md):n tunnuksiin sidottuina. Strategia on yhtiön valinta, ei hanke.

| ID | Strategia | Asset-transition | Omistajan pääoma |
|---|---|---|---|
| P1 | HP2:n käyttöiän jatko tai modernisointi, HP3 jatkaa | A / B | modernisointi |
| P2 | SMR omana investointina, HP2 poistuu noin 2035 | C + SMR | FOAK tai sarja |
| P3 | SMR ulkopuolisena hankeyhtiönä ja pitkänä lämmönostosopimuksena (HaaS) | C + SMR | ei pääomaa; ostovelvoite |
| P4 | Satama Light vaiheittain, HP2 poistuu | D | vaiheittainen |
| P5 | Integraattori (TN-018): yhtiö omistaa verkon ja varakapasiteetin, ostaa perustuotannon ulkoisilta | C + ulkoiset | varakapasiteetti |
| P6 | Ostetun kaasun varasto ja moottorit ilman elektrolyysiä ja metanointia, HP2 poistuu | C + varasto | moottorit ja varasto |

P6 on P4:n vertailukohta. Sama varasto (sama muoto ja koko) ja samat moottorit, polttoaineena ostettu LNG tai biometaani. Jos P4 ei ole P6:ta parempi millään mittarilla missään tilassa, elektrolyysi ja metanointi eivät kuulu varmuusperusteeseen, vaan niiden peruste on hiilen kierto ja osaaminen, joka hinnoitellaan erikseen.

Omistusrakenteen muutos (myynti, kumppani) ei ole strategia tässä mallissa: se siirtää samat riskit ostajalle hintaan, jota malli ei arvioi. Se kirjataan vertailukohdaksi, ei ajeta.

P5:n riskinjako on TN-018:ssa määrittelemättä. Koe ajaa P5:n kahdella variantilla: P5a, jossa ostosopimukset ovat take-or-pay, ja P5b, jossa ne ovat joustavia ja integraattori kantaa varakapasiteetin. Jos tulokset eroavat, TN-018 tarvitsee riskinjakoluvun ennen kuin sitä voi esittää kaupungin vastaukseksi.

## 3. Maailmantilat

| Tekijä | Tilat | Lähde |
|---|---|---|
| Mustakorpi | rakentuu (500 MW kuorma, hukkalämpö 0 / 10 / 20 % lämmityskaudella) · ei | [S1-syotteet](S1-syotteet.md) [L44]; [S1-Mustakorven-hukkalampo](S1-Mustakorven-hukkalampo.md) |
| VolagHy | rakentuu (250 MW, 640 GWh/v lämpöä) · ei | S1-syotteet [L23] |
| SMR | ajallaan 2034 · myöhässä 2038 · ei toteudu | TN-025 §03; 2038 on [H] |
| SMR:n kustannus (P2) | FOAK 200 / 280 / 360 M€, sarja 75–150 M€/reaktori | `s2/economic-parameter-candidates.json`, alkuperäislähde varmentamatta |
| Sää ja hinta | 2024 normaali · talvi 2025–26 havaittuna | K-TALVI (erillinen ennakkokirjaus) |

Tiloille ei anneta todennäköisyyksiä. Odotusarvoa ei lasketa.

## 4. Mittarit

Mittareita ei yhdistetä indeksiksi. Kullekin lasketaan oma katumusmatriisi (strategian tulos miinus kyseisen tilan paras tulos).

1. Lämmön vuosikustannus €/MWh: muuttuvat kulut ja pääoman annuiteetti. Puuttuva kustannus on `null`, ei nolla; tapaus, jossa summa sisältää `null`-arvon, raportoidaan osasummana.
   - HP2:n modernisoinnin kustannusta ei arvata. P1:lle raportoidaan tasapainopiste: modernisointikustannus, jolla P1 on kussakin tilassa yhtä hyvä kuin paras muu strategia.
   - HaaS-hinta (P3, P5) on vaihteluväli. Alaraja on SMR:n pääomakustannus energiaa kohden rekisterin CAPEX-väleillä (myyjän on katettava ainakin se). Yläraja on kalleimman vaihtoehtoisen lämmön kustannus samassa tilassa.
   - Varaston (P4, P6) kustannukseen kuuluvat nesteytyksen sähkö ja pääoma sekä kiehumishäviö rekisterin vaihteluväleillä.
2. Talven paikallinen ohjattava sähköteho (MW) ja tuontihuippu kylmimmällä 168 tunnilla.
3. Lämpövaje N-1-tilanteessa (suurin yksikkö pois), MWh.
4. Omistajan riskissä oleva pääoma M€ ja ostovelvoitteen nykyarvo M€ erikseen.
5. Lukittumisvuosi: viimeinen vuosi, jona strategia on päätettävä, jotta se on käytössä HP2:n poistuessa noin 2035.

## 5. Hypoteesit

**H1 (optiokonflikti, kynnysmuoto).** HP2:n modernisoinnin läpimenoaikaa (2–6 v) ja SMR:n rakentamislupavuotta (2028–2033) ei arvioida, vaan ne pyyhkäistään. Tulos on raja: optiokonflikti syntyy niissä yhdistelmissä, joissa P1 on lukittava ennen kuin lupavaihe on havaittavissa (P1:n lukittumisvuosi = HP2:n poistumisvuosi − läpimenoaika). Hypoteesi: konflikti syntyy yli puolessa pyyhkäistyistä yhdistelmistä. Kumoutuu, jos osuus on enintään puolet. Raja raportoidaan sellaisenaan, jotta kaupunki voi tarkistaa sen yhdellä toimittajakyselyllä.

**H2 (ei dominoivaa strategiaa).** Yksikään strategia ei ole jokaisessa tilassa paras mittareilla 1–4. Jos yksi strategia dominoi, tulos kirjataan sellaisenaan: vastaus olisi ollut pääteltävissä ilman tuntimallia, eikä mallilla ole tähän kysymykseen lisäarvoa.

**H3 (kesäkuorman kilpailu).** Tilassa, jossa VolagHy ja SMR (150 MWth) toteutuvat, yli 25 % SMR:n käytettävissä olevasta lämmöstä kesä–elokuussa jää verkolta ottamatta. Kumoutuu, jos osuus on enintään 25 %. Mustakorven hukkalämpö lisätään erikseen 10 ja 20 %:n tasoilla.

**H4 (riskinjako).** P5a:n ja P5b:n järjestys mittareilla 1 ja 4 eroaa vähintään yhdessä tilassa. Kumoutuu, jos järjestys on sama kaikissa tiloissa; silloin TN-018:n riskinjako-aukko ei ole tämän kysymyksen kannalta olennainen.

## 6. Edellytykset ennen ajoa

1. Parametrien resolveri: jokainen ajossa käytetty luku rekisteristä (arvo, yksikkö, luokka O/P/S/A/H/?, lähde, hintavuosi). Rekisteröimätön luku kaataa ajon.
2. S0-referenssi vuoden 2024 kalustolla: sähkökattila (vastaanotettu 10.6.2026) ei kuulu vuoden 2024 referenssiin.
3. HP2 ajojärjestykseen, ei vakiotuotannoksi.

## 7. Rajaukset

Kysyntä on mallinnettu, ei mitattu. Satama Lightin, modernisoinnin ja moottoreiden CAPEX ovat varmentamattomia ehdokkaita; tulokset ovat ehdollisia niille. Lämmönostosopimusten hintoja ei ole julkisesti saatavilla, joten P3:n ja P5:n hinta on skenaariomuuttuja (vaihteluväli kirjataan ennen ajoa resolveriin). Malli ei arvioi omistusjärjestelyn hintaa, oikeudellista soveltuvuutta (EED 26 art.) eikä lupien myöntämistä.
