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


---

# Modulaarinen toteutus (TN-025 Modular Core)

S1 v0.2:n tiedostot ja tulokset säilytetään vertailupohjana. Modulaariset toteutukset tehdään erillisissä moduuleissa; samaa moduulia ei rakenneta kahdesti.

## Kierros 1 — arkkitehdin määrittelyt

- [Yhteinen rajapintasopimus](../INTERFACE-CONTRACT.md)
- [DeepSeek: kysyntämoduulin sopimus ja testit](demand/CONTRACT.md)
- [Kimi: lämpömoduulin sopimus ja testit](heat/CONTRACT.md)

## Moduulien vastuut

| Moduuli | Rakentaja | Tehtävä |
|---|---|---|
| kysyntä | DeepSeek | Kaukolämmön ja Kuopion nykyisen sähkökuorman lämpötilapohjaiset tuntiprofiilit |
| lämpö | Kimi | Lämpölähteiden tuntikohtainen dispatch, hylätty lämpö ja toteutunut lämpöpumppujen sähkönkulutus |

Kysyntämoduuli ei kutsu lämpömoduulia. Lämpömoduuli käyttää kysyntämoduulin palauttamaa lämpökysyntää ydintyyppien kautta. Moduulit eivät saa toteuttaa toistensa laskentaa.

## Testausmenettely

Rakentaja toimittaa moduulin ja omat testinsä. Tarkastaja tallentaa ensin rakentajan raakavastauksen muuttamattomana, ajaa testit ja laskee käsin määritellyt vertailutapaukset uudelleen. Testien läpäisy ei ole epäluottamuslause vaan rajapinnan hyväksymisehto.

Tässä vaiheessa sopimukset on määritelty; moduulien toteutuksia tai testiajoja ei vielä väitetä tehdyiksi.
