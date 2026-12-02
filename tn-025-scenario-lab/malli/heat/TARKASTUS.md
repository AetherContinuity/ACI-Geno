# Lämpömoduuli — tarkastus (kierros 1)

**Rakentaja:** Kimi K3.1 Pro, ajo 46935028371 (13 869 tokenia, 0,15 $). Raakatulos: ogas3 `katselmoinnit/tn025-heat-kimi-vastaus-2026-12-02.md`.
**Tarkastaja:** Claude. Koodia ei muokattu.

## Tulos
- Kimin testit H-01–H-06: 6/6 läpi. Koko malli-hakemisto: kaikki testit läpi.
- Odotusarvot laskettu itse uudelleen: H-01 40/3 = 13,333 MW; H-02 CHP 50 + LP 50, LP-sähkö 16,667 MW, CHP 10 MW / 100 MW polttoainetta; H-03 sähkö 0 — oikein.
- Oma lisätarkistus, käännetty prioriteetti H-02:ssa: LP 60 MWth → 20 MW, CHP 40 MWth → 8 MW sähköä ja 80 MW polttoainetta, CHP:ltä hylätään 10 MWth — oikein.
- Liukuluku: 0,1 + 0,2 vs kysyntä 0,3 ei tuota negatiivista vajetta.

## Havainnot
1. Sopimus kohtelee kaikkia tarjouksia leikattavina: hylätty lämpö kattaa sekä leikatun (lämpöpumppu) että poisjohdetun (VolagHy, pienydinvoimala). Lämpömoduulin kannalta ero ei muuta tulosta, mutta koordinaattorin pitää tietää, kumpaa hylätty lämpö on, jos poisjohdolla on kustannus tai rajoite (esim. jäähdytysvesi). Avoin kysymys arkkitehdille, ei virhe.
2. `duration_h` validoidaan mutta ei käytetä, kuten sopimus edellyttää.

## Tila
Hyväksyttävissä liitettäväksi. Liittämisestä päättää valvoja.
