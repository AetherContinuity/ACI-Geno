# FlexTool-vertailu: optimaalinen ajo vs. oma ohjaussääntö, Kuopio 2024 (22.12.2026)

Ajot `vertailu/flextool/` (FlexTool 4.8.0, HiGHS 1.15.1), tulos `S1-flextool-vertailu-2024-result.json`. Oma malli:
`S1-buffer-size-2024-result.json` (ei SMR:ää, häviö 1e-5/h). Käyttökulu = polttoaineet + sähkökattilan sähkö ja vero/verkko
− CHP-sähkön myynti, M€/v.

| Varasto | Käyttökulu, FlexTool | Käyttökulu, oma malli | Ero | Sähkökattilan lämpö GWh, FlexTool / oma |
|---|---|---|---|---|
| 0,8 GWh | 27,46 | 33,18 | 5,7 | 259 / noin 155 |
| 2,5 GWh | 26,37 | 32,74 | 6,4 | 257 |
| 6 GWh | 25,73 | 32,32 | 6,6 | 253 |
| 12,5 GWh | 25,42 | 31,77 | 6,4 | 254 |
| 30 GWh | 25,10 | 31,56 | 6,5 | 264 |

Varaston säästö 0,8 GWh:iin verrattuna:

| Varasto | FlexTool M€/v | Oma malli M€/v |
|---|---|---|
| 2,5 GWh | 1,09 | 0,44 |
| 6 GWh | 1,73 | 0,86 |
| 12,5 GWh | 2,04 | 1,41 |
| 30 GWh | 2,36 | 1,62 |

Investointioptimi (varasto 0,8 GWh + investointi, 40 v, 5 %):

| Hinta | Optimikoko | Nettohyöty M€/v | Oma malli (kokoiterointi) |
|---|---|---|---|
| Uusi louhinta 3,33 M€/GWh | 4,3 GWh | 0,90 | 1,5–2,5 GWh, alle 0,15 |
| Vanha luola 1,29 M€/GWh | 6,6 GWh | 1,37 | 6–12,5 GWh, enintään 0,53 |

Lämpövajetta ei synny missään ajossa.

## Havainnot

1. Suurin ero ei ole varastossa vaan sähkökattilan ohjauksessa: optimi ajaa sähkökattilaa noin 4 400 tuntia, kun spot on
   alle noin 27–29 €/MWh (CHP-lämmön rajakustannus miinus vero ja verkkomaksu), ja tuottaa sillä noin 100 GWh enemmän
   lämpöä kuin oma sääntö (168 h:n liukuva 30 %:n persentiili). Ero on noin 6 M€ vuodessa kaikilla varastokoilla.
2. Optimaalisella ohjauksella varaston arvo on 1,5–2,5-kertainen oman säännön arvoon pienillä koilla. Uudellakin
   louhinnalla noin 4 GWh:n varasto kannattaa (netto noin 0,9 M€/v), kun oma malli antoi alle 0,15 M€/v.
3. Täydellinen ennakkotieto yliarvioi todellisen arvon; todellinen ohjaus on näiden kahden välissä. Väli on suuri,
   joten aiempien kokeiden johtopäätös "uudella louhinnalla vain pieni varasto kannattaa" riippuu ohjaussäännöstä.

## Rajat

FlexTool-ajossa ei ole varaston reserviä eikä kausitavoitetta (ennakkotieto tekee ne tarpeettomiksi), ei huipputehon
arvoa eikä N1-tilannetta. Sama kysyntä, hinnat ja kattilat kuin omassa mallissa; CHP:n rakenne on yksinkertaistettu
vastapaineeksi kiinteällä sähkö/lämpö-suhteella molemmissa.
