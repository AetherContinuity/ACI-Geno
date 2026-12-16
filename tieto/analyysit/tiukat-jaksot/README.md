# Tiukat jaksot: kesto, palautuminen, toistettavuus

**Tila:** kuvaileva perustaso. Menetelmä lukittu 16.12.2026 ennen talven 2026–27 dataa (`kuvaa.py`).
**Peruste:** Ruotsin strategisen reservin valmistelussa erotettiin aktivointiaika, kesto, palautuminen ja
toistettavuus (12 h → 2 h; PR #125). Tämä mittaa, mitä Suomen havaitut tiukat tilanteet ovat vaatineet samoilla käsitteillä.

## Aineisto ja määritelmä

- Syöte: WEM:n lukittu kalibrointi `aethercontinuity.github.io:tools/data/rp-margin-talvi-2025-2026.json`
  (hash 11b0dc5b68a2), 1.10.2025–31.3.2026, 17 470 varttia. Fingrid DS 373/374/342, CC BY 4.0.
- RP_margin = (tarjottu ylössäätö − max(0, aktivoitu)) / tarjottu ylössäätö.
- Tapahtuma = yhtäjaksoiset vartit, joilla RP_margin < raja. Rajat ovat kalibroinnin vyöhykerajat
  (0,6 / 0,4 / 0,2 / 0,05). Niitä ei valittu tätä analyysia varten.

## Tulos, talvi 2025–26

| Raja | Tapahtumia | Tunteja yht. | Pisin yhtäjaksoinen | ≤ 2 h | Eniten tunteja / vrk | Pisin peräkkäisten päivien putki |
|---|---|---|---|---|---|---|
| < 0,6 | 116 | 70,8 | 2,75 h | 96 % | 7,25 h (14.1.) | 3 |
| < 0,4 | 25 | 14,0 | 2,25 h | 96 % | 2,75 h | 1 |
| < 0,2 | 9 | 4,0 | 1,25 h | 100 % | 1,75 h | 1 |
| < 0,05 | 4 | 1,5 | 0,75 h | 100 % | 0,75 h | 1 |

Palautuminen: saman vuorokauden tapahtumien väli 0,25–10,25 h (raja 0,6), 0,25–7,5 h (raja 0,4).
Pisimmät tapahtumat olivat 13.10. ja 17.10.2025 sekä 30.1.2026. Lokakuun syy on selvittämättä [?].

## Mitä tämä tarkoittaa

1. **Keskitalvena korjauskyvyn niukkuus oli lyhytkestoista.** Kaikki tapahtumat kestivät alle 3 h, ja
   tiukemmilla rajoilla ne eivät toistuneet peräkkäisinä päivinä. Tämä on linjassa ACER:n (4 h akku kattaa
   75 % Baltian tapahtumista) ja Ruotsin 2 h vähimmäiskeston kanssa. **Se ei tue ACI:n monipäiväistä kehystä
   tämän talven osalta.**
2. **Talvi oli lämpötilaltaan keskitasoa** (ka −4,9 °C, alle −10 °C 20 % otostunneista; kalibrointitiedoston
   `_temperature_context`). Kuuden vuorokauden kylmää ja vähätuulista jaksoa ei havaittu, joten se ei ole
   mitattu eikä kumottu.
3. **Mittari ei näe kaikkea.** RP_margin mittaa säätöreservin jäljellä olevaa korjauskykyä, ei energiavajetta.
   Tuonnilla katettu monipäiväinen niukkuus näkyy hinnoissa ja tuonnissa, ei välttämättä tässä sarjassa.
   Tuloksesta ei siksi voi päätellä, että monipäiväistä riskiä ei ole. Siitä voi päätellä, että se ei ole
   näkynyt korjauskyvyn katoamisena.
4. **Yksi talvi.** DS 373 alkaa 3/2025, joten aiempia talvia ei voi mitata RP_marginilla.

## Seuraavaksi

- Talvi 2026–27 mitataan samalla skriptillä muuttamatta rajoja. Jos kylmä jakso toteutuu, sen tulos
  verrataan tähän perustasoon.
- Ennen sitä ei muuteta tulkintaa eikä lisätä uusia rajoja tähän tiedostoon.
