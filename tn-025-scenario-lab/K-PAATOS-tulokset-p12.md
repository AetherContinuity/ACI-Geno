# K-PÄÄTÖS — poikkeama 12: Mustakorven hukkalämpö ja SMR

**14.12.2026** · [poikkeama 12](K-PAATOS-poikkeama-12.md), lukittu yhdistämällä #90 ennen ajoa · ajo `k_paatos/v13.py` ·
tulokset `k_paatos/tulokset/k-paatos-p12.json` · parametrien SHA256 `3fb598e8…c789`

**Arvaus, ei lukittu tulos.** Mustakorven lämpö 15–35 €/MWh, VolagHy 5–25 €/MWh, HP2:n jatko 30–80 M€
(poikkeama 5). Mittari 1, menetelmä A, perus-kysyntä, €/MWh verkkoon toimitettua lämpöä, [halpa, kallis].

## 1. Halvin strategia, kun Mustakorpi toimittaa lämpöä

Mustakorpi-tiloja on 12 (hukkalämpö 10 tai 20 %, VolagHy kyllä/ei, SMR ajallaan/myöhässä/ei).

| Järjestys | Vuosi | P0 kumpikin kulma | P1a halpa, P0 kallis | P2-50 halpa, P0 kallis |
|---|---|---|---|---|
| perus (SMR ensin) | 2024 | 9 | 3 | 0 |
| perus | 2025 | 9 | 2 | 1 |
| Mustakorpi ensin | 2024 | 9 | 3 | 0 |
| Mustakorpi ensin | 2025 | 9 | 2 | 1 |

Kun ostolämpöä tulee, investoimatta jättäminen (P0) on kalliissa kulmassa halvin kaikissa tiloissa.
Esimerkki 2025, ei VolagHyta, SMR ajallaan:

| | Ei Mustakorpea | Mustakorpi 10 % | Mustakorpi 20 % |
|---|---|---|---|
| P0 | 39,1 | 24,9–30,0 | 19,1–29,1 |
| P1a HP2:n jatko | 29,7–36,1 | 24,2–35,7 | 21,3–37,7 |
| P2-50 SMR 1 moduuli | 28,9–47,1 | 23,1–46,3 | 21,2–47,9 |
| P2-150 SMR 3 moduulia | 37,2–90,2 | 36,5–90,5 | 36,5–90,8 |

## 2. Kilpailu: kenen lämpö jää käyttämättä (2025, ei VolagHyta, SMR ajallaan, GWh/v)

| | Perusjärjestys: Mustakorven hylätty | Mustakorpi ensin: SMR:n hylätty |
|---|---|---|
| SMR 1 moduuli, Mustakorpi 10 % | 2 | 2 |
| SMR 1 moduuli, Mustakorpi 20 % | 80 | 78 |
| SMR 3 moduulia, Mustakorpi 10 % | 208 | 582 |
| SMR 3 moduulia, Mustakorpi 20 % | 443 | 816 |

Kolmen moduulin SMR hylkää omaa lämpöään 375 GWh/v jo ilman Mustakorpea. Kun Mustakorven lämpö otetaan
ensin, take-or-pay-SMR:n hinta nousee 37–90:stä 43–106 €/MWh:iin (20 %).

## 3. Havainnot

1. **Lautakunnan arvio pitää mallissa paikkansa kolmen moduulin kohdalla.** Kolme SMR-moduulia ja
   Mustakorven hukkalämpö sulkevat toisensa pois: hukkaan menee joko 0,2–0,5 TWh datakeskuksen lämpöä tai
   0,6–0,8 TWh maksettua SMR-lämpöä.
2. **Yksi moduuli mahtuu Mustakorven rinnalle.** Ristiriita on 0–80 GWh vuodessa.
3. **Ostolämpö suosii investoimattomuutta.** Arvatulla hinnalla Mustakorven lämpö syrjäyttää talven öljy-
   ja sähkökattilatuotannon, ja P0 laskee 39:stä 19–30 €/MWh:iin. Pääomaa sitovat vaihtoehdot eivät hyödy
   samalla tavalla, koska niiden pääoma on maksettava silti.
4. **Ajojärjestys ei muuta halvinta strategiaa** missään tilassa. Se muuttaa sen, kuka kantaa hukan:
   perusjärjestyksessä datakeskus, Mustakorpi ensin -järjestyksessä SMR:n maksaja.

## 4. Rajaukset

Mustakorven lämpö on vakioteho lokakuusta huhtikuuhun (50 tai 100 MW). Lämpöpumppujen sähköä ei simuloida,
joten mittarin 2 tuontihuippu on Mustakorpi-tiloissa aliarvioitu. Hinta on arvaus, jolle ei ole lähdettä
COP:n eikä pumpun hinnan osalta. Kaasumoottorivoimalaa (VE2) ei mallinneta. Tiloille ei anneta
todennäköisyyksiä: 14.12.2026 keskustelussa Mustakorpi ja sen hukkalämpö arvioitiin epävarmoiksi.
