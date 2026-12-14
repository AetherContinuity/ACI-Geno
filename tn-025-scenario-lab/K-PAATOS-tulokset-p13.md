# K-PÄÄTÖS — poikkeama 13: kapasiteettisitoumus tulona

**14.12.2026** · [poikkeama 13](K-PAATOS-poikkeama-13.md), lukittu yhdistämällä #93 ennen laskentaa ·
ajo `k_paatos/v14.py` · tulokset `k_paatos/tulokset/k-paatos-p13.json` · parametrien SHA256 `eb5ab047…a6f8`

**Arvaus, ei lukittu tulos.** Lähtöarvot ovat arvausskenaarion (poikkeama 5) tulokset. D = 1 015 600 MWh,
annuiteettikerroin 0,1295 (5 %, 10 v).

**Korjaus ajon jälkeen, ennen tuloksen tulkintaa:** ensimmäinen ajo kaatui Mustakorpi-tiloihin, joissa
hukkalämpöä on 10 tai 20 %. Arvausskenaariossa niissä ei ole yhtään täydellistä vertailustrategiaa
(Mustakorven hinta puuttui ennen poikkeamaa 12). Koodiin lisättiin tyhjän vertailujoukon käsittely, ja
nämä tilat raportoidaan arvolla `null`. Laskentasääntö ei muuttunut.

## 1. Tasapainomaksu B (€/kW/v, [halpa, kallis])

Negatiivinen B: strategia on jo halvin ilman maksua.

| Tila | Vuosi | P1a (HP2:n jatko, 70 MWe) | P6c (moottorit, 55 MWe, osasumma) |
|---|---|---|---|
| ei VolagHyta, SMR ajallaan | 2024 | −58 … −112 | 233 … 426 |
| ei VolagHyta, SMR ajallaan | 2025 | +12 … −44 | 189 … 375 |
| ei VolagHyta, ei SMR:ää | 2025 | −67 … −44 | 174 … 375 |
| VolagHy | 2024 | −20 … +72 | 228 … 453 |
| VolagHy | 2025 | +21 … +114 | 237 … 491 |

Mustakorpi ilman hukkalämpöä antaa samat luvut kuin vastaava tila ilman Mustakorpea.

## 2. P1a:n lisäpääoman kantokyky (M€), kun datakeskus maksaa X €/kW/v

| X | Ei VolagHyta | VolagHy (2025) |
|---|---|---|
| 25 | 7–14 | 2 … −48 |
| 50 | 21–27 | 16 … −34 |
| 100 | 48–54 | 43 … −7 |

Negatiivinen arvo: maksu ei riitä tekemään P1a:sta halvinta.

## 3. Havainnot

1. **Ilman VolagHyta HP2:n jatko on jo halvin, ja kapasiteettimaksu on lisätuloa.** 50 €/kW/v nostaisi
   jatkon hintakaton noin 21–27 M€ arvauksen 30–80 M€:n päälle. 100 €/kW/v nostaisi sitä noin 50 M€.
2. **VolagHyn lämpö syrjäyttää HP2:n jatkon.** Silloin P1a tarvitsee 21–114 €/kW/v (2025) ollakseen
   halvin. Vain halvassa kulmassa kohtuullinen maksu riittää.
3. **Moottorit eivät rahoitu kapasiteettisitoumuksella** muuten kuin hyvin korkealla hinnalla:
   tasapaino 174–491 €/kW/v, ja luku on osasumma (nesteytys ja vastaanotto puuttuvat), eli todellinen
   tarve on suurempi.
4. **Mittakaava ostajalle (laskutoimitus, ei markkinahinta):** 500 MW:n datakeskus tarvitsee 400 MW
   sitoumuksen. 50 €/kW/v on 20 M€ vuodessa, eli noin 5 €/MWh sen kulutuksesta, jos käyttöaste on 90 %.

## 4. Rajaukset

Poikkeaman 13 § 3: HP2:n kelpoisuus vastapainevoimalana on epävarma; sitoumus 20 v vs jatko 10 v;
markkinahintaa ei arvata; esitys voi muuttua. Mustakorpi-tilat, joissa on hukkalämpöä, puuttuvat
(arvausskenaariossa ei vertailukohtia).
