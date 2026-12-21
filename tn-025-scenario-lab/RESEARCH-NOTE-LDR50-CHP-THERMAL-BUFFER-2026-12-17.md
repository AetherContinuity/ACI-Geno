# TN-025 — LDR-50, CHP ja lämpöbufferi
17.12.2026 | Välimuistio, avoin tutkimushypoteesi. Ei mallimuutos eikä investointisuositus.

## Heräte
Marko Ruotsalainen: LDR-50:n merkitystä on saatettu aliarvioida arvioimalla tuotantoa liian suoraan hetkellisen kulutuksen kautta. Suuri lämpövarasto voi erottaa tuotannon ja kulutuksen ajallisesti. SMR ja kunnallinen CHP voivat toimia tasaisemmin tai CHP sähkömarkkinan mukaan; sähkökattila ja hukkalämpö täydentävät kokonaisuutta. Varasto ei itsessään tuota energiaa.

## Vertailukohde
Vantaan Energian Varanto: 90 GWhth, 200 MW purku, 2 × 60 MW sähkökattilat, 1,1 milj. m³ prosessitiloineen, enintään 140 °C, kustannusarvio 300 M€, tavoite 2030. Hanketoimijan ilmoittamia suunnitteluarvoja, ei toteutuneita suoritusarvoja.
https://www.vantaanenergia.fi/tietoa-meista/hankkeet/varanto/
90 GWh / 200 MW = 450 h (18,75 vrk); 90 GWh / 50 MW = 1800 h (75 vrk) ideaalinen lataus ilman samanaikaista kulutusta tai häviöitä. Sähkökattilateho ei todista SMR-latauksen rajaa. Varannon kustannusta ei skaalata lineaarisesti Kuopioon.

## Kytkentä TN-025:een
Ks. S1-SMR-lahteet.md ja S1-Satama-varastoarkkitehtuuri.md. Nykyinen hankekehys enintään 150 MWth, teknologiavalinta avoin. Ei oleteta CHP:n poistamista. LDR-50 50 MWth on skenaariomoduuli; todelliset käyttörajat, kustannukset, käytettävyys ja lämpötilatasot varmennettava. CHP:n sähköntuotanto, polttoaine ja lämpö ovat kytkettyjä; tasainen käyttö ei aina ole optimaalista.

## Bufferi joustona (lisäys 21.12.2026, Marko ja Claude)
Varasto irrottaa jokaisen yksikön ajon lämmön kulutushetkestä: CHP voi ajaa sähkön hinnan mukaan, sähkökattilat ladata halvoilla tunneilla, lämpöpumput ja kattilat kytkeytyä pois tiukkoina tunteina ja SMR ajaa tasaisesti. Kaksi rajausta:
1. Jousto on yhteistä, ei kertautuvaa. Kaikki käyttävät samoja gigawattitunteja. Pitkässä kylmäjaksossa varasto purkautuu samalla kun CHP ajaa täydellä teholla ja kattilat ovat pois päältä. Kun varasto tyhjenee, kaikkien jousto loppuu yhtä aikaa. Kylmäjakson alun täyttöaste ratkaisee enemmän kuin koko. Kääntöpuoli: sähkökattiloiden lataus kylmäjaksolla lisää huippukuormaa.
2. Sähkö- ja lämpöjärjestelmä mitoittavat bufferin eri tavoin. WEM:n talven 2025–2026 tiukat jaksot (RP_margin < 0,6) kestivät enintään 2,75 h ja kertyivät enintään 7,25 h vuorokaudessa (`tieto/analyysit/tiukat-jaksot/tulos-talvi-2025-2026.json`). Sähköjärjestelmän jouston turvaamiseen riittää tuntien tai muutaman vuorokauden varasto. Kausivaraston kokoluokka (Varanto 90 GWh) tarvitaan, kun tasaisesti ajavan SMR:n lämpöä siirretään kesästä talveen. Ne ovat eri peruste ja eri investointi. Talven 2025–2026 kestot ovat lähtötaso, eivät tulevan järjestelmän mitoitusarvo.

## Myöhempi koe
Sama tuntikuorma ja sää/sähköhintasarja, sama toimitusvarmuus: vertaile CHP-painotteista vertailua, SMR ilman suurta varastoa, CHP + varasto, SMR + varasto sekä CHP + SMR + varasto. Sähkökattila ja hukkalämpö yhteismitallisesti. Herkkyys esimerkiksi 0, 1, 5, 15, 30, 90 GWhth ja erilliset lataus/purkutehot; ei paikallisia toteutettavuusväitteitä.
Tuntitase: E(t+1)=E(t)+eta_c*Q_c*dt-Q_d*dt/eta_d-loss(t)*dt. Rajaa E, lataus ja purku, lämpötilan käyttökelpoisuus, alkutila/lopputila sekä suojattu reservi. Ei ilmaista energiaa alkutilasta. Monivuotinen tarkastelu ja kylmä/tyyni jakso; häiriössä apusähkö, pumput ja verkon toimintakyky erikseen.
Mittaa kokonaiskustannus, tuotannon käyttöaste, CHP-sähkön arvo, polttoaine, hukattu lämpö, huippukattilat, sähköverkon samanaikainen kuorma, varaston häviöt ja täyttöaste, kattamaton lämpö sekä häiriökesto. Tarkista myös geologia, lämpötilakerrostuneisuus, lämmönsiirtimet, lupa- ja turvallisuusrajat.
Vastahypoteesi: varaston pääoma, häviöt ja rajallinen käyttöaste ylittävät saavutetun hyödyn; pienempi puskuri tai muu tuotantoyhdistelmä on edullisempi. Suuri varasto voi myös olla täynnä ennen ylituotantojaksoa tai tyhjä ennen kylmäjaksoa.
Ei uusia hyväksyttyjä mallisyötteitä. Ei muutoksia TN-025:n jäädytettyihin kokeisiin tai Tikkaan.
