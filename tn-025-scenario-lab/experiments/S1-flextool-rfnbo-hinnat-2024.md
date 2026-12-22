# PtX: liikenteen RFNBO-arvo ja veroluokat, Kuopio 2024 (22.12.2026)

Actions-ajot 51079639081 ja 51081615625 (`tn025-flextool`), tulokset `S1-flextool-rfnbo-2024-result.json` ja
`S1-flextool-rfnbo-hinnat-2024-result.json`. PtX 20 MWe, varasto 0,8 GWh, ei SMR:ää.

## Hinnat

- **Oma käyttö 70,5 €/MWh:** maakaasu 2024 + päästöoikeus (rekisteri).
- **Liikenne Suomessa 255 €/MWh:** jakelijan vaihtoehto RFNBO-metaanille on maksaa vähimmäisosuusvelvoitteen
  seuraamusmaksu 0,055 €/MJ = 198 €/MWh (laki 446/2007, 11 § 1 mom 3 k, muutos 841/2024, sovelletaan 2028 alkaen).
  Arvo = korvattava maakaasu 57,44 + 198. Tämä on katto, ei toteutunut kauppahinta.
- **Liikenne 450 €/MWh [H]:** jos jakelu-, lisä- ja vähimmäisosuusvelvoitteen maksut (0,04 + 0,03 + 0,055 €/MJ)
  kertyvät samasta vajeesta. Lain tekstistä tämä ei selvinnyt. Katselmointi 22.12.2026 (Gemini, B2): luvusta puuttuu
  korvattavan maakaasun hinta, johdonmukainen arvo olisi noin 507 €/MWh. Raportti ei käytä 450:tä; ajoa ei toisteta.
- **Markkinahavainnot (ei mallissa):** Saksassa liikenteeseen myytävän biometaanin hinta kaasuun yhdistettynä ylitti
  200 €/MWh lokakuussa 2026 (Quantum). Ren-Gasin (osapuoli) arvio Saksan RFNBO-arvosta on yli 600 €/MWh vuoteen 2030.
  P2X Solutionsin Harjavallan 20 MW:n e-metaani myydään 10 vuoden sopimuksella Saksan raskaaseen liikenteeseen; hinta
  ei ole julkinen.

## Käyttökate perustapaukseen verrattuna (M€/v)

| CH4-arvo | Veroluokka II | Veroluokka I | Käyttötunnit (II / I) |
|---|---|---|---|
| 70,5 (oma käyttö) | 1,99 | – | 4 730 / – |
| 140 | 6,10 | 3,38 | 6 720 / 5 680 |
| 200 | 10,49 | 7,26 | 7 660 / 7 030 |
| 255 (Suomen seuraamusmaksu) | 14,89 | 11,40 | 8 110 / 7 810 |
| 450 [H] | 31,55 | 27,78 | 8 620 / 8 570 |

Investoinnin annuiteetti 3,4–4,9 M€/v (elektrolyysi ja metanointi). Kannattavuusraja ennen O&M:ää ja ilman
talteenottoa: noin 96–121 €/MWh (luokka II), noin 140–164 €/MWh (luokka I).

**Talteenotto (lisätty 22.12.2026).** PtX tarvitsee 13–16 kt CO2/v (CH4 68–82 GWh ≈ 4 900–5 900 t × 44/16).
Rekisterin `co2_capture_capex_eur` 18–43 M€ koskee 10 kt/v laitosta [H], joten se on alaraja. Annuiteetti 1,4–3,5 M€/v
(20 v, 5 %), yhteensä 4,8–8,4 M€/v. Kannattavuusraja talteenoton kanssa: noin 120–171 €/MWh (luokka II) ja noin
162–215 €/MWh (luokka I). Suomen seuraamusmaksuun perustuva katto 255 €/MWh ylittää molemmat; Saksan
biometaanin noin 200 €/MWh riittää luokassa II, luokassa I vain rajan alapäässä.

## Suhde alkuperäiseen käyttötapaukseen

E-metaani oli alun perin tarkoitettu omaan käyttöön moottorivoimalassa varmuuden vuoksi (K-PÄÄTÖS P7, Light 1). Se on
analysoitu `K-PAATOS-tulokset-p8.md`:ssä: rajoite on metaanin määrä, ei hinta, ja varmuuden hinta ostokaasuun nähden
on noin 0–2 M€/v 60 %:n avustuksella ja 1,5–4,7 M€/v ilman. Tämä koe ei muuta sitä. Liikennemyynti on rinnalla
tarkasteltu vaihtoehto: sama laitos voisi myydä RFNBO-metaania normaalioloissa ja rahoittaa sillä varmuuden, mutta
myynti ja moottorien varmuusvarasto kilpailevat samasta metaanista, ja myynti vaatii nesteytyksen (Kuopio ei ole
kaasun siirtoverkossa, K-PAATOS-poikkeama-10).

## Havainnot

1. Suomen RFNBO-seuraamusmaksun antama arvo (255 €/MWh) ylittää kannattavuusrajan selvästi molemmissa veroluokissa:
   käyttökate 11–15 M€/v vs. annuiteetti 3,4–4,9 M€/v. Ero riittää kattamaan myös käyttö- ja kunnossapitokulut, joita
   mallissa ei ole.
2. Kannattavuus ei siis ratkea veroluokassa vaan siinä, saako tuote RFNBO-statuksen ja myydäänkö se liikenteeseen.
   Omassa käytössä PtX ei kannata.
3. 255 €/MWh on katto. Kun RFNBO-tarjonta kasvaa, hinta painuu alle katon; Saksan biometaanin noin 200 €/MWh on
   lähin markkinahavainto. Senkin hinnalla käyttökate (7–10 M€/v) ylittää annuiteetin.
4. Käyttötunnit ovat ylärajoja: RFNBO vaatii uusiutuvan sähkön ostosopimuksen ja ajallisen vastaavuuden, jota malli
   ei rajoita.

## Rajat

Yksi vuosi (2024 hinnat; velvoite alkaa 2028), täydellinen ennakkotieto, PtX-koko kiinteä, ei O&M:ää, pinon vaihtoa,
sertifiointikuluja eikä nesteytystä/kuljetusta liikenteeseen; talteenoton kustannus vain annuiteettina rajoissa, ei ajossa.
