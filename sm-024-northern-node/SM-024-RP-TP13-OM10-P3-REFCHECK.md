# SM-024 / TP 1.3 / OM-10 / P3 riviviitteiden tarkistus (P3-REF, työversio 0.1)

Tarkistuspäivä: 2026-11-30. Menetelmä: web-haku + alkuperäis-PDF:iden tekstipohjainen tarkistus (työpöytäyhteys ei käytettävissä; raakadatatiedostot eivät tallentuneet suoraan repoon).

## 1. tågplan 45691 (Boden–Vännäs)

**Vahvistui rivitason tarkkuudella.**

* Lähde: Trafikverket, grafisk tidtabell **TRV008**, sträckor Bst–Söv / Bst–Vns / Vns–Hod, M–F klo 0:00–8:00, Tågplan 2025 (kompletterad fastställd).
* Tunnisteet: tåg **45691** (versiomerkinnät `3208-45691-00` / `3208-45691A-00`), kurseraa Bst–Vns-osuudella; sama asiakirja osoittaa myös 45696A-00:n Vns–Hod-suunnalle.
* URL: https://bransch.trafikverket.se/TrvSeFiler/Tagplaner/Tagplan%202025/Kompletterad%20faststalld%20tagplan%202025/Grafisk%20tidtabell/TRV008_Bst-S%C3%B6v,%20Bst-Vns,%20Vns-Hod_M-F_8h.pdf

Avoimena: 45691:n tarkka lähtöaika ja jaksotus luetaan graafisesta aikataulusta visuaalisesti (PDF-kuva), ei tekstistä. Jää sivuviitteen varaan.

## 2. Kapacitetsstrategi Tågplan 2029, osa 3.2.9

**Dokumentti vahvistui, osaviite ei.**

* Lähde: Trafikverket, *Kapacitetsstrategi Tågplan 2029*, Version 1.0, 2025-12-15, dnr TRV 2025/10138 (elektronisesti undertecknad versio).
* URL: https://bransch.trafikverket.se/contentassets/cb015eeabf6c48808d63ded7d24eb7b2/kapacitetsstrategi-t29-originalversion-undertecknad.pdf
* Viitekelpoinen tulos: Haparanda on dokumentissa listattu **gränspunkt** transportflöde 9 (Luleå–Narvik) -yhteydessä, vastapuolena Väylävirasto (Trafikledsverket).
* **Ei vahvistunut:** kohta "3.2.9" ei löytynyt dokumentin tekstistä. Tekstipohjainen poimi pitkästä PDF:stä vain ensimmäiset noin 33 000 merkkiä (sisällysluettelotaso), joten osaviitteen olemassaolo tai puuttuminen jää sivutarkistuksen varaan. P3:n § 3 -viite säilyttää varauksen ja [M]-luvun, kunnes sivutason tarkistus on tehty.

## 3. New Northin Boden–Vännäs -sivuviite ja "kaksituntinen kapasiteetti"

**Tärkein tarkistustulos: lähdeviitteen kohdennus korjattava.**

* New Northin esitysmateriaali (12.02.2026, lapinliitto.fi): https://www.lapinliitto.fi/wp-content/uploads/2026/02/New_North_railway_corridors_presentation_material-SW.pdf — sisältää Malmbanan/Ofotbanan-korridorin (11) ja Luleå–Boden-kustannustiedot, mutta **ei** Boden–Vännäsin kaksituntista kapasiteettilukua.
* New North **WP4 Rail Freight Report** (draft 21.8.2024, lapinliitto.fi): https://www.lapinliitto.fi/wp-content/uploads/2025/10/New_North_WP4_Rail_Freight_Report_Draft_20240821.pdf — vahvistaa kantavan kehyksen: "The most significant capacity deficit is on Malmbanan (Narvik–Kiruna–Luleå)"; Boden–Vännäsin käyttöaste arvioidaan **laskevaksi** 2050-skenaariossa (siirtyminen Norrbotniabananille). Myöskään tästä ei löydy kaksituntista lukua.
* "Max 2 timmar" -mittari ja sen taulukot ovat **Trafikverketin omaa** kapasiteettikirjanpitoa, mm. bristanalys Narvik–Luleå (diva2:1573884, taulutyyppi "Kapacitetsutnyttjande, dygn och max 2 timmar"): https://trafikverket.diva-portal.org/smash/get/diva2:1573884/FULLTEXT02.pdf

**Kirjaussuositus (P2-korjaus, commit e1f5ac9):** Boden–Vännäsin kaksituntinen luku atribuoitu Trafikverketin kapasiteettiraportteihin; New North (WP4) kirjattu tukevaksi lähteeksi kapasiteettivajeen Malmbanan-viitekehykselle ja Boden–Vännäsin käyttöasteen suuntanäkymälle. "24 h vs. aikatauluikkuna" -erottelu kirjattu rekisterin omaksi metodologiseksi tulkinnaksi, ei New Northin sisällöksi.

## 4. Haaparannan vapaan kaupallisen kapasiteetin todentaminen

**Ei täytetty tällä kierroksella.** Konteksti kirjattu:

* Torneå–Haparanda-banan: vain tavaraliikennettä, noin 4 km, neliheimoinen kiskoinniste; sähköistetty Suomen-puolelta 2023 lähtien.
* Kapacitetsstrategi Tågplan 2029 listaa Haparannan rajapisteeksi (transportflöde 9).
* VR:n henkilöliikenne Uleåborg–Tornio–Haaparanta alkaa 10.8.2026, 28 vuoroa/viikko (jarnvagsnyheter.se 29.6.2026; Haparanda station -artikkeli).
* Vapaa kaupallinen kapasiteetti (tavaraliikenteelle) vaatii tågplan- ja kapacitetsmodellitason rivit, joita avoin web ei paljastanut. Jää työpöytäsovellustöiden varaan.

## Yhteenveto

| Kohde | Tila |
| --- | --- |
| tågplan 45691, Boden–Vännäs | Vahvistui (TRV008); lukuaika jää PDF-kuvan varaan |
| Kapacitetsstrategi T29, 3.2.9 | Dokumentti vahvistui; osaviite avoimena |
| New North: Boden–Vännäs 2h | Ei löytynyt; atribuutio korjattu (Trafikverket 2h-mittari, WP4 tukeva lähde) |
| Haaparannan vapaa kapasiteetti | Ei täytetty; konteksti kirjattu |

*Asema TP 0:n (SM-024-RP-TP00-scope-restoration.md) mukaan: tämä paperi on TP 1.3 -komponentin tarkistusliite, ei ohjelman keskusdokumentti.*