# TN-025 — S0: Kolme tasetta ja laskennan rajat

**Tila:** työluonnos 0.1  
**Päiväys:** 2026-12-02  
**Perusta:** S0-baseline.md; Kuopion Energian vuoden 2024 raportti sekä vuosien 2026 käyttömuutoksia koskevat yhtiön tiedotteet.  
**Tarkoitus:** erottaa sähkö-, lämpö- ja polttoainetaseet ennen S1-hankkeiden lisäämistä. Tämä ei ole tuntimalli eikä kaupungin täydellinen energiatase.

---

## 1. Laskennan säännöt

Jokainen luku kuuluu johonkin seuraavista luokista:

- **Toteutunut / raportoitu:** lähteen ilmoittama vuosiluku tai laitetieto.
- **Johdettu:** lähdeluvuista laskettu erotus tai suhde.
- **Suunniteltu:** hankkeen tai laitoksen ilmoitettu suunnitteluarvo.
- **Oletus:** skenaariota varten asetettu arvo, jota ei ole vielä varmennettu.
- **Avoin:** tarvittavaa tietoa ei ole käytettävissä.

MW on tehoa, MWh/GWh energiaa. Vuosienergia ei osoita käytettävissä olevaa tehoa kylmänä talvituntina. Nimellisteho ei osoita toimitusvarmaa tehoa. Eri järjestelmärajojen lukuja ei saa summata ilman rajojen yhteensopivuuden tarkistusta.

## 2. Sähkötase

### 2.1 Vuoden 2024 raportoidut luvut

| Erä | Määrä | Luonne |
|---|---:|---|
| CHP:n bruttosähköntuotanto, Sankey | 247,9 GWh | Raportoitu |
| CHP:n oma sähkönkäyttö, Sankey | 52,2 GWh | Raportoitu |
| Verkkoon/nettona jäävä tuotanto | 195,7 GWh | Raportoitu; 247,9 − 52,2 |
| Ostosähkö | 14,7 GWh | Raportoitu |
| Sähkön hankinta/myynti -taulukon kokonaismäärä | 210,4 GWh | Raportoitu |
| Jakeluverkon siirretty energia | 606,7 GWh | Raportoitu |
| Jakeluverkon huipputeho | 121,17 MW | Raportoitu, 2024 |

**Täsmäytys:** 247,9 − 52,2 = 195,7 GWh. Lisäksi 195,7 + 14,7 = 210,4 GWh. Taulukon 210,4 GWh on hankinta-/myyntitarkastelun summa, ei Kuopion koko sähkönkulutus. Jakeluverkon 606,7 GWh kuvaa eri järjestelmärajaa. Näitä ei pidä yhdistää yhdeksi paikallisen tuotannon ja kulutuksen taseeksi.

### 2.2 Mitä S0:n sähkötaseesta voidaan päätellä?

- Kuopion Energian CHP-tuotannon raportoitu netto-osuus oli 195,7 GWh vuonna 2024.
- Jakeluverkon vuosisiirto 606,7 GWh ja huipputeho 121,17 MW kuvaavat jakeluverkon kuormaa, eivät suoraan kaupungin kaikkea sähkönkulutusta tai kaikkien liittymien samanaikaista huippua.
- Vuoden 2026 sähkökattilan 60 MW on ensisijaisesti **sähkön kulutusta**, ei sähköntuotantoa. Sen lämpöteho on ilmoitettu 60 MW. Se on siten sähköjärjestelmän kuormaa ja lämpöjärjestelmän tuotantokapasiteettia.
- Pitkälahti ei ole enää sähköä tuottava biokaasumoottorilaitos: sähköntuotanto päättyi 31.5.2026. Uusi konttikattila tuottaa noin 3–4 MW lämpöä.

### 2.3 Sähkötaseen avoimet tiedot

1. Kuopion Energian sähköntuotannon ja oman käytön tuntisarjat.
2. Sähkökattilan tuntikohtainen käyttö, huipputeho, vuosienergia ja sähkön hankintatapa.
3. Kaupungin/alueen todellinen tuntikulutus ja liittymäkohtaiset kuormat; jakeluverkon 606,7 GWh ei yksin riitä.
4. CHP-yksiköiden nykyinen nettosähköteho, käytettävyys, minimikuorma ja käynnistysajat.
5. Sähköverkon siirtorajoitteet ja mahdollinen saarekekäyttö.

**S0:n nykyinen tulos:** vuositasoinen tuotanto- ja verkkosiirtoinventaario on olemassa, mutta paikallisen sähköjärjestelmän tuntitase ja talven toimitusvarma teho eivät ole vielä laskettavissa.

## 3. Lämpötase

### 3.1 Vuoden 2024 raportoidut luvut

| Erä | Määrä | Luonne |
|---|---:|---|
| Haapaniemen kaukolämmön huipputeho | 300 MW | Raportoitu (Kuopion Energia 12.3.2025 ja 10.6.2026; TN-025 [L38][L39]) |
| Kaukolämmön tuotanto yhteensä | 1 015,6 GWh | Raportoitu |
| Haapaniemen tuotanto | 984,9 GWh | Raportoitu |
| Erillistuotanto + Pitkälahden CHP | 30,7 GWh | Raportoitu |
| Lämmön myynti | 942,2 GWh | Raportoitu |
| Tuotannon ja myynnin erotus | 73,4 GWh | Johdettu; ei sellaisenaan verkkohäviö |

Erotus 1 015,6 − 942,2 = 73,4 GWh sisältää järjestelmärajojen ja raportointitavan vuoksi muutakin kuin yksinkertaisesti putkiston lämpöhäviötä. Sitä ei nimetä häviöksi ennen raportin kaikkien virtojen täsmäytystä.

Raportin Sankey-kuvassa kaukolämpöverkkoon syötetty energia on 1 016,1 GWh ja myynti 942,0 GWh. Kuvan ja taulukon pienet erot jäävät tässä versiossa avoimiksi.

### 3.2 Vuoden 2026 tunnetut muutokset

- **Sähkökattila:** 60 MW sähkötehoa ja 60 MW lämpötehoa; koekäyttö hyväksyttiin kesäkuussa 2026. Käyttötunnit, vuosienergia ja varaajan energiasisältö eivät ole vielä tiedossa. Yhtiö kuvaa kattilaa myös varalämmönlähteeksi (TN-025 [L40]); se on varalähde polttoainekatkossa, ei sähköpulassa. Luokka: ehdollinen.
- **Pitkälahti:** biokaasumoottorin sähköntuotanto päättyi 31.5.2026. Uusi konttikattila tuottaa noin 3–4 MW lämpöä. Gasumin toimitussopimuksen ilmoitettu kesto on 31.5.2029 asti.
- **Haapaniemi 2:** käytön päättymisen suunnitteluvuosi noin 2035. Eliniän jatkaminen käsitellään erillisenä skenaariomuuttujana, ei S0:n toteutuneena kapasiteettina.
- **Lämpöakku:** käytössä, mutta tässä käytetyistä lähteistä ei saada luotettavaa MWh-kapasiteettia, lataus-/purkutehoa eikä lämpötilarajoja.

### 3.3 Huippu- ja varalämpökattilat: nimellisteholuettelo

Kuopion Energian laitossivun luettelossa mainitaan seuraavat öljykattilat ja biokaasukattila:

| Sijainti | Lueteltu teho |
|---|---:|
| Iloharju | 2 × 40 MW |
| Jynkkä | 2 × 12 MW |
| Niirala | 2 × 40 MW |
| Pitkälahti, öljy | 2 × 30 MW |
| Pitkälahti, kaatopaikkakaasu | 3 MW |
| Päiväranta | 2 × 12 MW |
| Rautaniemi | 40 MW |
| Saarijärvi | 40 MW |
| Kelloniemi, siirrettävät | 2 × 3,7 MW |
| Neulamäki, siirrettävä | 3,7 MW |
| **Luettelon summa** | **362,1 MW** |

**Suhde huippuun:** luettelon nimellisteho 362,1 MW ylittää Haapaniemen 300 MW:n huipputehon. Tämä ei osoita varmuutta: valtaosa on öljykattiloita, joiden polttoainevarastoja ei tunneta.

**Tärkeä rajaus:** 362,1 MW on verkkosivun laiteluettelosta laskettu nimellistehojen summa. Se ei ole vahvistettu toimitusvarma lämpöteho. Käytettävyys, polttoainevarastot, kattiloiden kunto, yhteiset verkko- ja pumppausrajoitteet, käynnistysajat sekä samanaikainen käytettävyys on tarkistettava. Pitkälahden uusi 3–4 MW biokaasukonttikattila on erillinen yksikkö eikä sama asia kuin luettelon 3 MW kaatopaikkakaasukattila.

### 3.4 Lämpötaseen avoimet tiedot

1. Kaukolämmön tuntikohtainen kysyntä vähintään kylmänä talviviikkona ja kesäjaksona.
2. Tuotantolaitosten tuntikohtainen lämpöteho, minimikuorma, hyötysuhde ja käytettävyys.
3. Lämpöakun MWh, MW, lämpötilatasot ja todellinen käyttöstrategia.
4. Varakattiloiden polttoainevarastot, käyttövalmius ja yhteiset verkon pullonkaulat.
5. Lämpöverkkoon toimitettavan hukkalämmön lämpötilat, lämpöpumppujen sähkönkulutus, kausiprofiili ja todellinen vastaanottokyky.
6. Kesäajan lämpönielu: kuinka paljon lämpöä voidaan käyttää ilman, että olemassa oleva tuotanto syrjäytyy tai lämpöä joudutaan hylkäämään.

**S0:n nykyinen tulos:** vuosituotanto ja myynti tunnetaan. Lämpöjärjestelmän nimellisiä varalaitteita voidaan inventoida, mutta toimitusvarmaa lämpötehoa tai tuntikohtaista ylijäämää ei vielä voi laskea.

## 4. Polttoainetase

### 4.1 Vuoden 2024 raportoidut polttoaine-energiat

| Polttoaine | Energia |
|---|---:|
| Öljy, Haapaniemi | 4,3 GWh |
| Kivihiili | 0,1 GWh |
| Turve | 210,2 GWh |
| Puupolttoaineet | 1 027,6 GWh |
| Öljy, lämpökeskukset | 18,9 GWh |
| Biokaasu | 23,3 GWh |
| **Yhteensä** | **1 284,4 GWh** |

Rivit summautuvat täsmälleen raportin taulukon kokonaismäärään. Sankey-kuvan polttoainekokonaismäärä on 1 286,3 GWh eli 1,9 GWh suurempi. Ero merkitään avoimeksi; sitä ei tasata oletuksella.

### 4.2 Polttoaineiden tulkinta

- Puupolttoaineet olivat 1 027,6 GWh eli noin 80,0 % raportoidusta polttoaine-energiasta.
- Turve oli 210,2 GWh eli noin 16,4 %.
- Biokaasu oli 23,3 GWh eli noin 1,8 %.
- Öljy yhteensä 23,2 GWh eli noin 1,8 %.
- Kivihiili oli 0,1 GWh.

Osuudet ovat johdettuja vuoden 2024 raportoiduista energiamääristä. Ne eivät kerro polttoaineiden varastomäärää, kotimaisuutta, toimitusketjun haavoittuvuutta tai sitä, kuinka monta vuorokautta laitokset voivat toimia ilman uusia toimituksia.

**Vuoden 2026 muutos:** yhtiön mukaan turvetta käytetään kevään 2026 jälkeen vain varapolttoaineena huoltovarmuuden ylläpitämiseksi (TN-025 [L40]). Vuoden 2024 turve 210,2 GWh ei siis toistu käyttöpolttoaineena; turpeesta tulee varasto. S0:n vuoden 2024 polttoainejakaumaa ei pidä käyttää vuoden 2026 perustasona.

Turvetta ei luokitella lyhyen aikavälin uusiutuvaksi polttoaineeksi. Sen varastoitavuus voi kuitenkin antaa sille eri huoltovarmuusominaisuuden kuin jatkuvasti toimitettavalle polttoaineelle. Puupolttoaineiden kotimaisuus ei puolestaan yksin osoita toimitusvarmuutta: korjuu, kuljetus, varastointi, laatu ja talviolosuhteet vaikuttavat.

### 4.3 Biokaasun virta ja rajaus

Gasumin Heinälamminrinteen biokaasulaitoksen ilmoitettu kapasiteetti on 35 GWh/v. Kaasu on johdettu paikalliseen energiantuotantoon. Pitkälahden moottorin sähköntuotanto on kuitenkin päättynyt 31.5.2026, ja yhtiön ilmoituksen mukaan uusi kattila käyttää Gasumin toimittamaa kaasua.

Tästä ei saa päätellä, että 35 GWh/v olisi Kuopion Energian vuonna 2024 käyttämä määrä: vuoden 2024 polttoainetaulukon biokaasu on 23,3 GWh. Kapasiteetti ja toteutunut käyttö ovat eri suureita.

Gasumin kaasuvirtaa ei myöskään saa käsitellä biometaanin jalostuksen erotettuna CO₂-virtana ilman näyttöä siitä, että kyseessä olisi tällainen jalostusprosessi.

### 4.4 Polttoainetaseen avoimet tiedot

1. Polttoaineiden toimittajat, alkuperä, sopimuskaudet ja toimitusrajoitteet.
2. Laitoskohtaiset varastot ja käyttöpäivät täydellä kuormalla.
3. Puupolttoaineiden laatu, kosteus, varastointitappiot ja kuljetuskapasiteetti.
4. Turpeen tosiasiallinen käytettävyys ja varastot 2026–2035.
5. Biokaasun vuoden 2026 toteutunut käyttö ja sopimuksen toimitusprofiili.
6. Polttoaineiden lämpöarvojen ja raportoitujen energiamäärien laskentaperusteet.

**S0:n nykyinen tulos:** vuoden 2024 polttoaine-energiat tunnetaan kohtuullisen hyvin. Varastojen, toimitusketjujen ja laitosten polttoainekohtaisen keston perusteella laskettavaa huoltovarmuustasetta ei vielä ole.

## 5. Kolmen taseen yhteistarkastelu — mitä ei vielä saa laskea

Vuoden 2024 luvut eivät vielä mahdollista yhtä suljettua energia- tai hyötysuhdetasetta. Syitä ovat ainakin:

1. sähköntuotannon brutto- ja nettoluvut ovat eri käsitteitä;
2. sähköverkon siirretty energia ja energiayhtiön tuotanto/hankinta ovat eri järjestelmärajoja;
3. lämpötuotanto, verkkoon syöttö ja myynti eivät ole täysin täsmäytettyjä;
4. polttoaineiden raporttitaulukon ja Sankey-kuvan kokonaismäärässä on 1,9 GWh ero;
5. eri tuotantolaitosten polttoaineet ja tuotokset eivät ole tässä vielä kohdistettu laitoskohtaisesti.

Siksi tässä versiossa ei lasketa yhtä “Kuopion Energian hyötysuhdetta” jakamalla yhteen koottuja sähkö- ja lämpötuotoksia polttoaineiden summalla. Se näyttäisi tarkalta, mutta yhdistäisi mahdollisesti eri rajauksia.

## 6. S0:n laskennallinen tila

| Osa | Mitä voidaan laskea nyt | Mitä ei vielä voida laskea |
|---|---|---|
| Sähkö | 2024 CHP netto/brutto, ostosähkö, jakeluverkon vuosisiirto ja huipputeho | Kylmän tunnin toimitusvarma teho, alueellinen tuntitase |
| Lämpö | 2024 tuotanto ja myynti; nimellisten varakattiloiden luettelo | Kylmän tunnin lämpötehovaje, varalaitteiden varma kapasiteetti, kesän hukkalämpönielu |
| Polttoaine | 2024 polttoaine-energiat ja osuudet | Varastopäivät, toimitusvarmuus, laitosten polttoainekohtainen kesto |
| Yhdistetty | Lähderajojen ja puuttuvien tietojen rekisteri | Suljettu tuntikohtainen energia- ja kustannustase |

## 7. S1:een siirtymisen porttiehdot

S1 Mustakorpi voidaan lisätä vasta, kun seuraavat erot säilytetään laskennassa:

- datakeskuksen sähkönkulutus on oma kuormansa;
- kaasumoottorit ovat erillinen tuotantovaihtoehto, jonka polttoaine, käyttöehdot ja käytettävyys mallinnetaan;
- datakeskuksen hukkalämpö on lämpövirta, jonka talteenotto vaatii lämpötilan, lämpöpumppujen sähkön ja verkkoon kytkennän;
- kasvihuoneen lämpönielu on erotettava kaukolämpöverkosta. Kasvihuone on käyttäjän esittämä hypoteettinen hukkalämmön käyttökohde (luokka H), ei vahvistettu Mustakorven hanke tai erillinen suunnitelma. Se voidaan ottaa mukaan valinnaisena skenaariomuuttujana; sen lämpökuorma ja tekniset parametrit ovat mallioletuksia, eivät hanketietoja;
- sähkökattila on sähkön kuluttaja ja lämmön tuottaja;
- samaa biokaasu-, biometaani- tai CO₂-virtaa ei saa käyttää kahdessa vaihtoehdossa yhtä aikaa.

S1:n vertailu tehdään S0:aan samoilla sää-, kysyntä- ja saatavuusoletuksilla. Hankkeen nimellistehoa ei kirjata järjestelmän hyödyksi ennen kuin sen vaikutus koko taseeseen on laskettu.

---

## Lähdepohja ja tarkistettavat lähteet

- Kuopion Energia, vuoden 2024 vastuullisuusraportti: tuotanto-, hankinta-, myynti- ja polttoainetaulukot sekä Sankey-kuva. Tarkat taulukko- ja kuvasivut on yksilöity S0-baseline.md-tiedostossa.
- Kuopion Energia, Haapaniemen voimalaitos ja lämpökeskukset: laitosten yleiskuvaus ja kattilaluettelo. Verkkosivun yleiskuvaus voi sisältää vanhentuneita yksikkötietoja; yksittäiset vuoden 2026 muutokset tarkistetaan erillisistä tiedotteista.
- Kuopion Energia, 1.6.2026: Pitkälahden biokaasumoottorin sähköntuotannon päättyminen ja uuden lämpökattilan käyttöönotto.
- Kuopion Energia, 10.6.2026: sähkökattilan koekäytön hyväksyminen.

**Versiohuomio:** tämä tiedosto on S0:n laskennan välivaihe. Kun lähteiden tarkat URL-osoitteet ja laitoskohtaiset aikasarjat saadaan mukaan, luvut voidaan päivittää ja laskentaa laajentaa tuntitasolle.
