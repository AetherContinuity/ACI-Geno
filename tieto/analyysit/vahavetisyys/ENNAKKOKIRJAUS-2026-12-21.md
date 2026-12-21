# Ennakkokirjaus: kesän vähävetisyys, Iisvesi (luonnontila) ja Päijänne (säännöstelty)

**Kirjattu:** 21.12.2026 (Claude). **Tila:** lukittu 21.12.2026 (Marko hyväksyi). Muutokset tämän jälkeen poikkeamina.
**Linja:** Kymijoki 2050, vesivarastot. Jatkoa: `../paijanne-iisvesi-saannostely/` (PR #146), skenaariovertailu SYKE 30/2026 (kesä −11…−15 %, syksy −11…−17 %).

## Mitä on jo nähty ennen kirjausta

Keskustelussa 21.12. katsottiin Iisveden vedenkorkeutta: 2025 oli 20–28 cm alle 1991–2020 keskiarvon kesäkuusta joulukuuhun
(elo–marraskuu 8. alin 117 vuodesta), 2026 elokuu 6. alin, pinta palautui syksyllä. Virtaamia ja Päijänteen sarjoja vähävetisyyden kannalta ei ole katsottu.
Siksi päätössäännöt perustuvat ensisijaisesti virtaamiin.

## Kysymykset

1. Onko luonnontilaisen Iisveden kesän alivirtaama jo laskenut (ilmastosignaali havainnoissa)?
2. Tasaako Päijänteen säännöstely kuivien kesien alivirtaamaa vai kiristääkö se sitä?
3. Monivuotinen kuivuus (kaksi peräkkäistä kuivaa vuotta): miten Päijänne on käyttäytynyt? Kuvaileva.

## Aineisto

Repossa jo olevat sarjat (`../paijanne-iisvesi-saannostely/data/`, haettu 21.12.2026), samat yhdistämissäännöt ja poikkeamat kuin PR #146:ssa.
Ei uusia hakuja.

## Mittarit (vuosittain)

- **Q30min:** pienin 30 vrk liukuva keskivirtaama 1.6.–30.9., osuutena järven oman jakson 1929–1963 keskivirtaamasta.
- **W30min:** pienin 30 vrk liukuva keskivedenkorkeus 1.6.–30.9., anomaliana oman jakson 1929–1963 saman mittarin keskiarvosta (cm).
- **Q30min_2v:** Q30min vuosien Y−1 ja Y keskiarvo.
Vuosi hylätään, jos kesä–syyskuussa puuttuu yli 10 % päivistä.

## Testit ja päätössäännöt (α = 0,05)

1. **Ilmastosignaali:** Sen + Mann–Kendall (Hamed–Rao) Iisveden Q30min:lle 1929–2025.
   Negatiivinen ja merkitsevä → *alivirtaaman lasku on jo havaittavissa luonnontilaisessa järvessä*. Muuten → *ei vielä havaittavissa*.
   W30min raportoidaan samalla menetelmällä, kuvailevana.
2. **Säännöstelyn vaikutus kuivina kesinä:** kuivat kesät = vuodet, joina Iisveden Q30min on oman jaksonsa alimmassa viidenneksessä
   (jakso A 1929–1963 ja jakso B+C 1964–2025 erikseen). Verrataan Päijänteen Q30min:ia näinä vuosina: B+C vs A, Mann–Whitney.
   B+C suurempi → *säännöstely tasaa kuivien kesien alivirtaamaa*; pienempi → *kiristää*; ei merkitsevää → *ratkaisematon*.
   Sama erotussarjalle Päijänne − Iisvesi (Q30min), kaikki vuodet: Mann–Whitney B vs A ja C vs B, Holm kahden mittarin (Q30min, W30min) yli; Pettitt.
3. **Monivuotinen kuivuus:** Iisveden Q30min_2v alimman kymmenyksen jaksot listataan ja niiden Päijänteen Q30min ja W30min raportoidaan. Ei testiä (tapauksia vähän).

## Rajoitteet tiedossa

- Päijänteen valuma-alue on suuri ja hidas; sen alivirtaama reagoi kuivuuteen viiveellä, mikä ei ole säännöstelyä.
- Päijännetunnelin vedenotto sisältyy Kalkkisten virtaamaan B- ja C-jaksoilla.
- Kuivien kesien määritelmä (alin viidennes) on valinta; herkkyytenä raportoidaan alin kolmannes.
