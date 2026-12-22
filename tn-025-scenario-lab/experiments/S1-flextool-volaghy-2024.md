# FlexTool: VolagHy-tila, Kuopio 2024 (22.12.2026)

Actions-ajo 51088253436 (`tn025-flextool`, haara tn025-flextool-volaghy), tulos `S1-flextool-volaghy-2024-result.json`.
VolagHyn hukkalämpö 640 GWh/v (`volaghy_heat_mwh`, S) tasaisena 72,9 MW:n tehona, hinta 5 / 15 / 25 €/MWh
(`volaghy_heat_price_guess_eur_mwh` [H]); käyttämätön lämpö jäähdytetään pois. Muuten kuten `S1-flextool-vertailu-2024.md`.

## Tulokset (GWh/v, käyttökulu M€/v; VolagHy 15 €/MWh ellei toisin mainita)

| Tapaus | Käyttökulu | CHP-lämpö | CHP-sähkö | Sähkökattila | VolagHy käytetty / käyttämättä | SMR käyttämättä |
|---|---|---|---|---|---|---|
| Ei VolagHyta, varasto 0,8 | 27,46 | 752 | 149 | 259 | – | – |
| VolagHy, varasto 0,8 | 17,98 | 374 | 74 | 194 | 444 / 196 | – |
| VolagHy, varasto 6 | 17,21 | 373 | 74 | 192 | 448 / 192 | – |
| VolagHy + SMR 95 MW, varasto 0,8 | 3,95 | 105 | 21 | 52 | 203 / 437 | 182 |
| VolagHy 5 €/MWh | 13,21 | 365 | 73 | 124 | 524 / 116 | – |
| VolagHy 25 €/MWh | 22,15 | 405 | 80 | 220 | 389 / 251 | – |

Varaston investointioptimi (40 v, 5 %):

| | Uusi louhinta | Vanha luola |
|---|---|---|
| Ei VolagHyta | 4,3 GWh, netto 0,90 M€/v | 6,6 GWh, netto 1,37 M€/v |
| VolagHy 15 €/MWh | 2,0 GWh, netto 0,21 M€/v | 4,0 GWh, netto 0,42 M€/v |

Lämpövajetta ei synny missään tapauksessa.

## Havainnot

1. **Haapaniemi:** VolagHy puolittaa CHP:n lämmön (752 → 365–405 GWh) ja sähkön (149 → 73–80 GWh). CHP:n rooli
   siirtyy perustuotannosta talveen ja huippuihin. Kiinteitä kuluja ei ole mallissa, joten jatkon kannattavuutta tämä
   ei ratkaise, mutta sen tuotto-oletus pitää tarkistaa VolagHy-tilassa (K-PÄÄTÖS).
2. **SMR:** VolagHyn kanssa SMR on selvästi liikaa: käyttämätöntä lämpöä jää yhteensä noin 620 GWh/v, ja CHP:lle jää
   105 GWh. Ilmainen SMR-lämpö syrjäyttää maksullisen VolagHy-lämmön, joten käyttämätön osa näkyy VolagHyllä.
3. **VolagHy itse:** 30–40 % sen lämmöstä jää käyttämättä hinnasta riippuen (116–251 GWh/v), koska tasainen 73 MW
   ylittää kesän kuorman. Varasto ei muuta tätä (6 GWh: 196 → 192 GWh). Samasta syystä varasto ei ratkaissut SMR:n
   ylijäämää.
4. **Varasto:** VolagHy-tilassa optimikoko puolittuu ja nettohyöty laskee neljäsosaan (uusi louhinta 2,0 GWh,
   0,21 M€/v).
5. **Järjestelmän säästö:** VolagHy laskee käyttökulua 5,3–14,3 M€/v (25–5 €/MWh). Lämmön hinta ratkaisee, kuka
   säästön saa.

## Rajat

Yksi vuosi, täydellinen ennakkotieto, VolagHyn lämpö tasainen (ei käyttökatkoja eikä kausivaihtelua), hinta arvaus,
lämmön lämpötilataso ja siirtoyhteys Sorsasalosta verkkoon oletettu riittäviksi, ei kiinteitä kuluja.
