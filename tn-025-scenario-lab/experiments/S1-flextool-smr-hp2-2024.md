# FlexTool: yksi LDR-50 HP2:n rinnalla, Kuopio 2024 (22.12.2026)

Actions-ajo 51118934805 (`tn025-flextool`, haara tn025-raportti, commit f456a0a), tulos
`S1-flextool-smr-hp2-2024-result.json`. Syy: Gemini-katselmointi A4 (raportin väitettä "SMR ei kannata, jos HP2:n
käyttöikää jatketaan" ei ollut testattu 50 MW:n reaktorilla).

**Tila.** Kuten `S1-flextool-smr-suotuisa-2024.md`, mutta HP2 jatkaa (Haapaniemi 300 MWth ennallaan), ei VolagHyta.
Optimi valitsee: yksi LDR-50 (enintään 50 MW, 1 500 €/kW, käyttökulu 19 €/MWh), biomassalämpökattila ja lämpövarasto
(uusi louhinta). HP2:lta puuttuvat kiinteät kulut ja jatkon investointi (kuten muissakin ajoissa).

## Tulokset (kokonaiskulu = käyttö + investointien annuiteetti + kiinteät, M€/v)

| Tapaus | Kokonaiskulu | SMR | Biokattila | Varasto | SMR-lämpö | Haapaniemen lämpö |
|---|---|---|---|---|---|---|
| Puu nollaluokiteltu, SMR 1 500 €/kW | 25,45 | 50 MW | – | 1,6 GWh | 310 GWh | 490 GWh |
| Puu nollaluokiteltu, ei SMR-vaihtoehtoa | 26,56 | – | – | 3,5 GWh | – | 758 GWh |
| Puu päästökaupassa, SMR 1 500 €/kW | 40,20 | 50 MW | – | 2,1 GWh | 334 GWh | 375 GWh |
| Puu päästökaupassa, ei SMR-vaihtoehtoa | 50,32 | – | 42 MW | 2,1 GWh | – | 441 GWh |

## Kannattavuusraja

Säästö 1 500 €/kW:lla: 1,1 M€/v (nollaluokiteltu) ja 10,1 M€/v (päästökaupassa). FlexToolin annuiteetilla (vuoden
alun maksut, 40 v, 5 %) 1 000 €/kW lisää 50 MW:n reaktorin kulua 2,8 M€/v. Lineaarinen raja, käyttökulu 25–19 €/MWh:

| Puu | HP2 jatkaa | HP2 suljettu (`S1-flextool-smr-suotuisa-2024.md`) |
|---|---|---|
| Nollaluokiteltu | noin 60–95 M€ / reaktori | noin 100–135 M€ |
| Päästökaupassa | noin 220–255 M€ | noin 220–255 M€ |

Rekisterissä sarjayksikkö 75–150 M€ ja ensimmäinen laitos 200–360 M€.

## Havainnot

1. Optimi rakentaa 50 MW:n SMR:n myös HP2:n rinnalla, jos reaktori maksaa sarjahinnan alarajan. Säästö on kuitenkin
   nollaluokitellulla puulla pieni (1,1 M€/v), koska SMR syrjäyttää halpaa HP2-lämpöä (758 → 490 GWh) ja CHP-sähköä.
2. Nykyisellä sääntelyllä SMR kannattaa HP2:n rinnalla vain, jos reaktori maksaa alle noin 60–95 M€; HP2:n sulkeminen
   nostaa rajan noin 100–135 M€:oon. Raportin väite "SMR ei kannata, jos HP2:n käyttöikää jatketaan" pätee siis vain
   sarjahinnan keski- ja yläpäässä.
3. Jos puun nollaluokitus poistuu, raja on noin 220–255 M€ HP2:sta riippumatta, ja SMR kannattaa sarjahinnalla.
   Ratkaiseva ehto on puun asema päästökaupassa, ei HP2.
4. Raja on yläraja: SMR:ltä puuttuvat kiinteät kulut, lupa- ja aikatauluriski. HP2:n jatkon investointi ei vaikuta
   vertailuun, koska HP2 on mukana molemmissa tapauksissa.
