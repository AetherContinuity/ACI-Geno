# Lämpövaraston huipputehon arvo, Kuopio 2024 ja talvi 2025–2026 (22.12.2026)

Työtila-ajo, `malli/run_buffer_capacity.py` (105 s). Tulos `S1-buffer-capacity-2024-result.json` (sha256 `e33d0d1ad9840a5caffb95ec5c6960832d4a27f539a0b2e61c7e8d3b6dd4deba`),
sisältää rekisterien snapshotit ja talven täydennetyt tunnit (29 h, aukot enintään 2 h, lineaarinen).

**Kysymys.** Kuinka paljon Kuopion 362 MW:n lämpökeskustehosta varasto voi korvata ilman lämpövajetta, ja mitä se on
euroina?

**Menetelmä.** Jokaiselle koolle haetaan pienin lämpökeskusten teho (1 MW:n tarkkuus), jolla vajetta ei synny:
- N0: normaali käyttö. 2024 koko vuosi (alkutila täysi) ja talvi 1.10.2025–30.4.2026 (alkutila = reservi 25 %).
- N1: Haapaniemen tarjous 100 MW:iin 72 tunniksi suurimman 72 h:n kysynnän ajaksi (HP2:n 200 MWth menetys [H]):
  2024 alkaen 3.1. klo 20 ja talvella alkaen 31.1.2026 klo 8 (pakkasjakso).
- Sähkökattila 60 MW, purku 200 MW, lataus 120 MW, häviö 1e-5/h. Kysynnän huippu 375 MW (2024) ja 331 MW (talvi).

Korvatun tehon arvo 6 207 €/MW vuodessa = kiinteä kulu 1 950 €/MW/v + uusimisinvestoinnin annuiteetti
(60 000 €/MW, 25 v, 5 %), DEA:n kaukolämpökattila (`dh_boiler_*`). Jos kattilat ovat jo maksettuja eikä niitä uusita,
arvo on vain kiinteä kulu.

## Tulokset

| Koko GWh | Tarve N0 MW | Tarve N1 MW | Korvattava (N1) MW | Lisä nykyiseen MW | Arvo M€/v (uusiminen / vain kiinteä) |
|---|---|---|---|---|---|
| 0,8 | 62 | 262 | 100 | 0 | 0 / 0 |
| 2,5 | 50 | 250 | 112 | 11 | 0,07 / 0,02 |
| 6 | 34 | 233 | 129 | 28 | 0,18 / 0,06 |
| 12,5 | 0 | 187 | 175 | 74 | 0,46 / 0,14 |
| 30 | 0 | 75 | 287 | 187 | 1,16 / 0,36 |

Sarake "Lisä nykyiseen" on laskettu pyöristämättömistä megawateista, joten se voi poiketa 1 MW näkyvien lukujen
erotuksesta (katselmointi 22.12.2026, C3).

N1 ratkaisee mitoituksen kaikilla koilla; talven 2025–2026 pakkasjakso ei ollut 2024:ää vaativampi (normaalikäytössä
talvi ei tarvitse lämpökeskuksia lainkaan).

Yhdistettynä kokoiterointiin (`S1-buffer-size-2024.md`, ei SMR:ää, häviö 1e-5/h, korko 5 %), nettohyöty M€/v
käyttökulun säästö − varaston annuiteetti + huipputehon arvo (uusiminen):

| Koko GWh | Vanha luola | Uusi louhinta |
|---|---|---|
| 2,5 | 0,39 | 0,19 |
| 6 | 0,65 | 0,03 |
| 12,5 | 0,99 | −0,40 |
| 30 | 0,59 | −2,89 |

## Havainnot

1. Huipputehon arvo nostaa valmiin luolan hinnalla parhaan koon noin 12,5 GWh:iin (noin 1 M€/v). Uudella louhinnalla
   paras koko pysyy 2,5 GWh:ssa ja nettohyöty noin 0,2 M€:ssa vuodessa.
2. Arvo on pieni, koska kaukolämpökattila on halpa (60 000 €/MW). Varaston gigawattitunti maksaa 1,3–3,3 M€;
   sillä saa 20–55 MW kattilatehoa.
3. Jos nykyiset kattilat ovat maksettuja eikä niitä tarvitse uusia, huipputehon arvo on noin kolmannes taulukon arvosta.

## Mallikorjaus

Ajon aikana löytyi virhe: syrjäytys ei vähentänyt purkutehosta sitä osaa, jonka varasto jo antoi vajeeseen, ja
saattoi jättää lämpövajetta (12,5 GWh tarvitsi 74 MW enemmän kuin 6 GWh). Korjattu `s1_annual_buffer.py`:ssä,
regressiotesti lisätty. Kokosarjan (51022859045), häviöherkkyyden ja kokoiteroinnin tulokset tarkistettiin
uudelleenajolla: ei eroja, koska niissä lämpökeskuksia oli 362 MW eikä vajetta syntynyt.

## Rajat

N1:n kesto (72 h) ja jäljelle jäävä teho (100 MW) ovat hypoteeseja; pidempi vika vaatii enemmän. Talven alkutila
on varovainen. Kattilahinta on DEA:n uuden kaasukattilan arvo, ei Kuopion öljykattiloiden. Kattiloiden
sijainti verkossa (paine- ja siirtorajat) puuttuu: korvattava teho on tehotaseen yläraja.
