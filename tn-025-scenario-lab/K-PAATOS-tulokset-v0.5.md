# K-PÄÄTÖS — tulokset v0.5: mittari 2 korjatulla ajojärjestyksellä

**7.12.2026** · [poikkeama 4](K-PAATOS-poikkeama-4.md), lukittu yhdistämällä #65 ennen ajoa · ajo `k_paatos/v05.py` · tulokset `k_paatos/tulokset/k-paatos-v0.5-m2.json` · parametrien SHA256 `a2a9fdfa…8d17`

Mittari 1 (lämmön hinta) ja mittari 3 (vikatilanteen lämpövaje) ovat v0.4:n mukaiset ([tulokset v0.4](K-PAATOS-tulokset-v0.4.md)). Tämä raportti koskee vain mittaria 2: tuontia kylmimmän viikon (168 h) aikana.

## 1. Tarkistus

Ikkunan lämpövaje on molemmilla säännöillä sama kaikissa 18 strategiassa ja 48 tilassa (0 poikkeamaa). Uusi ajojärjestys ei siis synnytä eikä peitä lämpövajetta.

## 2. Tuontihuippu, MW (ei VolagHyta eikä Mustakorpea, SMR ajallaan)

| Strategia | 2024: v0.4 → v0.5 | Talvi 2025–26: v0.4 → v0.5 | Keskimääräinen tuonti talvella, v0.5 |
|---|---|---|---|
| P1a HP2:n jatko | 16 → 16 | 15 → 15 | 15 |
| P6c, P7, P7s-50 (kattila ja moottorit) | 86 → 64 | 74 → 51 | 15 |
| P6 ostokaasu ja moottorit, ei kattilaa | 124 → 64 | 111 → 51 | 15 |
| P6o moottorit öljyllä | 128 → 68 | 113 → 53 | 20 |
| P1c hakekattila | 86 → 86 | 74 → 74 | 60 |
| **P0 ei uutta tuotantoa** | **146 → 86** | **134 → 74** | **60** |
| P2-50 / P3-50 SMR 1 moduuli | 146 → 86 | 134 → 74 | 60 |
| P3-150 SMR 3 moduulia | 136 → 86 | 93 → 76 | 71 |

## 3. Havainnot

1. **P0 on sähkötehossa yhtä hyvä kuin hakekattila.** v0.4:ssä P0:n 60 MW:n lisätuonti tuli kokonaan sähkökattilasta, joka ajoi niukimmilla tunneilla ennen öljykattiloita. Korjatulla järjestyksellä P0 ja P1c ovat samat (86 MW vuoden 2024 säällä, 74 MW talvella 2025–26), koska kummallakin paikallinen sähkö on vain HP3:n 50 MWe. Hakekattilan etu P0:aan jää siis kahteen asiaan:
   - öljyn hintariskiin ja määrään (P0 polttaa öljyä 79 GWh vuodessa)
   - vikatilanteeseen ilman varakattiloita (mittari 3).
   
   Lämmön hinnassa ja kylmimmän viikon sähkötehossa ne ovat tasoissa. P0 ei vaadi investointia, P1c vaatii 76–104 M€.
2. **Moottorit puolittavat keskimääräisen tuonnin, mutta huippu laskee vain 22–23 MW.** Kolmen moottorin 55 MWe pudottaa keskituonnin 60 MW:sta 15 MW:iin. Polttoaine (15 GWh) riittää kuitenkin vain 136 tunniksi ikkunan 168 tunnista. Huippu osuu tunneille, joilta polttoaine loppui. Varaston koko ratkaisee huipun, moottoriteho keskiarvon. Täysi 55 MW:n huipunleikkaus vaatisi varaston, joka kattaa koko viikon, noin 18,5 GWh.
3. **Hukattua lämpöä ei juuri synny.** Moottorien lämpö syrjäyttää kylmimmällä viikolla öljykattiloita ja hakekattilaa. Ainoa poikkeus on P7s-50: talvella hukkaa syntyy 2 MWh, ja huipputeho on 1,3 MW. Hukkajäähdytin ei ole talvella mitoittava. Kesän hukka (v0.4, mittari 1) on eri asia.
4. **HP2:n jatko pysyy sähkötehossa ylivoimaisena.** Sen tuontihuippu on 15–16 MW, koska 70 MWe tuotetaan koko viikon ilman varastorajaa.
5. **Kun Mustakorpi ja VolagHy rakentuvat, paikallinen tuotantovalinta ei juuri vaikuta tuontiin.** Hankkeiden kuorma vie tuonnin 810–840 MW:iin. Moottorivaihtoehdot voittavat näissä tiloissa HP2:n jatkon 0,6–12 MW:llä, eli enintään 1,5 %. Mittarin 2 ero strategioiden välillä on merkityksellinen vain tiloissa, joissa hankkeet jäävät toteutumatta.

## 4. H2 mittarilla 2

| | v0.4-sääntö | v0.5-sääntö |
|---|---|---|
| Laajennettu joukko | P1a/P1b paras 39 tilassa 48:sta, loput tasapelejä | P1a/P1b paras 36 tilassa; moottoristrategiat (P4, P6, P6c, P7, P7s) 12 tilassa, kaikki Mustakorpi- ja VolagHy-tiloja |
| v0.3-joukko | P1 paras 39 tilassa, 9 tasapeliä | P1 paras 36 tilassa, P4/P4b/P6 12 tilassa |
| H2 | vahvistuu (ei dominoivaa) | vahvistuu (ei dominoivaa) |

Tulos ei riipu säännöstä: kummallakaan säännöllä mikään strategia ei ole paras kaikissa tiloissa. Säännöstä riippuu se, missä HP2:n jatko häviää. v0.5:llä se häviää vain tiloissa, joissa hankkeiden kuorma tekee eron merkityksettömäksi.

## 5. Mitä tämä muuttaa kokonaiskuvassa

- **P0 vahvistuu.** Kylmimmän viikon sähköteho ei erota P0:aa hakekattilasta, ja lämmön hinta on samaa luokkaa. Hakekattilan 76–104 M€ ostaa suojan öljyn hintaa ja varakattiloiden menetystä vastaan. Investointia ei voi perustella lämmön hinnalla eikä sähköteholla.
- **Moottorien arvo riippuu varaston koosta.** Ulkopuolisen maksajan kannattaa maksaa sekä moottoriteho (MW) että varaston kesto (tunteina kylmimmällä viikolla). Pelkkä teho ilman varastoa leikkaa keskiarvoa mutta ei huippua.
- **HP2:n jatkon hinta on edelleen kysymys numero yksi.** Se on paras sähkötehossa ja halvin lämmössä, jos jatko maksaa alle noin 90–140 M€.
