# K-TALVI v0.1 — tulokset

**7.12.2026** · ennakkokirjaus [K-TALVI v0.1](../K-TALVI-ennakkokirjaus-v0.1.md), [poikkeama 1](../K-TALVI-poikkeama-1.md) · Actions-ajo 47798689942 · [JSON](tulokset/k-talvi-v0.1.json)

S2:n stressiasetelma (ajo 47591570972) havaitulla säällä ja hinnoilla: 753 h alkaen 17.1.2026, paikallinen tuontiraja 50 MW, sähkönkulutus +25 %, SOEC, 8 moottoria. Stressijakson havaittu FI-hinta keskimäärin 158,1 €/MWh; 145 tuntia alle 100 €/MWh.

Poikkeama 1 kirjattiin haaraan ennen ajoa, mutta sitä ei yhdistetty mainiin ennen ajoa.

## T1

| Varasto | Hintaohjaus, vaje MWh | Varanto-ohjaus, vaje MWh | Suhde | Ratkaisu |
|---|---|---|---|---|
| **50 GWh (ensisijainen)** | 17 422 | 4 132 | 23,7 % | **ratkaisematon** (10–50 %) |
| 80 GWh | 17 422 | 44 | 0,3 % | vahvistuu |
| 120 GWh | 17 422 | 44 | 0,3 % | vahvistuu |

S2:n synteettisessä stressissä 50 GWh:lla suhde oli 0,7 % (35,17 / 4 876,35). Havaitulla talvella sama varasto ei riitä varanto-ohjaukselle.

## Kaikki ohjaukset

| Ohjaus | 0 GWh | 50 GWh | 80 GWh | 120 GWh | Varasto stressin alussa, 50 GWh |
|---|---|---|---|---|---|
| ei Satamaa | 17 560 | | | | |
| hinta | | 17 422 | 17 422 | 17 422 | 15,0 GWh |
| varanto | | 4 132 | 44 | 44 | 26,6 GWh |
| vaje | | 44 | 44 | 44 | 50,0 GWh |
| ennakoiva | | 44 | 44 | 44 | 41,6 GWh |

## Havainnot

1. **Havaittu talvi on S2:n synteettistä stressiä ankarampi.** Ilman Satamaa vaje on 17 560 MWh (S2: 6 312 MWh), pisin yhtäjaksoinen vaje 697 h. Tammi–helmikuu 2026 oli kylmempi kuin S2:n valitsema ikkuna tammikuussa 2025.
2. **Hintaohjaus ei hyödy varastosta lainkaan.** Se polttaa varaston syksyn kalliina tunteina (94,7 GWh moottorisähköä vuodessa) ja aloittaa stressin 15 GWh:lla kaikilla varastokoilla. Vaje on käytännössä sama kuin ilman Satamaa.
3. **Ohjaussäännön järjestys säilyy, mutta mitoitus ei.** Varanto-ohjaus on hintaohjausta parempi kaikilla koilla, mutta 50 GWh:lla se kuluttaa syksyllä niin paljon, että stressi alkaa 26,6 GWh:lla. Vaje- ja ennakoiva ohjaus pitävät varaston ja pärjäävät 50 GWh:lla.
4. **S2:n vahvin väite pitää paikkansa suunnaltaan, ei luvultaan.** "Varanto-ohjaus poistaa vajeen 50 GWh:lla" ei toistu havaitulla talvella; "ohjaussääntö ratkaisee enemmän kuin varaston koko" toistuu.

## Rajaukset

Paikallinen 50 MW:n tuontiraja on oletus, ei havaittu verkkoraja; havaittu tuontijakso oli valtakunnallinen. Kysyntä on mallinnettu 2024-kalibroinnista (perusteho 35 MW, S2:n tapaan), sähkönkulutuksen +25 % on S2:n oletus. Täyttökausi touko–tammikuu yhdellä sarjalla, ei kahta kalenterivuotta. Varaston teknologia (LNG/paine) ja sen pääoma eivät ole mallissa; 50–120 GWh on moninkertainen K-PÄÄTÖKSEN 15 GWh:iin nähden.
