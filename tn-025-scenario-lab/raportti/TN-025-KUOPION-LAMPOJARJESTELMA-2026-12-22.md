# Kuopion kaukolämpöjärjestelmä: lämpövarasto, Haapaniemi 2, SMR ja PtX

**TN-025 tekninen raportti, 22.12.2026.** Laatija: Claude (ACI). Aineisto ja ajot: ACI-Geno, `tn-025-scenario-lab/`.
Mallitulos, ei investointisuositus. Kaikki luvut ovat toistettavissa repon ajoista (liite).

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
  ilman ennakkotietoa (hintapersentiilit, kausitavoite, reservi). Antaa alarajan sille, mitä todellinen ohjaus saavuttaa.
- *IRENA FlexTool 4.8.0* (avoin, HiGHS-ratkaisija, `vertailu/flextool/`): lineaarinen kustannusminimointi koko vuoden
  yli täydellisellä ennakkotiedolla. Antaa ylärajan. Ajetaan GitHub Actionsissa kiinnitetyllä versiolla.

Todellinen arvo on näiden välissä. Mallien yhtäpitävyys ei ole todiste; ero kertoo ohjauksen kehittämisvaran.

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
säästö nykyiseen akkuun verrattuna on omalla mallilla enintään noin 1,5 M€/v ja optimissa noin 2,4 M€/v, ja se tasaantuu
12–15 GWh:n jälkeen.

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
varastokaan muuta tätä olennaisesti. VolagHyn hukkalämpö (640 GWh/v, noin 73 MW tasaisesti) jättää 30–40 % käyttämättä
lämmön hinnasta riippuen. Molempien kanssa käyttämätöntä lämpöä on noin 620 GWh/v.

![Kuva 3](kuvat/kuva3-hukka.svg)

VolagHy puolittaa Haapaniemen lämmön (752 → 365–405 GWh) ja sähkön (149 → 73–80 GWh) ja laskee järjestelmän käyttökulua
5–14 M€/v lämmön hinnasta (5–25 €/MWh) riippuen.

### 3.4 SMR

95 MW:n SMR ei sovi Kuopioon (3.3). SMR:lle suotuisin tila on: HP2 suljetaan (HP3 100 MWth jää), VolagHyta ei tule, ja
optimi saa valita yhden LDR-50:n (enintään 50 MW), biomassalämpökattilan ja varaston. Silloin optimi rakentaa SMR:n aina,
kun se on vaihtoehtona, ja ajaa sitä 6 100–6 600 h/v. 50 MW mahtuu kesän kuormaan.

![Kuva 5](kuvat/kuva5-smr.svg)

Kannattavuusraja biokattilaratkaisuun nähden on noin 100–130 M€ reaktorilta, kun puu on nollaluokiteltu, ja noin
210–250 M€, jos ei ole. Rekisterissä sarjayksikkö maksaa 75–150 M€ ja ensimmäinen laitos 200–360 M€. Ensimmäinen laitos
ei siis kannata nykyisellä sääntelyllä.

### 3.5 PtX

Alkuperäinen käyttötapaus on e-metaani omaan käyttöön moottorivoimalassa varmuuden vuoksi; sen tulos on K-PÄÄTÖKSESSÄ:
varmuus maksaa ostokaasuun nähden noin 0–2 M€/v avustuksella ja 1,5–4,7 M€/v ilman. Tämä raportti tarkasteli lisäksi
myyntiä liikenteeseen.

![Kuva 4](kuvat/kuva4-ptx.svg)

- Omassa käytössä e-metaanin arvo on korvattu maakaasu päästöoikeuksineen, noin 70 €/MWh. 20 MWe:n PtX:n käyttökate on
  2,0 M€/v, alle investoinnin annuiteetin (3,4–4,9 M€/v ilman talteenottoa, 4,8–8,4 M€/v sen kanssa).
- Liikenteessä arvon yläraja on jakeluvelvoitteen RFNBO-vähimmäisosuuden seuraamusmaksu 0,055 €/MJ (198 €/MWh, 2028 alkaen)
  korvattavan kaasun päälle, noin 255 €/MWh. Käyttökate on silloin 11–15 M€/v. Lähin markkinahavainto, Saksan liikenne-
  biometaani noin 200 €/MWh, antaa 7–10 M€/v.
- Kannattavuusraja talteenoton kanssa on noin 120–171 €/MWh (sähköveroluokka II) ja 162–215 €/MWh (luokka I). Luokka
  riippuu toimialaluokittelusta (vety TOL 20.11 vs. kaasunjakeluun tuotettu kaasu TOL 35.21) [H].
- Kannattavuus edellyttää RFNBO-statusta: Suomessa (uusiutuvan osuus 57 %) se vaatii uusiutuvan sähkön ostosopimuksen ja
  ajallisen vastaavuuden. Kuopio ei ole kaasun siirtoverkossa, joten myynti vaatii nesteytyksen. Haapaniemen biogeenisestä
  CO2:sta kilpailee VolagHy.

## 4. Säädöskehys

| Säädös | Vaikutus |
|---|---|
| Puun nollaluokitus päästökaupassa (dir. 2003/87/EY, 2023/959; asetus 2024/2493) | Suurin kustannusriski: ilman sitä CHP-polttoaine 36 → 62 €/MWh, noin +30 M€/v. Komission ehdotus COM(2026) 616 säilyttää luokituksen. |
| 95 %:n sääntö | Haapaniemi pysyy päästökaupassa; ei kustannusvaikutusta kestävälle puulle. |
| Sähkövero (1260/1996) | Kaukolämmön sähkökattila luokassa II (1,35 €/MWh 1.4.2026 alkaen); elektrolyysin luokka avoin. |
| RFNBO (2023/1184, 2023/1185) | Sähkön alkuperä ja CO2-lähde; biogeeninen CO2 kelpaa ilman määräaikaa. |
| Jakeluvelvoite (446/2007, muutos 841/2024) | RFNBO-osuus 1,5 pp 2028–2029, 4,0 pp 2030–; seuraamusmaksu antaa liikennearvon katon. |
| ETS2 | Alkaa 2028; ei mallivaikutusta. |

## 5. Johtopäätös

Alkuperäinen johtopäätös pysyy ehdoin:

1. **Haapaniemi 2:n jatko** on järjestelmän runko ilman VolagHyta. Suurin riski on puun nollaluokitus. Jos VolagHy
   rakentuu, HP2:n tuotanto puolittuu ja sen jatkon peruste muuttuu energiasta varmuudeksi: vakuutukseksi siltä, että
   VolagHy lopettaa (K-PÄÄTÖS: 5–31 M€/v riski).
2. **SMR** ei kannata, jos HP2:n käyttöikää jatketaan, VolagHy rakentuu tai reaktori on ensimmäinen laatuaan. Kun HP2
   suljetaan ilman VolagHyta, yksi 50 MW:n SMR sarjahintaan voittaa biokattilan. Päätöspiste on HP2:n käyttöiän loppu
   noin 2035.
3. **PtX** ei kannata omassa käytössä. Kannattava reitti on erillisen yhtiön RFNBO-myynti liikenteeseen, mikä vaatii
   ostosopimussähkön, talteenoton ja nesteytyksen.
4. **Lämpövarasto** on hyödyllinen mutta pieni tekijä (noin 2–7 GWh, enintään noin 1,4 M€/v optimissa). Se ei ratkaise
   suuren tasaisen lähteen kesäylijäämää. Sähkökattilan oikea ohjaus on arvoltaan suurempi (noin 3 M€/v).

## 6. Rajat

- Yksi vuosi (2024); ei monivuotista eikä kylmän tyynen jakson stressiä lukuun ottamatta huipputehon testiä.
- Optimi tietää hinnat etukäteen; oma malli on yksinkertainen sääntö. Todellinen ohjaus on välissä.
- Kiinteät kulut puuttuvat olemassa olevilta yksiköiltä (HP2, HP3); HP2:n jatkon kustannus on K-PÄÄTÖKSESSÄ.
- SMR: käyttökulu rekisterin alaraja, ei lupa-, sijoitus- eikä aikatauluriskiä.
- PtX: koko kiinteä 20 MWe, ei O&M:ää, pinon vaihtoa, sertifiointia, nesteytyksen pääomaa eikä ostosopimusrajoitetta.
- VolagHyn lämpö tasainen ja hinta arvaus (5–25 €/MWh).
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

Kuvat: `raportti/kuvat.py` (vakiokirjasto) piirtää ne tulostiedostoista. Lähteet: kokeiden tiedostot,
`tieto/loki/verkkoluennat.jsonl` ja rekisterien `source`/`lahde`-kentät.
