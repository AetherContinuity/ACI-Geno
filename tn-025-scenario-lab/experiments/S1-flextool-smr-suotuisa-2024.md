# FlexTool: yksi LDR-50 SMR:lle suotuisimmassa tilassa, Kuopio 2024 (22.12.2026)

Actions-ajo 51096615676 (`tn025-flextool`, haara tn025-smr-suotuisa), tulos `S1-flextool-smr-suotuisa-2024-result.json`.

**Tila.** HP2 suljettu (jäljelle HP3 100 MWth / 50 MWe), ei VolagHyta, lämpökeskukset 362 MW ja sähkökattila 60 MW
ennallaan. Optimi valitsee investoinnit: yksi LDR-50 (enintään 50 MW; sarjayksikön alaraja 75 M€ = 1 500 €/kW tai
FOAK-alaraja 200 M€ = 4 000 €/kW; käyttökulu 19 €/MWh, alaraja), biomassalämpökattila (440 €/kW, kiinteä 34,6 €/kW/v,
hyötysuhde 1,149) ja lämpövarasto (uusi louhinta). 40 v SMR / 25 v kattila, 5 %. Puu joko nollaluokiteltu (36,2 €/MWh)
tai päästökaupassa (62,3 €/MWh).

## Tulokset (kokonaiskulu = käyttö + investointien annuiteetti + kiinteät, M€/v)

| Tapaus | Kokonaiskulu | SMR | Biokattila | Varasto | SMR-lämpö |
|---|---|---|---|---|---|
| Puu päästökaupassa, SMR 1 500 €/kW | 41,72 | 50 MW | 54 MW | 6,9 GWh | 332 GWh |
| Puu päästökaupassa, SMR 4 000 €/kW (FOAK) | 48,66 | 50 MW | 54 MW | 6,9 GWh | 332 GWh |
| Puu päästökaupassa, ei SMR-vaihtoehtoa | 51,74 | – | 104 MW | 6,3 GWh | – |
| Puu nollaluokiteltu, SMR 1 500 €/kW | 28,03 | 50 MW | 47 MW | 11,1 GWh | 307 GWh |
| Puu nollaluokiteltu, ei SMR-vaihtoehtoa | 31,36 | – | 98 MW | 10,5 GWh | – |

Optimi rakentaa SMR:n aina, kun se on vaihtoehtona, ja ajaa sitä 6 100–6 600 h/v.

## Kannattavuusraja (johdettu ajoista)

SMR:n säästö verrattuna biokattilaratkaisuun 1 500 €/kW:lla: 3,3 M€/v (puu nollaluokiteltu) ja 10,0 M€/v (puu
päästökaupassa). 1 000 €/kW lisää annuiteettia 2,9 M€/v (50 MW, 40 v, 5 %) vuoden lopun annuiteettina; FlexTool laskee
vuoden alun annuiteetin (`discount_offset_investment` 0, tekijä 1/1,05), jolloin lisäys on 2,8 M€/v ja rajat nousevat
noin 5 %: nollaluokiteltuna noin 100–135 M€, päästökaupassa noin 220–255 M€ (katselmointi 22.12.2026, A7; raportti
käyttää näitä). Ajo ei muutu investointikustannuksen
mukana, joten raja on lineaarinen arvio:

| Puu | Käyttökulu 19 €/MWh | Käyttökulu 25 €/MWh |
|---|---|---|
| Nollaluokiteltu (nykyinen ja ehdotettu sääntely) | noin 2 600 €/kW ≈ 130 M€ / reaktori | noin 2 000 €/kW ≈ 100 M€ |
| Päästökaupassa | noin 4 900 €/kW ≈ 250 M€ | noin 4 200 €/kW ≈ 210 M€ |

Rekisterissä sarjayksikkö 75–150 M€ / reaktori ja ensimmäinen laitos 200–360 M€.

## Havainnot

1. Kun HP2 suljetaan eikä VolagHyta tule, 50 MW:n SMR on optimin valinta biokattilan ja varaston rinnalla, jos
   reaktori maksaa sarjahinnan alapään. Kesäylijäämää ei synny, koska 50 MW mahtuu kesän kuormaan paremmin kuin 95 MW.
2. Nykyisellä sääntelyllä (puu nollaluokiteltu) raja on noin 100–130 M€ reaktorilta, siis rekisterin
   sarjahintojen (75–150) alaosa. Ensimmäinen laitos (200–360 M€) ei kannata.
3. Jos puu menettää nollaluokituksen, raja nousee noin 210–250 M€:oon, ja ensimmäisenkin laitoksen alapää on rajalla.
4. Johtopäätös "SMR ei kannata" pitää siis, jos HP2:n käyttöikää jatketaan, VolagHy rakentuu tai reaktori on
   ensimmäinen laatuaan. Se ei pidä tilassa, jossa HP2 suljetaan ilman VolagHyta ja reaktori saadaan sarjahintaan.

## Rajat

Yksi vuosi, täydellinen ennakkotieto, SMR:n käyttökulu sisältää polttoaineen ja jätehuollon (rekisteri), ei erillisiä
kiinteitä kuluja, lupa-, sijoitus- eikä aikatauluriskiä, SMR-investointi jatkuva 0–50 MW. HP2:n jatkon vaihtoehto
(30–80 M€) ei ole tässä ajossa; se on K-PÄÄTÖKSESSÄ.
