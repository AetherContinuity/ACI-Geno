# K-TALVI — poikkeama 1

**7.12.2026** · kirjattu ennen ajoa · koskee [K-TALVI-ennakkokirjaus-v0.1.md](K-TALVI-ennakkokirjaus-v0.1.md)

Hypoteesia T1 ja sen kynnyksiä (alle 10 % vahvistaa, vähintään 50 % kumoaa, väli ratkaisematon) ei muuteta.

## 1. Asetelman kuvaus korjataan

Ennakkokirjauksen § 3 sanoo asetelman olevan "sama kuin S2:n synteettisessä stressissä, paitsi sää ja hinnat", mutta kuvaa sen virheellisesti (ALK 20 MW, 3 moottoria, 15 GWh). Vertailuluvut (6 312,42 / 4 876,35 / 35,17 MWh) ovat ajosta 47591570972, jonka asetelma on:

SOEC, 8 moottoria (`--scale-chain`, ketjun skaala 2), varasto 50 / 80 / 120 GWh, alkuvarasto 0, moottorin aktivointihinta 100 €/MWh, sähkönkulutuksen kasvu +25 %, HP-höyryraja 10, stressin tuontiraja 50 MW, 753 h. Ohjaukset hinta, vaje, varanto ja ennakoiva.

K-TALVI ajaa tämän asetelman. Ensisijainen vertailu on 50 GWh:n varasto, kuten S2:n raportoitu tulos; 80 ja 120 GWh raportoidaan.

## 2. Mitä muuttuu sään ja hinnan mukana

- **Stressi-ikkuna** on havaittu tuontijakso 17.1.2026 00 UTC alkaen 753 h. S2 valitsi ikkunan suurimman lämmön kysynnän mukaan.
- **Hintalattia** poistetaan (S2: 200 €/MWh), koska hinnat ovat havaittuja.
- **Sarja** on yksi 8 784 tunnin jakso 30.4.2025–1.5.2026: sää ja hinta 30.4.–30.9.2025 S2:n 2025-syötteestä (Actions-artefakti 15961852117, aukot S2:n menetelmällä), 1.10.2025 alkaen repossa olevasta talviaineistosta. S2 käytti kahta kalenterivuotta (2024 täyttö, 2025 stressi). Täyttökausi on nyt touko–tammikuu.
- **Kysyntä** S2:n tapaan 2024-kalibroinnista (perusteho 35 MW), ei K-PÄÄTÖS v0.2:n huippusovitusta, jotta asetelma pysyy samana.

## 3. Koodimuutos

`s2/run_integrated_annual.py` saa valinnaisen parametrin `--stress-start`. Ilman sitä käytös on ennallaan.
