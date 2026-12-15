# Tarkastus: kokoava synteesi ja jatkot 16–17 (asuntokannan tase)

**Tarkastaja:** Claude, 15.12.2026. Kohde: `RESEARCH-SYNTHESIS-MARI-WEM-KUOPIO-2026-12-15-CHATGPT.md` (832ce7e) ja jatkot 16–17.
Kohteita ei muutettu. Menettely: `YHTEISTYO-MARKO-CHATGPT-CLAUDE.md`. Laskettu uudelleen itsenäisesti samasta raakadatasta
(`tieto/analyysit/pohjois-savo-asunnot/syote.json`, `syote-passiivi.json`, luokitusavain), json-stat2 koodi-indekseillä.

## Jatko 16: uudistuotanto ja asuntokunnat 2006–2024 — pitää

| Luku | ChatGPT | Claude |
|---|---|---|
| MK11 valmistuneet asunnot 2006–2024 (156f, vaihe 3) | 25 227 | 25 227 |
| MK11 asuntokuntien nettolisäys 2005→2024 (15gq) | 11 880 | 11 880 |
| MK11 erotus / suhde | 13 347 / 2,1235 | 13 347 / 2,1235 |
| Koko maa valmistuneet / nettolisäys | 650 968 / 431 461 | 650 968 / 431 461 |
| Koko maa erotus / suhde | 219 507 / 1,5088 | 219 507 / 1,5088 |
| Valmistuneet > asuntokuntien muutos joka vuosi (MK11 ja koko maa) | kyllä | kyllä |

## Jatko 17: asuntokannan tase 2017→2024 — pitää

Kannat (006 vuosi 2017, kaikki talotyypit S, rakennusvuosi S; 116f vuosi 2024, SSS/SSS), Pohjois-Savo = luokitusavaimen
19 kunnan summa. Kaikki taulukon 36 lukua (Suomi, Pohjois-Savo, Kuopio, Rautavaara, Tuusniemi, Siilinjärvi × kanta, vakinaisesti
asuttu, ei vakinaisesti asuttu, 2017 ja 2024) täsmäävät.

Tase N = ΔH + Δ(S−H) + (N − ΔS), N = valmistuneet 2018–2024:

| | N | ΔH | Δ(S−H) | N − ΔS | osuudet |
|---|---:|---:|---:|---:|---|
| MK11 | 10 154 | 4 922 | 2 879 | 2 353 | 48,47 / 28,35 / 23,17 % |
| Koko maa | 273 609 | 180 884 | 64 610 | 28 115 | 66,11 / 23,61 / 10,28 % |

Kaikki täsmäävät; summat sulkeutuvat. Kuopion vakinaisesti asuttujen kasvu 6 673 ja muun MK11:n −1 751 pitävät.
115a:n asuntokunnat = vakinaisesti asutut asunnot 2017 ja 2024 (MK11 ja koko maa), kuten jatko 17 sanoo.

## Varaukset (eivät virheitä; kirjattava käytön yhteydessä)

1. **Kaksi lähdettä, kaksi rekisteriperustaa.** Valmistuneet (156f) tulevat rakennuslupien ja valmistumisilmoitusten tilastosta,
   kannat (006, 116f) rakennus- ja huoneistorekisteristä. Jäännös N − ΔS sisältää siksi myös tilastojen välisen eron,
   käyttötarkoituksen muutokset ja rekisterikorjaukset, ei vain poistumaa. Jatko 17 sanoo tämän (jäännös ≠ purku).
2. **Aluejako.** 006 on 1.1.2018 jaossa, 116f 1.1.2025, 156f/15gq 1.1.2026. Pohjois-Savon 19 kuntaa ovat samat koodeina
   kaikissa; Joroinen kuului 2017 Etelä-Savoon, mutta summa on tehty kuntakoodeista 2026 avaimella, joten MK11 on kiinteä
   kuntajoukko molempina vuosina. Pohjois-Savon kunnissa ei ole kuntaliitoksia 2017–2024.
3. **Vuosi 2024 uudistuotannossa on poikkeuksellisen matala** (MK11 714, koko maa 21 538) rakentamisen notkahduksen vuoksi;
   luku on taulun nykyinen arvo, ei puuttuva tieto.

## Synteesin muut rivit

| Väite | Tila |
|---|---|
| Fyysinen kestävyys: säätöteho, siirto ja pitkäkestoinen energia ovat eri asioita | pitää; tukee RAJASIIRROT § 6.2–6.3 (kestotuonti 144 h 2 452 MW, mFRR-tarjonta −29 % kalliina tunteina) |
| Institutionaalinen: pitkäkestoisen jouston tarve julkisesti 2023 | pitää (Fingrid 9.6.2023, tarkistettu 15.12.2026) |
| Korjaavien ratkaisujen aikataulu osin avoin | pitää (TEM039/TEM072 Hankeikkunasta; FID-kapasiteetti noin 85 MW, `tieto/INVESTOINNIT.md`) |
| Pitkät sähkösopimukset eivät lisää fyysistä toimitusvarmuutta | tarkistamatta (jatkoja 7–12 ei katselmoitu) |
| Kotitalouksien investointikyky vaihtelee | tarkistamatta (jatkoja 7–13 ei katselmoitu) |
| Pohjois-Savo: vakinaisen asumisen keskittyminen ja muun kannan kasvu | pitää aineiston osalta (Kuopio +6 673, muu MK11 −1 751; ei vakinaisesti asuttu +2 879) |

Yhdistävä hypoteesi (muutosnopeus ylittää korjaus- ja sopeutumisnopeuden) on synteesissä merkitty osoittamattomaksi; merkintä on
oikea. Mallien yksimielisyys tässä tarkastuksessa koskee aritmetiikkaa, ei hypoteesia (sääntö 4).
