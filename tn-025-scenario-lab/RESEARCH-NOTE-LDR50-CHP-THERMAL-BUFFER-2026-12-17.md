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

## Ensimmäiset mallitulokset (lisäys 22.12.2026, Claude)
Malli `malli/s1_annual_buffer.py`, Kuopio 2024 (sää ja spot), idealisoitu hintaohjaus, tasapainotila. Kokeet `experiments/S1-buffer-sweep-2024.md` (ajo 51022859045) ja `experiments/S1-buffer-loss-2024.md` (häviöherkkyys), säädöstermit `parametrit/saantely-v0.1.json`. Mallitulos, ei mitattu eikä investointilaskelma.
1. Kuopion mittakaavassa varaston hyöty saavutetaan 15–30 GWh:lla. Ilman SMR:ää 15 GWh pudottaa lämpökeskusten tuotannon 5,6:sta 1,1 GWh:iin ja nostaa CHP-sähkön arvoa 12,2:sta 13,3 M€:on (0,8 GWh:iin verrattuna). 90 GWh ei lisää arvoa, ja häviöt (herkkyys 0,7–3,6 %/kk [H]) tekevät siitä huonomman: häviö 5–24 GWh vuodessa.
2. Kausivarasto ei ratkaise tasaisesti ajavan SMR:n kesäylijäämää. 95 MW:n SMR:llä (2 × LDR-50) käyttämätöntä lämpöä jää 143 GWh vuodessa myös 90 GWh:n varastolla; varastoon menee 30 GWh. Häviöt pienentävät hukkaa vain häviön verran. Tämä koskee tasaista ajoa: kuormaa seuraava tai kesällä pysäytetty SMR on eri koe.
3. SMR:n kanssa varasto siirtää Kuopiota sähkön tuottajasta käyttäjäksi: CHP-sähkö 55,8 → 46,0 GWh ja sähkökattila 72 → 92 GWh, kun varasto kasvaa 0,8:sta 90 GWh:iin.
4. Säädöksistä suurin kustannusriski on puun nollaluokitus päästökaupassa. Jos se poistuisi (EUA 64,8 €/t, 0,40 t/MWh), CHP-polttoaine nousisi 36,2:sta 62,3 €/MWh:iin ja vuosikulu noin 30 M€ (15 GWh, ei SMR:ää). Sähkökattilan veroluokka ja verkkomaksut liikuttavat kuluja 1–5 M€. Ajojärjestys ei muutu ilman SMR:ää, joten riski siirtyy lämmön hintaan, ei käyttötapaan.
5. Investoinnin kanssa (kokoiterointi `experiments/S1-buffer-size-2024.md`): käyttökulun säästö on enintään noin 1,5 M€ vuodessa. Uudella louhinnalla (Varanto-hinta 3,3 M€/GWh) paras koko on 1,5–2,5 GWh ja nettohyöty alle 0,15 M€ vuodessa; valmiin luolan hinnalla (Mustikkamaa 1,3 M€/GWh) 6–12,5 GWh ja enintään noin 0,5 M€ vuodessa. SMR:n kanssa lisävarasto ei maksa itseään takaisin. Kuopiossa ei tunneta valmista sopivaa luolaa. Kohdan 1 "hyöty" tarkoittaa käyttökulua, ei kannattavuutta.
6. Huipputehon arvo (`experiments/S1-buffer-capacity-2024.md`): mitoittava tilanne on Haapaniemen yksikön vika pakkasella (N1, 72 h [H]). 12,5 GWh korvaa 74 MW ja 30 GWh 187 MW lämpökeskustehoa nykyiseen akkuun verrattuna; arvo 0,46 ja 1,16 M€/v, jos kattilat muuten uusittaisiin. Valmiin luolan hinnalla paras koko nousee noin 12,5 GWh:iin (netto noin 1 M€/v), uudella louhinnalla se pysyy 2,5 GWh:ssa (noin 0,2 M€/v). Kattilateho on halpaa suhteessa varastoon.
Rajat: yksi vuosi (2024), ei käyttö- ja kunnossapitokustannuksia varastolle, varaston lataus- ja purkutehot kiinteät (120 / 200 MW), ei monivuotista eikä kylmän tyynen jakson stressiä. Vastahypoteesi (pääoma ja häviöt ylittävät hyödyn) pitää uuden louhinnan hinnalla yli noin 4 GWh:n varastoille; huipputehon arvo ei muuta tätä uuden louhinnan hinnalla.

## Myöhempi koe
Sama tuntikuorma ja sää/sähköhintasarja, sama toimitusvarmuus: vertaile CHP-painotteista vertailua, SMR ilman suurta varastoa, CHP + varasto, SMR + varasto sekä CHP + SMR + varasto. Sähkökattila ja hukkalämpö yhteismitallisesti. Herkkyys esimerkiksi 0, 1, 5, 15, 30, 90 GWhth ja erilliset lataus/purkutehot; ei paikallisia toteutettavuusväitteitä.
Tuntitase: E(t+1)=E(t)+eta_c*Q_c*dt-Q_d*dt/eta_d-loss(t)*dt. Rajaa E, lataus ja purku, lämpötilan käyttökelpoisuus, alkutila/lopputila sekä suojattu reservi. Ei ilmaista energiaa alkutilasta. Monivuotinen tarkastelu ja kylmä/tyyni jakso; häiriössä apusähkö, pumput ja verkon toimintakyky erikseen.
Mittaa kokonaiskustannus, tuotannon käyttöaste, CHP-sähkön arvo, polttoaine, hukattu lämpö, huippukattilat, sähköverkon samanaikainen kuorma, varaston häviöt ja täyttöaste, kattamaton lämpö sekä häiriökesto. Tarkista myös geologia, lämpötilakerrostuneisuus, lämmönsiirtimet, lupa- ja turvallisuusrajat.
Vastahypoteesi: varaston pääoma, häviöt ja rajallinen käyttöaste ylittävät saavutetun hyödyn; pienempi puskuri tai muu tuotantoyhdistelmä on edullisempi. Suuri varasto voi myös olla täynnä ennen ylituotantojaksoa tai tyhjä ennen kylmäjaksoa.
Ei uusia hyväksyttyjä mallisyötteitä. Ei muutoksia TN-025:n jäädytettyihin kokeisiin tai Tikkaan.
