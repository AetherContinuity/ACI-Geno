# Kaukolämmön hinta, Kuopio ja koko maa, 7/2010–7/2026

Lähde: Energiateollisuus ry, kaukolämmön hintatilasto (https://energia.fi/tilastot/kaukolampotilastot/kaukolammon-hinta/).
Marko toimitti tiedostot 24.12.2026. Alkuperäisiä ei tallenneta repoon; tilastosivu ei kerro käyttöehtoja. Johdettu
taulukko `kaukolampohinta-kuopio-2010-2026.csv`.

| Tiedosto | sha256 |
|---|---|
| Kaukolammon-hinnat-1999-2015_paivitetty-20260420.xlsx | dcee1e2e2e808e14107235e9c4eaef82014795709731497e5b6133d7a8bda130 |
| Kaukolammon-hinnat-2016-2019_paivitetty-20260420.xlsx | 6eb6ff680d97fb76cda98366d33f4c06354f8ad2c43d4d0156a1ba1bfb5af705 |
| Kaukolammon-hinnat-2020-2024_paivitetty-20260420.xlsx | b4e478b66d6724fb1ed5f91efa8641ceb09ae9dd37ec89331a2d2f1e5a5cd7b4 |
| KL_hintataulukko_012025-072026_paivitetty-20261111.xlsx | ddf4bd0755616f9537cd660558d832d46f8974ecd0b39f2d359aa9994d522e20 |

## Määritelmä

Hintaindeksi, ei kustannustilasto: tyyppirakennusten (2000-luvun asuinrakennukset) verollinen hinta €/MWh, energia- ja
tehomaksu yhteensä, ilman liittymismaksua. Tyyppitalot: omakotitalo 18 MWh/10 kW, rivi-/kerrostalo 150 MWh/70 kW,
kerrostalo 600 MWh/230 kW. Kausihinnoitellun tuotteen energiamaksu on tilaston vuositasoitettu arvo. Hinnat 1.1. ja 1.7.

- Kuopio = Kuopion Energian Kuopion verkko (tunnus 002 / 002.01); Melalahti ja Vehmersalmi jätetty pois.
- Koko maa = asiakasmäärillä painotettu keskiarvo; tiedostoissa vasta 1/2016 alkaen.
- Alkaa 7/2010, jolloin tilasto siirtyi uuteen menetelmään (välilehti "07.10 uusi menetelmä"); vanhemmat eivät ole
  vertailukelpoisia.
- Arvonlisävero 23 % → 24 % (2013) → 25,5 % (9/2024) sisältyy; muutokset näkyvät hinnoissa.

Poiminta tehty kerran työtilassa (openpyxl, ei repokoodia): sarakkeet uudessa muodossa 5, 9, 13 ja energiamaksu 11;
2010–2015 muodossa 9, 10, 11 ja 5. Tarkistus: 2015–2016 rajalla molemmat tiedostomuodot antavat Kuopiolle samat arvot
(kerrostalo 70,95 €/MWh).
