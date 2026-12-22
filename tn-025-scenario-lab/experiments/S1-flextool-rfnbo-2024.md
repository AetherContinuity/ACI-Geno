# FlexTool: PtX:n kaksi arvoa ja veroluokka, Kuopio 2024 (22.12.2026)

Actions-ajo 51079639081 (`tn025-flextool`, haara tn025-rfnbo), tulos `S1-flextool-rfnbo-2024-result.json`. Rakenne kuten
`S1-flextool-smr-ptx-2024.md` (PtX 20 MWe, varasto 0,8 GWh). Säädösperusta: säädösrekisterin `rfnbo_sahkon_alkupera`,
`rfnbo_ets_nollaus`, `jakeluvelvoite_rfnbo`, `sahkovero_elektrolyysi`.

**Kaksi arvoa e-metaanille.**
- Oma käyttö: korvaa maakaasun päästöoikeuksineen, 57,44 + 64,8 × 0,2016 = 70,5 €/MWh (rekisteri, 2024). Edellyttää
  RFNBO-statusta, jotta päästökauppa nollaa sen.
- Liikenne: RFNBO-metaani jakeluvelvoitteen vähimmäisosuuteen (1,5 pp 2028–2029, 4,0 pp 2030–); markkinahinta avoin [?],
  herkkyys 140 ja 200 €/MWh.

## Tulokset (käyttökate perustapaukseen verrattuna, M€/v)

| Tapaus | Käyttökate | PtX-tunnit | CH4 GWh |
|---|---|---|---|
| Oma käyttö 70,5 €/MWh, veroluokka II | 1,99 | 4 730 | 48 |
| Oma käyttö + SMR 95 MW | 1,81 | 4 590 | 46 |
| Liikenne 140 €/MWh, veroluokka II | 6,10 | 6 720 | 68 |
| Liikenne 140 €/MWh, veroluokka I | 3,38 | 5 680 | 57 |
| Liikenne 200 €/MWh, veroluokka II | 10,49 | 7 660 | 77 |
| Liikenne 200 €/MWh, veroluokka I | 7,26 | 7 030 | 71 |

Investoinnin annuiteetti 3,4–4,9 M€/v (rekisteri; 20 v, 5 %).

## Havainnot

1. Omassa käytössä PtX ei kata investointia (käyttökate 2,0 M€/v vs. annuiteetti 3,4–4,9 M€/v). Sama tulos kuin
   K-PÄÄTÖKSESSÄ (p8).
2. Kannattavuus edellyttää myyntiä liikenteeseen RFNBO-polttoaineena: kannattavuusraja on noin 96–121 €/MWh
   veroluokassa II ja noin 140–164 €/MWh veroluokassa I. Veroluokka siirtää rajaa noin 40 €/MWh.
3. Tuntimäärät ovat ylärajoja: ajo valitaan spot-hinnalla, mutta RFNBO-sähkön alkuperä vaatii Suomessa uusiutuvan
   sähkön ostosopimuksen ja ajallisen vastaavuuden (uusiutuvan osuus 57 % < 90 %). PPA-rajoitetta ei ole mallissa.
4. Elektrolyysin veroluokka riippuu luokittelusta: vety on TOL 20.11 (teollisuus, luokka II), kaasunjakeluun tuotettu
   kaasu TOL 35.21 (luokka I) [H]. Luokittelu kannattaa varmistaa ennen kuin kannattavuusrajaa käytetään.

## Rajat

Kuten edellisissä FlexTool-ajoissa: yksi vuosi, täydellinen ennakkotieto, PtX-koko kiinteä, ei O&M:ää eikä pinon vaihtoa,
ei CO2:n hintaa eikä vetyvarastoa.
