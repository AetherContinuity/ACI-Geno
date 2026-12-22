# Lämpövaraston häviöherkkyys, Kuopio 2024 (22.12.2026)

Työtila-ajo, commit 4466343, `malli/run_buffer_2024.py --smr {0,95} --loss-per-h {0, 1e-5, 5e-5}`. Tulos
`S1-buffer-loss-2024-result.json` (jokaisen ajon sha256). Muut asetukset kuten kokosarjassa `S1-buffer-sweep-2024.md`;
ilman häviötä luvut toistuvat sellaisinaan. Ajo on deterministinen ja kestää sekunteja, siksi työtilassa.

Häviöarvot ovat herkkyyspisteitä [H], eivät arvioita Kuopion varastosta: 1e-5/h ≈ 0,7 % ja 5e-5/h ≈ 3,6 % täyden
varaston sisällöstä kuukaudessa. Häviö lasketaan varaston sisällöstä joka tunti.

## Ilman SMR:ää (hake 36,2 €/MWh)

| Varasto | Häviö GWh (0 / 1e-5 / 5e-5) | CHP-polttoaine M€ (0 / 5e-5) | Lämpökeskukset GWh |
|---|---|---|---|
| 0,8 GWh | 0 / 0,0 / 0,2 | 41,24 / 41,24 | 5,6 |
| 15 GWh | 0 / 0,9 / 4,6 | 41,36 / 41,55 | 1,1 |
| 30 GWh | 0 / 1,8 / 8,8 | 41,37 / 41,73 | 0,5 |
| 90 GWh | 0 / 4,8 / 23,8 | 41,19 / 42,25 | 0,1 |

CHP-sähkön arvo ei laske häviöiden myötä (13,3–13,4 M€ 15–90 GWh:lla), koska CHP kattaa häviön lisälatauksella;
häviö näkyy polttoainekuluna. Lämpökeskusten korvautuminen ei muutu.

## SMR 95 MW

| Varasto | Häviö GWh (0 / 5e-5) | SMR-lämpö varastoon GWh (0 / 5e-5) | SMR-lämpö hukkaan GWh (0 / 5e-5) |
|---|---|---|---|
| 0,8 GWh | 0 / 0,3 | 1,1 / 1,2 | 172 / 172 |
| 15 GWh | 0 / 5,3 | 4,9 / 7,6 | 168 / 165 |
| 30 GWh | 0 / 10,6 | 11,6 / 17,4 | 161 / 155 |
| 90 GWh | 0 / 33,6 | 30,1 / 47,7 | 143 / 125 |

Häviö kasvattaa SMR-lämmön virtausta varastoon, mutta lisäys on suurimmaksi osaksi häviötä: 90 GWh:lla varastoon menee
17,6 GWh enemmän ja häviötä tulee 33,6 GWh. Hukkalämmön väheneminen ei siis ole hyötykäyttöä.

Kaikissa 24 ajossa: ei lämpövajetta, tasapainotila saavutettu, vuodenvaihteessa varasto täynnä.

## Johtopäätös kokosarjan havaintoihin

- Havainto 1 (hyöty saavutetaan 15–30 GWh:lla) pysyy. Häviöt tekevät suuremmasta varastosta huonomman: 90 GWh:n
  lisähyöty CHP-sähkön arvossa on nolla, häviö 5–24 GWh vuodessa.
- Havainto 2 (tasainen 95 MW:n SMR jättää kesällä suuren osan lämmöstä käyttämättä) pysyy kaikilla häviöarvoilla.
- Rajat: yksi vuosi, idealisoitu ajojärjestys, ei investointikustannusta, häviö vakio-osuus ilman lämpötilariippuvuutta.
