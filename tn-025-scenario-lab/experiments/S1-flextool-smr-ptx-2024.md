# FlexTool: SMR ja PtX optimaalisessa ajossa, Kuopio 2024 (22.12.2026)

Actions-ajo 51072716373 (`tn025-flextool`, haara tn025-flextool-smr-ptx, FlexTool 4.8.0). Tulos
`S1-flextool-smr-ptx-2024-result.json` (myös haarassa flextool-vertailu). Rakenne kuten `S1-flextool-vertailu-2024.md`,
lisäksi:
- SMR 95 MW (2 × LDR-50, verkko-osuus 0,95), muuttuva kustannus 0 kuten omassa mallissa; käyttämätön teho = hylätty lämpö.
- PtX 20 MWe (`satama_electrolysis_mw` [H]): CH4 0,505 ja reaktiolämpö 0,083 MWh sähkö-MWh:ta kohti (kiinteä suhde),
  sähkö spot + vero + verkkomaksu (elektrolyysin veroluokka varmentamatta [H]). CH4 myydään hinnalla 60 / 100 / 140 /
  200 €/MWh: herkkyys, koska tuotteen hinta on rekisterissä avoin [?]. Matalalämpö (60 °C) ei mukana.

## Tulokset, varasto 0,8 GWh (GWh/v, käyttökulu M€/v)

| Tapaus | Käyttökulu | CHP-lämpö | Sähkökattila | SMR-lämpö | SMR käyttämättä | PtX-sähkö | CH4 | PtX-lämpö |
|---|---|---|---|---|---|---|---|---|
| Perus | 27,46 | 752 | 259 | – | – | – | – | – |
| PtX, 60 €/MWh | 25,95 | 748 | 256 | – | – | 85 | 43 | 7,0 |
| PtX, 100 €/MWh | 23,89 | 746 | 255 | – | – | 115 | 58 | 9,6 |
| PtX, 140 €/MWh | 21,36 | 744 | 255 | – | – | 134 | 68 | 11,1 |
| PtX, 200 €/MWh | 16,97 | 743 | 255 | – | – | 153 | 77 | 12,7 |
| SMR | 7,06 | 273 | 88 | 652 | 182 | – | – | – |
| SMR + PtX 100 €/MWh | 3,68 | 270 | 86 | 648 | 187 | 115 | 58 | 9,5 |

6 GWh:n varastolla SMR:n käyttämätön teho on 177 GWh (0,8 GWh: 182); PtX:n ajo ei muutu. Lämpövajetta ei synny.

## Havainnot

1. Tasainen 95 MW:n SMR jättää optimaalisessakin ajossa 177–182 GWh vuodessa käyttämättä. Oman mallin havainto
   (143–172 GWh) ei siis johdu ohjaussäännöstä. Osa käyttämättömyydestä on optimin valinta: kalliilla tunneilla CHP:n
   sähköntuotanto kannattaa, vaikka SMR-lämpöä olisi tarjolla.
2. PtX käy 4 250 h (60 €/MWh) – 7 650 h (200 €/MWh) vuodessa. Se ei juuri kilpaile sähkökattilan kanssa (kattila
   259 → 255 GWh) eikä hyödynnä SMR:n ylijäämälämpöä, koska se on sähkön käyttäjä. Reaktiolämpö on 7–13 GWh/v,
   noin 1 % lämmön tarpeesta.
3. PtX:n käyttökate perustapaukseen verrattuna on 1,5 / 3,6 / 6,1 / 10,5 M€/v hinnoilla 60 / 100 / 140 / 200 €/MWh.
   Investointi (elektrolyysi 1 900–2 300 €/kWe, metanointi 400–1 500 €/kW CH4, rekisteri) on 42–61 M€, annuiteetti
   3,4–4,9 M€/v (20 v, 5 %). Kannattavuusraja on siis noin 96–121 €/MWh CH4 ennen käyttö- ja kunnossapitokuluja ja
   pinon vaihtoa.

## Rajat

Yksi vuosi, täydellinen ennakkotieto (yläraja), PtX:n kapasiteetti kiinteä 20 MWe eikä optimoitu, ei CO2-lähteen
hintaa eikä saatavuutta (RFNBO-säännöt: säädösrekisteri `rfnbo_hiilidioksidin_alkupera`), ei vetyvarastoa, SMR:n
kustannus 0.
