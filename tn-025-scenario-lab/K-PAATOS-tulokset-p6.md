# K-PÄÄTÖS — poikkeama 6: tulokset

**8.12.2026** · [poikkeama 6](K-PAATOS-poikkeama-6.md), lukittu yhdistämällä #70 ennen ajoa · ajo `k_paatos/v06.py` · tulokset `k_paatos/tulokset/k-paatos-p6.json` · parametrien SHA256 `6af9f96a…2783`

**Herkkyysajo, ei lukittu tulos.** Tila Mustakorpi ei, VolagHy ei. Mittari 1, menetelmä A, €/MWh verkkoon toimitettua lämpöä (1 016 GWh/v). Väli on [low-kulma, high-kulma].

## 1. Lämmön hinta, kaasu ajovuoden hinnalla

| Strategia | 2024 | 2025 | 2024, puu ETS:ssä | 2025, puu ETS:ssä |
|---|---|---|---|---|
| P0 ei uutta | 37,9 | 39,1 | 58,6 | 63,4 |
| P1c hakekattila | 32,6–40,7 | 34,3–43,0 | 52,0–63,7 | 55,2–67,7 |
| P6c Light 1 -koko (1 moottori, 5 GWh) | 33,8–44,9 | 35,9–47,5 | 53,1–67,8 | 56,5–72,1 |
| P7 Light 1 | 35,2–48,4 | 37,0–50,9 | 54,0–70,7 | 57,0–74,5 |
| P6c Satama-koko (3 moottoria, 15 GWh) | 36,5–53,3 | 39,2–56,5 | 55,5–76,1 | 59,4–81,0 |
| P7 Satama | 38,7–59,6 | 40,9–62,7 | 57,2–81,2 | 63,5–85,1 |

## 2. Havainnot

1. **PtX-ketju ei saavuta kääntöpistettä parasta polttavaa vaihtoehtoa vastaan.** 46 tapauksessa 48:sta P7 on kalliimpi kuin P0 tai P1c, vaikka ketjun investointi olisi nolla (s* < 0). Ero ei siis johdu elektrolyysin, metanoinnin tai talteenoton hinnasta vaan moottoreista ja varastosta, eli varmuudesta, jota P0:ssa ja P1c:ssä ei ole. Investoinnin arvaus (Light 1: 31–55 M€, Satama: 62–110 M€) ei ratkaise tätä vertailua.
2. **Ainoa kääntöpiste on Light 1:n low-kulmassa, kun puun poltto on päästökaupassa.** Tarvittava avustus on 83 % (2024) ja 73 % (2025) ketjusta. Se ylittää 60 %:n, jota poikkeama testasi.
3. **Oikea vertailu optiolle on P6c**, koska sillä on sama varmuus ostokaasulla. Light 1:n option hinta (P7 − P6c) on M€ vuodessa:

   | Avustus | Puu ei ETS:ssä | Puu ETS:ssä |
   |---|---|---|
   | 0 % | 1,1–3,6 | 0,5–3,0 |
   | 40 % | 0,2–1,8 | −0,5–1,2 |
   | 60 % | −0,3–0,9 | −1,0–0,3 |

   Satama-koossa vastaava väli on 1,7–6,4 M€ vuodessa ilman avustusta ja −1,3–1,3 M€ 60 %:n avustuksella. **60 %:n avustuksella Light 1 on suunnilleen kustannusneutraali P6c:hen verrattuna:** kotimainen täydennys ja fossiiliton polttoaine tulevat korkeintaan noin 0,9 M€ vuodessa kalliimmiksi kuin ostokaasu.
4. **Puun polton päästöoikeus nostaa kaikkia polttavia strategioita 19–25 €/MWh** (EUA 2024 64,8 ja 2025 74 €/t × 0,40 t CO₂/MWh polttoainetta). Kaupungin lämmössä tämä vastaa noin 20–25 M€ vuodessa. Järjestys ei muutu, koska P7 polttaa myös puuta (HP3 ja hakekattila). PtX-ketjun talteenotto ei saa hyvitystä, koska e-metaani poltetaan omissa moottoreissa.
5. **Kaasun hintastressi ei kerro P7:stä mitään, koska mallissa on virhe.** v0.4:n ajojärjestys hinnoittelee P7:n moottorien polttoaineen fossiilisen kaasun hinnalla, vaikka moottorit käyttävät omaa e-metaania. Kun kaasu kallistuu, moottorit ajavat vähemmän, metaania tarvitaan vähemmän ja PtX:n ajotunnit putoavat (Light 1, 2025: 3 916 h → 792 h → 66 h). Stressi siis heikentää P7:ää, vaikka todellisuudessa sen pitäisi vahvistaa sitä. Kirjattu v0.4:n rajaukseen ("PtX:n ajotunnit valitaan ensimmäisen ajon polttoaineesta"). Korjaus vaatii poikkeaman ennen kuin stressitulosta käytetään.

## 3. Mitä tämä tarkoittaa

- **Lämmön hinnalla Satama Light ei pärjää P0:lle eikä hakekattilalle**, millään avustuksella. Sen peruste on varmuus ja fossiilittomuus, kuten ennakkokirjaus edellytti (P4/P7 vs P6).
- **Varmuuden hinnoissa Light 1 pärjää P6c:lle**, jos noin 60 % ketjun investoinnista saadaan avustuksena. Rahoittajalta pyydettäisiin siis noin 18–33 M€ (60 % 31–55 M€:sta). Pilotin vuosikustannus omistajalle olisi silloin −0,3…+0,9 M€ ostokaasuvarmuuteen verrattuna.
- **Pitkän tuontikriisin arvoa tämä ajo ei mittaa.** Se kuuluu K-TALVI:in (täydennys 0 rekkaa/vrk). Kaasun hintastressi pitää ajaa uudelleen, kun moottorien polttoaineen hinnoittelu on korjattu.

## 4. Rajaukset

CO₂-puskurin, nesteytyksen ja vastaanoton pääoma puuttuu. Light 1:n talteenotto on skaalattu lineaarisesti. Sähkön hinta on ajovuoden hinta myös kaasustressissä. Tila on vain M0–V0.
