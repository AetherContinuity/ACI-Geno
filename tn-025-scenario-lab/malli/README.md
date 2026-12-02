# S1-tuntitasemalli (v0.2)

**Rakentaja:** Kimi K3.1 Pro, kaksi kierrosta ogas3:n katselmointi-workflown kautta.
**Liaison ja tarkistus:** Claude-istunto. Koodi on Kimin raakatulos sellaisenaan.

- Pyynnöt, raakavastaukset ja käsittelyt: ogas3 `katselmoinnit/tn025-s1-malli-*` (PR #123).
- Testit: `python3 -m unittest test_s1_tase` (10 testiä, joista 3 käsin laskettua tuntia).
- Ajo: `python3 s1_tase.py sarja.csv --skenaario S0|S1a|S1b|S1c [--saarto]`
  CSV: `aika_utc, lampotila_c, hinta_eur_mwh`, tunti- tai 15 min resoluutio, koko vuosi.

## Tunnetut rajat (käsittely v0.2)
1. Datakeskuksen lämpöpumput ja pienydinvoimala eivät leikkaudu kysynnän mukaan; hylätty lämpö voi kuluttaa sähköä. Korjataan v0.3:ssa.
2. Ajettu vain synteettisellä säällä. Tulokset eivät ole TN-025:n lukuja ennen ajoa Kuopion toteutuneella säällä ja ENTSO-E-hinnoilla.
3. Parametrien luokat (O/S/A/H) ovat `Parametrit`-luokan docstringissä; syötteet vastaavat tiedostoa `../S1-syotteet.md`.
