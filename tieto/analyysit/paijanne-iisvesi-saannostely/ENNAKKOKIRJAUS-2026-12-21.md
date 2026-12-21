# Ennakkokirjaus: Päijänne (säännöstelty) vs Iisvesi (säännöstelemätön)

**Kirjattu:** 21.12.2026 ennen havaintoarvojen hakua (Claude). Asemien tunnisteet ja havaintojaksojen alku- ja loppupäivät on tarkistettu; arvoja ei ole katsottu.
**Linja:** Kymijoki 2050, ideointivaihe. Kysymys: vesivarastot ja säännöstely muuttuvassa ilmastossa (datakartoitus PR #138).
**Tila:** lukittu 21.12.2026 (Marko hyväksyi). Muutokset tämän jälkeen kirjataan poikkeamina, ei muokata tätä tiedostoa.

## Kysymys

Onko Päijänteen säännöstely (alkoi 1964, käytäntö muuttui 2005) muuttanut vedenkorkeuden ja lähtövirtaaman vuodenaikaista rytmiä
eri tavalla kuin samana aikana tapahtunut muutos säännöstelemättömällä Iisvedellä?

Kumpikin järvi kokee saman alueellisen ilmaston (jääsarjojen tulos, PR #137). Ero järvien muutoksessa on **ehdokas** säännöstelyn vaikutukseksi, ei todiste.

## Aineisto (SYKE Hydrologiarajapinta, aci-nve-proxy `/syke`)

| Sarja | Paikka_Id | Jakso | Huomio |
|---|---|---|---|
| Iisvesi, vedenkorkeus (Suonenjoki) | 1966 | 1909→ | |
| Iisveden alapuolinen virtaama: Niinivesi, Nokisenkoski | 1006 + 1005 | 1929–1994, 1994→ | Niiniveden luusua; säännöstelemättömyys tarkistettava ennen tulkintaa |
| Päijänne, vedenkorkeus, Kalkkinen | 2029 + 2030 | 1879–1965, 1941→ | Päällekkäisyys 1941–1965 |
| Päijänne, lähtövirtaama, Kalkkinen | 1032 + 1034 + 1033 | 1911–1963, 1964–1969, 1970→ | |

**Yhdistäminen:** vedenkorkeus 2029 vuoteen 1940, 2030 vuodesta 1941. Päällekkäisjaksolta raportoidaan erotuksen keskiarvo; jos se ylittää 2 cm, asiasta kirjataan poikkeama ennen analyysia.
Virtaamat yhdistetään jaksojen rajoilla sellaisenaan.

## Jaksot

- **A** 1929–1963: molemmat järvet säännöstelemättömiä (vertailutaso).
- **B** 1964–2004: Päijänne säännöstelty, alkuperäinen käytäntö.
- **C** 2005–2025: Päijänne säännöstelty, muuttunut käytäntö.

Vuosi = kalenterivuosi. Vuosi hylätään, jos suureen kuukausista puuttuu yli 10 % päivistä.

## Muuttujat (kullekin järvelle ja vuodelle)

Vedenkorkeus (cm), anomaliana järven oman jakson A keskiarvosta:
1. talvi (joulu–helmikuu) keskiarvo
2. kevät (maalis–toukokuu) keskiarvo
3. kesä (kesä–elokuu) keskiarvo
4. syksy (syys–marraskuu) keskiarvo
5. kevätminimi (maalis–huhtikuun pienin vrk-arvo)
6. vuosiamplitudi (suurin − pienin kuukausikeskiarvo)

Virtaama, suhteena järven oman jakson A keskivirtaamaan:
7. talvi- ja 8. kesäkeskiarvo.

## Testit

1. **Ero järvien välillä:** jokaiselle muuttujalle vuosittainen erotus Päijänne − Iisvesi.
2. **Mann–Whitney (kaksisuuntainen)** erotussarjalle: B vs A ja C vs B. Holmin korjaus 8 muuttujan yli kummassakin vertailussa, α = 0,05.
3. **Pettitt** erotussarjalle koko jaksolla 1929–2025.
4. Kuvailevana (ei päätöstä): Sen + Mann–Kendall (Hamed–Rao) kummallekin järvelle erikseen 1964–2025.

## Päätössäännöt

| Tulos | Tulkinta |
|---|---|
| B vs A merkitsevä (Holm) **ja** Pettittin muutoskohta 1960–1968 (p < 0,05) | Muutos Päijänteellä vuoden 1964 tienoilla, jota Iisvedellä ei ole. Yhteensopiva säännöstelyvaikutuksen kanssa. |
| C vs B merkitsevä (Holm) | Vuoden 2005 tienoilla muutos, joka erottaa järvet. Yhteensopiva käytäntömuutoksen kanssa. |
| B vs A merkitsevä mutta muutoskohta muualla | Ero on, mutta ajoitus ei tue säännöstelyä syynä. Ratkaisematon. |
| Ei merkitsevää eroa | Säännöstelyn vaikutusta ei erotu tällä menetelmällä. Ei tarkoita, ettei vaikutusta ole. |

## Tiedossa olevat rajoitteet

- **Valuma-alueet eroavat.** Päijänteen valuma-alue on paljon suurempi ja sisältää itse säännösteltyjä järviä, joten "säännöstelyvaikutus" sisältää myös yläpuolisen säännöstelyn ja Päijänteen oman viipymän.
- **Päijännetunneli** (vedenotto pääkaupunkiseudulle) on käytössä jakson B aikana. Sen vaikutus lähtövirtaamaan on otettava huomioon ennen tulkintaa.
- **Niiniveden ja Iisveden säännöstelemättömyys** tarkistetaan ennen tulkintaa; jos jompikumpi on säännöstelty, virtaamavertailu kirjataan rajoitetuksi.
- Vuoden 1964 ympäristössä on muitakin muutoksia (esim. maankäyttö, ojitukset). Ajoituksen yhteensopivuus ei ole kausaalisuus.
