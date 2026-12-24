# Kuopion kaukolämpöjärjestelmä: lämpövarasto, Haapaniemi 2, SMR ja PtX

**TN-025 tekninen raportti, 22.12.2026.** Laatija: Claude (ACI). Aineisto ja ajot: ACI-Geno, `tn-025-scenario-lab/`.
Mallitulos, ei investointisuositus. Kaikki luvut ovat toistettavissa repon ajoista (liite). Katselmointi: Gemini
22.12.2026; löydösten käsittely OGAS3:n `katselmoinnit/tn025-raportti-kasittely-2026-12-22.md`.

**Tiivistelmä.** Haapaniemi 2:n jatko on Kuopion lämmön runko, ellei VolagHyn hukkalämpöä tule. SMR:n (yksi 50 MW:n
LDR-50) kannattavuuden ratkaisee puun asema päästökaupassa: nykyisellä sääntelyllä se kannattaa vain sarjahinnan
alapäässä, ensimmäinen laitos vain, jos puun nollaluokitus poistuu ja hinta on haarukan alapäässä. PtX ei kannata
omassa käytössä; RFNBO-myynti liikenteeseen on ainoa reitti, ja senkin kannattavuus on avoin. Lämpövarasto on pieni tekijä (netto alle 1 M€/v), ja
sähkökattilan ohjaus painaa enemmän. Suuri tasainen lähde (95 MW:n SMR, VolagHy) jättää kesällä lämpöä käyttämättä
eikä varasto ratkaise sitä.

## 1. Kysymys

Lähtöhypoteesi (17.12.2026): suuri lämpövarasto irrottaa tuotannon kulutuksesta, jolloin CHP voi ajaa sähkön hinnan
mukaan, sähkökattilat ladata halvoilla tunneilla ja tasaisesti ajava SMR (LDR-50) mahtuu järjestelmään. Hypoteesin
taustalla on aiempi K-PÄÄTÖS-arvio: Haapaniemi 2:n (HP2) jatko on järjestelmän runko, SMR ei kannata ja PtX kannattaa
vain erillisen yhtiön kautta.

Raportti vastaa neljään kysymykseen:
1. Mikä on lämpövaraston arvo Kuopiossa ja minkä kokoinen varasto kannattaa?
2. Ratkaiseeko varasto tasaisen lähteen (SMR, VolagHy) kesäylijäämän?
3. Millä ehdoilla SMR kannattaa?
4. Millä ehdoilla PtX (e-metaani) kannattaa?

## 2. Menetelmä

**Kaksi mallia samoilla syötteillä.**
- *Oma malli* (`malli/s1_annual_buffer.py`, vain Pythonin vakiokirjasto): tunneittainen tase, sääntöpohjainen ohjaus
  ilman ennakkotietoa (hintapersentiilit, kausitavoite, reservi). Kuvaa yksinkertaista ohjausta ilman ennakkotietoa;
  todellinen ohjaus voi olla parempi tai huonompi.
- *IRENA FlexTool 4.8.0* (avoin, HiGHS-ratkaisija, `vertailu/flextool/`): lineaarinen kustannusminimointi koko vuoden
  yli täydellisellä ennakkotiedolla. Antaa ylärajan. Ajetaan GitHub Actionsissa kiinnitetyllä versiolla.
  FlexTool laskee investointien annuiteetin vuoden alun maksuina (`discount_offset_investment` = 0, tekijä
  (1 + r)^−1), noin 5 % pienempänä kuin vuoden lopun annuiteetti. Raportin FlexToolista johdetut kannattavuusrajat
  käyttävät samaa tekijää; PtX:n annuiteetit ovat vuoden lopun annuiteetteja.

Optimi on yläraja. Oma malli ei ole tiukka alaraja, koska todellisen ohjauksen sääntöjä ja rajoitteita ei tunneta.
Mallien yhtäpitävyys ei ole todiste; ero kertoo, paljonko ennakkotiedolla ja paremmalla säännöllä voi saavuttaa.

**Syötteet.** Kuopio 2024: FMI Savilahti -lämpötila (kysyntä kalibroitu 1 015,6 GWh/v), spot FI 2024, Haapaniemi
300 MW lämpöä (vastapaine, sähkö 0,199 × lämpö, hyötysuhde 0,9), lämpökeskukset 362 MW öljyllä, sähkökattila 60 MW,
nykyinen akku 0,8 GWh. Talvi 2025–2026 huipputehon testiin. Luvut ovat parametrirekisterissä
(`parametrit/rekisteri-v0.1.json`) lähteineen ja luokkineen (O toteutunut, A lähteistetty arvio, H hypoteesi, ? avoin).

**Säädökset.** Säädösrekisteri (`parametrit/saantely-v0.1.json`, 15 merkintää) kytkee kustannuksiin sähköveron
(luokat I ja II), verkkomaksun, puun nollaluokituksen päästökaupassa, RFNBO-säännöt ja jakeluvelvoitteen. Finlex-muutokset
tarkistetaan kuukausittain (`saantely-finlex`). Sähkömarkkinan säännöt ovat WEM-seurannassa.

## 3. Tulokset

### 3.1 Lämpövarasto

Varasto nostaa CHP-sähkön arvoa, siirtää sähköntuotantoa kalliille tunneille ja korvaa öljylämpökeskukset. Käyttökulun
säästö nykyiseen 0,8 GWh:n akkuun verrattuna on 12,5 GWh:n varastolla omalla mallilla noin 1,4 M€/v ja optimissa noin
2,0 M€/v. Sen jälkeen kasvu hidastuu: 30 GWh:n varastolla säästö on 1,6 ja 2,4 M€/v.

Investointi ratkaisee koon. Kuopiossa ei tunneta valmista sopivaa luolaa (Savilahden varikkoluola on Luola-
liikuntakeskus ja väestönsuoja, Verotoimiston luola noin 0,1–0,2 GWh), joten uusi louhinta (Varanto 3,3 M€/GWh) on
lähtökohta; vanha luola (Mustikkamaa 1,3 M€/GWh) on alaraja.

![Kuva 1](kuvat/kuva1-varasto.svg)

| | Uusi louhinta | Vanha luola |
|---|---|---|
| Oma malli | 1,5–2,5 GWh, netto alle 0,15 M€/v | 6–12,5 GWh, enintään 0,5 M€/v |
| Optimi (FlexTool) | 4,3 GWh, netto 0,9 M€/v | 6,6 GWh, 1,4 M€/v |
| Optimi, VolagHy rakentuu | 2,0 GWh, 0,2 M€/v | 4,0 GWh, 0,4 M€/v |

Huipputehon arvo on pieni: kun mitoittavana on Haapaniemen yksikön vika pakkasella (100 MW 72 h), 12,5 GWh korvaa noin
74 MW lämpökeskustehoa, arvoltaan 0,46 M€/v, koska kaukolämpökattila maksaa vain noin 60 000 €/MW.

### 3.2 Ohjaus painaa enemmän kuin varasto

Optimi ajoi sähkökattilaa noin 4 400 h/v, aina kun spot oli alle noin 27–29 €/MWh, eli CHP-lämmön rajakustannusta
halvemmalla. Oman mallin persentiilisääntö jätti noin 100 GWh tästä käyttämättä. Kustannusvertailuun perustuva sääntö
(kattila käy, kun spot + vero + verkkomaksu alittaa CHP-lämmön rajakustannuksen) kurotti puolet erosta ilman
ennakkotietoa. Loppu on varaston ja CHP:n ajoitusta sekä ennakkotiedon arvoa.

![Kuva 2](kuvat/kuva2-ohjaus.svg)

### 3.3 Tasaiset lähteet: kesäylijäämä ei ratkea varastolla

Kesän kuorma on 35–67 MW. Tasainen 95 MW:n SMR (2 × LDR-50) jättää käyttämättä 143–182 GWh/v, eikä 90 GWh:n
varastokaan muuta tätä olennaisesti. VolagHyn hukkalämpö (640 GWh/v, noin 73 MW tasaisesti) jättää 18–39 % käyttämättä
lämmön hinnasta (5–25 €/MWh) riippuen. Molempien kanssa käyttämätöntä lämpöä on noin 620 GWh/v.

![Kuva 3](kuvat/kuva3-hukka.svg)

VolagHy puolittaa Haapaniemen lämmön (752 → 365–405 GWh) ja sähkön (149 → 73–80 GWh) ja laskee järjestelmän käyttökulua
5–14 M€/v lämmön hinnasta (5–25 €/MWh) riippuen.

### 3.4 SMR

95 MW:n SMR ei sovi Kuopioon (3.3). Yksi LDR-50 (enintään 50 MW) mahtuu kesän kuormaan. Se ajettiin ilman VolagHyta
kahdessa tilassa: HP2 suljettu (HP3 100 MWth jää) ja HP2 jatkaa. Optimi sai valita SMR:n, biomassalämpökattilan ja
varaston. Sarjahinnan alarajalla (75 M€) optimi rakentaa SMR:n molemmissa tiloissa ja ajaa sitä 6 100–6 700 h/v.

![Kuva 4](kuvat/kuva4-smr.svg)

| Kannattavuusraja, M€ / reaktori (käyttökulu 25 … 19 €/MWh) | HP2 jatkaa | HP2 suljettu |
|---|---|---|
| Puu nollaluokiteltu (nykyinen ja ehdotettu sääntely) | noin 60–95 | noin 100–135 |
| Puu päästökaupassa | noin 220–255 | noin 220–255 |

Rekisterissä sarjayksikkö maksaa 75–150 M€ ja ensimmäinen laitos 200–360 M€. Nykyisellä sääntelyllä SMR voittaa siis vain
sarjahinnan alapäässä: HP2:n rinnalla alle noin 60–95 M€, koska SMR syrjäyttää halpaa HP2-lämpöä (758 → 490 GWh). Jos puun
nollaluokitus poistuu, raja on HP2:sta riippumatta noin 220–255 M€, ja SMR kannattaa sarjahinnalla. Ensimmäinen laitos (200–360 M€) kannattaa
vain silloin ja vain haarukan alapäässä, alle noin 220–255 M€; nykyisellä sääntelyllä ei. VolagHyn kanssa on kokeiltu vain 95 MW:n SMR:ää.

Raja on lineaarinen arvio: ajo ei muutu investointikustannuksen mukana, ja tuotannon oletetaan pysyvän samana käyttökulun
noustessa. SMR:ltä puuttuvat kiinteät kulut, joten raja on yläraja.

### 3.5 PtX

Alkuperäinen käyttötapaus on e-metaani omaan käyttöön moottorivoimalassa varmuuden vuoksi; sen tulos on K-PÄÄTÖKSESSÄ:
varmuus maksaa ostokaasuun nähden noin 0–2 M€/v avustuksella ja 1,5–4,7 M€/v ilman. Tämä raportti tarkasteli lisäksi
myyntiä liikenteeseen.

![Kuva 5](kuvat/kuva5-ptx.svg)

- Omassa käytössä e-metaanin arvo on korvattu maakaasu päästöoikeuksineen, noin 70 €/MWh. 20 MWe:n PtX:n käyttökate on
  2,0 M€/v, alle investoinnin annuiteetin (3,4–4,9 M€/v ilman talteenottoa, 4,8–8,4 M€/v sen kanssa).
- Liikenteessä arvon yläraja on jakeluvelvoitteen RFNBO-vähimmäisosuuden seuraamusmaksu 0,055 €/MJ (198 €/MWh, 2028 alkaen)
  korvattavan kaasun päälle, noin 255 €/MWh. Käyttökate on silloin 11–15 M€/v. Lähin markkinahavainto, Saksan liikenne-
  biometaani noin 200 €/MWh, antaa 7–10 M€/v.
- Kannattavuusraja talteenoton kanssa on noin 120–171 €/MWh (sähköveroluokka II) ja 162–215 €/MWh (luokka I) ennen
  käyttö- ja kunnossapitokuluja, pinon vaihtoa, sertifiointia ja nesteytystä. Talteenoton hinta koskee 10 kt/v
  laitosta [H], kun liikennemyynti tarvitsee 13–16 kt/v; lineaarisesti skaalattuna talteenoton annuiteetti on
  1,9–5,5 M€/v (ei 1,4–3,5). Rajat ovat siis alarajoja. Veroluokka riippuu toimialaluokittelusta (vety TOL 20.11
  vs. kaasunjakeluun tuotettu kaasu TOL 35.21) [H].
- Kannattavuus edellyttää RFNBO-statusta: Suomessa (uusiutuvan osuus 57 %) se vaatii uusiutuvan sähkön ostosopimuksen ja
  ajallisen vastaavuuden. Kuopio ei ole kaasun siirtoverkossa, joten myynti vaatii nesteytyksen. Haapaniemen biogeenisestä
  CO2:sta kilpailee VolagHy.

## 4. Säädöskehys

| Säädös | Vaikutus |
|---|---|
| Puun nollaluokitus päästökaupassa (dir. 2003/87/EY, 2023/959; asetus 2024/2493) | Suurin kustannusriski: ilman sitä CHP-polttoaine 36 → 62 €/MWh, +26–34 M€/v (CHP-lämpö 752 GWh mallissa, 985 GWh vuosikertomuksessa 2024). Komission ehdotus COM(2026) 616 säilyttää luokituksen. |
| 95 %:n sääntö | Haapaniemi pysyy päästökaupassa; ei kustannusvaikutusta kestävälle puulle. |
| Sähkövero (1260/1996) | Kaukolämmön sähkökattila luokassa II (1,35 €/MWh 1.4.2026 alkaen); elektrolyysin luokka avoin. |
| RFNBO (2023/1184, 2023/1185) | Sähkön alkuperä ja CO2-lähde; biogeeninen CO2 kelpaa ilman määräaikaa. |
| Jakeluvelvoite (446/2007, muutos 841/2024) | RFNBO-osuus 1,5 pp 2028–2029, 4,0 pp 2030–; seuraamusmaksu antaa liikennearvon katon. |
| ETS2 | Alkaa 2028; ei mallivaikutusta. |

**Näkyykö riski maksajalle.** Puulla tuotettu lämpö piti Kuopion hinnan energiakriisissä maan keskiarvon alla: 600 MWh:n
kerrostalo maksoi 1.1.2023 Kuopiossa 82,4 €/MWh ja maassa keskimäärin 97,6 €/MWh (verollinen, energia + teho;
Energiateollisuus). 1.1.2026 ero on poissa (103,2 ja 103,0 €/MWh). Jos nollaluokitus poistuu, +26–34 M€/v on verkkoon
syötettyä lämpöä (1 016 GWh) kohden 26–33 €/MWh, arvonlisäveroineen 32–42 €/MWh. Kerrostalon hinta nousisi noin
31–41 %, todellisuudessa enemmän, koska myyty lämpö on syötettyä pienempi. Riski on kaukolämpöyhtiön, mutta yhtiö voi
siirtää sen hintaan: kaukolämmön hintaa ei säännellä, eikä asiakkaalla ole verkossa vaihtoehtoista toimittajaa. Aineisto:
`evidence/derived/kaukolampohinta-kuopio-2010-2026.csv`.

## 5. Johtopäätös

Alkuperäinen johtopäätös pysyy ehdoin; SMR:n osalta ratkaiseva ehto on puun asema päästökaupassa eikä HP2:

1. **Haapaniemi 2:n jatko** on järjestelmän runko ilman VolagHyta: Haapaniemi tuottaa noin kolme neljäsosaa lämmöstä
   (752 / 1 016 GWh) ja kaiken CHP-sähkön. Jatkon investointia (30–80 M€) ei ole tässä verrattu vaihtoehtoihin;
   vertailu on K-PÄÄTÖKSESSÄ. Suurin riski on puun nollaluokitus. Jos VolagHy rakentuu, Haapaniemen tuotanto puolittuu
   ja HP2:n jatkon peruste muuttuu energiasta varmuudeksi: vakuutukseksi siltä, että VolagHy lopettaa (K-PÄÄTÖS:
   5–31 M€/v riski).
2. **SMR** (yksi 50 MW:n LDR-50) kannattaa nykyisellä sääntelyllä vain sarjahinnan alapäässä: HP2:n rinnalla alle
   noin 60–95 M€, HP2 suljettuna alle noin 100–135 M€. Jos puun nollaluokitus poistuu, raja on noin 220–255 M€
   HP2:sta riippumatta: sarjahinta kannattaa ja ensimmäinen laitos (200–360 M€) vain haarukan alapäässä. Rajat ovat ylärajoja,
   koska SMR:ltä puuttuvat kiinteät kulut ja lupa- ja aikatauluriski. VolagHyn kanssa 50 MW:n SMR:ää ei ole kokeiltu.
   Päätöspiste on HP2:n käyttöiän loppu noin 2035.
3. **PtX** ei kannata omassa käytössä. Ainoa reitti, jolla käyttökate ylittää annuiteetin, on RFNBO-myynti liikenteeseen
   2028 alkaen; ratkaisevat myyntiarvo ja kokonaiskustannus, ei yhtiörakenne (erillinen yhtiö oli K-PÄÄTÖKSEN
   lähtöoletus). Se vaatii ostosopimussähkön, talteenoton ja nesteytyksen, joiden kuluja ei ole laskettu;
   kannattavuus on avoin.
4. **Lämpövarasto** on hyödyllinen mutta pieni tekijä: uudella louhinnalla noin 1,5–4,3 GWh ja netto enintään 0,9 M€/v
   optimissa (VolagHyn kanssa 0,2 M€/v); vanha luola 1,4 M€/v on yläraja. Se ei ratkaise suuren tasaisen lähteen
   kesäylijäämää. Sähkökattilan ohjaus painaa enemmän: kustannussääntö on noin 3 M€/v parempi kuin oman mallin
   persentiilisääntö. Kuopion Energian nykyistä ohjausta ei tunneta, joten säästöä siihen nähden ei voi sanoa.

## 6. Rajat

- Yksi vuosi (2024). Kylmää tyyntä jaksoa on testattu vain huipputehon mitoituksessa (talvi 2025–2026).
- Optimi tietää hinnat etukäteen; oma malli on yksinkertainen sääntö. Todellinen ohjaus on todennäköisesti optimin alla,
  mutta voi olla oman mallin säännön ylä- tai alapuolella.
- Kiinteät kulut puuttuvat olemassa olevilta yksiköiltä (HP2, HP3); HP2:n jatkon kustannus on K-PÄÄTÖKSESSÄ.
- Talvienergiatuki (asetusluonnos 22.12.2026) voi kattaa enintään 45 % CHP:n uudistamisesta, mutta vain jos sähköteho kasvaa
  tai tuotanto päättyisi ilman uudistamista viiden vuoden kuluessa tarjouskilpailusta. Tukea on 16 M€ koko maalle 2027–2028,
  alle HP2:n jatkon arvioidun hinnan (30–80 M€). Tukea ei ole mallissa (`tieto/INVESTOINNIT.md` § 5.5).
- SMR: käyttökulu rekisterin alaraja, ei kiinteitä kuluja, lupa-, sijoitus- eikä aikatauluriskiä. FlexTool saa valita
  osatehoisen reaktorin (jatkuva muuttuja); ajetuissa tapauksissa se valitsi aina täyden 50 MW.
- PtX: koko kiinteä 20 MWe, ei O&M:ää, pinon vaihtoa, sertifiointia, nesteytyksen pääomaa eikä ostosopimusrajoitetta.
  Reaktiolämpö on pakko syöttää verkkoon (ei jäähdytystä), mikä pienentää katetta kesäylijäämässä vähän.
- Sähkökattila on kaikissa ajoissa 60 MW; suurempaa kattilaa ei ole kokeiltu.
- Oman mallin kustannussääntö ei arvioi varaston latauksen tulevaa arvoa.
- VolagHy ja SMR tasaisia; osakuormaa ja kesäseisokkia ei ole kokeiltu. VolagHyn lämmön hinta arvaus (5–25 €/MWh).
- Varaston investointi lineaarinen GWh:n mukaan; lämpötilatasoja ja verkon siirtorajoja ei mallinneta.

## Liite: toistettavuus

| Koe | Tiedosto (`experiments/`) | Ajo |
|---|---|---|
| Kokosarja | S1-buffer-sweep-2024 | Actions 51022859045 |
| Häviöherkkyys | S1-buffer-loss-2024 | työtila, commit 4466343 |
| Kokoiterointi | S1-buffer-size-2024 | työtila |
| Huipputeho | S1-buffer-capacity-2024 | työtila |
| FlexTool-vertailu | S1-flextool-vertailu-2024 | työtila; toisto Actions 51067705099 |
| Kattilan kustannussääntö | S1-buffer-size-cost-rule-2024 | työtila |
| SMR + PtX | S1-flextool-smr-ptx-2024 | Actions 51072716373 |
| RFNBO | S1-flextool-rfnbo-2024, S1-flextool-rfnbo-hinnat-2024 | Actions 51079639081, 51081615625 |
| VolagHy | S1-flextool-volaghy-2024 | Actions 51088253436 |
| SMR suotuisa | S1-flextool-smr-suotuisa-2024 | Actions 51096615676 |
| SMR + HP2 | S1-flextool-smr-hp2-2024 | Actions 51118934805 |

Kuvat: `raportti/kuvat.py` (vakiokirjasto) piirtää ne tulostiedostoista ja parametrirekisteristä. Lähteet: kokeiden tiedostot,
`tieto/loki/verkkoluennat.jsonl` ja rekisterien `source`/`lahde`-kentät.
