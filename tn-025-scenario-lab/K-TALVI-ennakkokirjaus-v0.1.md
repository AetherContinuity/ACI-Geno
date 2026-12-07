# TN-025 K-TALVI — talvi 2025–26 havaittuna stressinä

**Ennakkokirjaus v0.1** · 7.12.2026 · lukitaan yhdistämällä · ei ajettu

## 1. Tarkoitus

S2:n vahvin tulos on varanto-ohjauksen ylivoima synteettisessä 753 tunnin stressissä: vertailuvaje 6 312,42 MWh, hintaohjaus 4 876,35 MWh, varanto-ohjaus 35,17 MWh ([verified-observed](s2/verified-observed-results-2026-12-06.json), ajo 47591570972). Sama kesto on toteutunut: 17.1.–17.2.2026 Suomi toi sähköä 753 tuntia yhtäjaksoisesti (SM-020). Tämä koe ajaa tuloksen havaitulla säällä ja hinnoilla.

Kalenterivuotta 2025 ei viedä loppuun erikseen: kysyntä on mallinnettu, joten toinen kalenterivuosi lisää vain sää- ja hintasarjan eikä tee jakaumaa.

## 2. Aineisto

| Sarja | Jakso | Lähde |
|---|---|---|
| Lämpötila, Savilahti | 1.10.2025–30.4.2026, tunti | FMI avoin data |
| Day-ahead FI | sama | ENTSO-E A44 (aci-entsoe-proxy) |
| Tuotantoyksiköiden keskeytykset ≥ 100 MW, FI | sama | ENTSO-E A80 (aci-entsoe-proxy `/generation-unavailability`) |
| Tuonti, tuulivoima | sama | Fingrid (aci-fingrid-proxy) |

Interpoloidut tunnit ja edellisellä arvolla täytetyt hinnat kirjataan lukumäärinä. Kalibrointi vuodelta 2024 käytetään sellaisenaan ja kirjataan rajaukseksi.

## 3. Asetelma

Sama kuin S2:n synteettisessä stressissä, paitsi sää ja hinnat: 50 MW paikallinen tuontiraja jaksolla 17.1.–17.2.2026, +25 % sähkökysyntä, Satama20 (ALK 20 MW, 3 moottoria, 15 GWh). Ohjaukset: hinta, varanto, ennakoiva. Tuontiraja on edelleen oletus, ei havaittu verkkoraja.

## 4. Hypoteesit

**T1.** Varanto-ohjauksen vaje on havaitulla jaksolla alle 10 % hintaohjauksen vajeesta. Kumoutuu, jos se on vähintään 50 %; silloin S2:n stressitulos johtui synteettisen asetelman hintasarjasta. Väli 10–50 % raportoidaan ratkaisemattomana.

**T2.** Jos A80-aineistossa on Haapaniemen keskeytyksiä talvella 2025–26, niiden tunnit ajetaan N-1-tilanteena. Havainto kirjataan; hypoteesia ei aseteta ennen kuin tiedetään, onko keskeytyksiä.

## 5. Edellytys

Ajetaan vasta, kun K-PÄÄTÖKSEN parametrien resolveri on käytössä.
