# Sotkanet: Kuopion asumistuki ja toimeentulotuki 2015–2025

Haku: workflow `sotkanet-kunta`, Actions-ajo 51690406704 (25.12.2026), `tieto/tools/sotkanet_kunta.py`. Lähde THL Sotkanet
REST 1.1 (CC BY 4.0); tiedot Kelan rekistereistä, päivitetty 5/2026. Tulos `kuopio-asumistuki-toimeentulotuki-2015-2025.json`
(70 indikaattoria, joiden nimessä "asumistu" tai "toimeentulotu"; mukana haetut URLit). Kirjaus `tieto/loki/verkkoluennat.jsonl`.

Tarkoitus: kuvailla Kuopion kotitalouksien turvaverkkoa, jonka kautta lämmön hinnan nousu (TN-025-raportti § 4, puun
nollaluokitus) voi siirtyä Kelalle. Kuvaileva lähtötaso, ei testi.

| Vuosi | Yleinen asumistuki, % asuntokunnista (2320) | Eläkkeensaajan asumistuki, % asuntokunnista (2316) | Perustoimeentulotukea saaneet kotitaloudet (4019) | Pitkäaikaisesti toimeentulotukea saaneet kotitaloudet (4022) | Perustoimeentulotuki, 1000 € reaalihinnoin (4031) |
|---|---|---|---|---|---|
| 2015 | 11,3 | 8,7 | 6 517 | 2 027 | 22 350 |
| 2016 | 12,2 | 8,9 | 6 737 | 2 139 | 23 300 |
| 2017 | 20,2 | 9,1 | 8 115 | 2 303 | 26 374 |
| 2018 | 19,5 | 9,1 | 8 184 | 2 360 | 26 282 |
| 2019 | 19,3 | 9,2 | 7 810 | 2 241 | 25 132 |
| 2020 | 19,5 | 9,1 | 8 043 | 2 328 | 25 616 |
| 2021 | 18,8 | 8,9 | 7 580 | 2 317 | 23 845 |
| 2022 | 18,5 | 8,7 | 7 112 | 2 167 | 21 834 |
| 2023 | 19,1 | 8,7 | 6 942 | 2 030 | 20 919 |
| 2024 | 17,9 | 8,5 | 6 765 | 2 007 | 20 815 |
| 2025 | 9,4 | 8,1 | 7 177 | 2 618 | 27 312 |

## Rakennemuutokset (tulkinta vaatii nämä)

- **2017:** opiskelijat siirtyivät opintotuen asumislisästä yleiseen asumistukeen 1.8.2017 → yleinen asumistuki 12,2 → 20,2 %.
- **2025:** siirto takaisin asumislisään (Kela 30.10.2025: muutos opiskelijoiden asumistuessa laski saajamäärän alle 250 000
  ruokakuntaan) sekä yleisen asumistuen päättyminen omistusasunnoissa 1.1.2025 → 17,9 → 9,4 %. Osuuksia ennen ja jälkeen ei
  voi verrata sellaisenaan.
- Toimeentulotuen muutokset tulivat voimaan 2/2026; ne eivät ole vielä sarjassa.

## Havainto

Vuonna 2025 yleisen asumistuen osuus puolittui, ja samana vuonna pitkäaikaisesti toimeentulotukea saaneet kotitaloudet
lisääntyivät 30 % (2 007 → 2 618) ja perustoimeentulotuen määrä 31 % reaalisesti (20,8 → 27,3 M€). Ajallinen yhteys sopii
siihen, että tuen kantaminen siirtyi asumistuesta viimesijaiseen toimeentulotukeen. Syytä aineisto ei erottele: samaan vuoteen
osuvat opiskelijoiden siirto, omistusasuntojen rajaus ja työttömyyden kasvu.

## Puuttuu

Lämmitysmuoto. Sarja ei kerro, kuinka moni tuen saaja asuu kaukolämpötalossa, eikä erottele omistus- ja vuokra-asumista.
Asuntokuntien kokonaismäärä (osuuksien nimittäjä) on Tilastokeskuksen taulussa, ei tässä haussa.
