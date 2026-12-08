# K-PÄÄTÖS — poikkeama 10: Satama hankeyhtiönä

**8.12.2026** · kirjattu ennen ajoa · lukitaan yhdistämällä · jatkaa poikkeamia [8](K-PAATOS-poikkeama-8.md) ja [9](K-PAATOS-poikkeama-9.md)

Hypoteeseja H1–H4 ja lukittuja tuloksia ei muuteta. Herkkyysajo, raportoidaan erikseen.

## 1. Kysymys

Poikkeamien 8–9 mukaan Kuopion Energian oma Light 1 on ostokaasuratkaisua (P6c) kalliimpi, koska tuotettua metaania on vähän eikä sitä voi myydä. Tampereella sama ketju toteutuu hankeyhtiönä: Nordic Ren-Gas omistaa elektrolyysin ja metanoinnin, paikallinen energiayhtiö toimittaa CO₂:n ja ostaa lämmön, ja kaasu myydään liikenteeseen (investointipäätös 20.11.2026). Mitä sama rakenne maksaisi Kuopion Energialle?

## 2. Strategia P10

- **Kuopion Energian yksiköt ja pääoma** ovat samat kuin P6c:ssä: HP3, hakekattila, moottorit ja varasto. Elektrolyysi, metanointi ja talteenotto kuuluvat hankeyhtiölle, eivätkä ne ole Kuopion Energian pääomaa tai kuluja.
- **Hankeyhtiön lämpö** on pakkotuotantoa hankeyhtiön ajotunteina, ja Kuopion Energia ostaa sen hinnalla h. Lämmön määrä ja matalan lämpötilan rajoitus lasketaan kuten v0.4:n PtX:llä (`methanation_heat_per_el`, `ely_low_grade_heat_per_el`, `lowgrade_fraction`). Lämpö, jota verkko ei ota vastaan, raportoidaan hylättynä.
- **Hankeyhtiön ajotunnit:** vuoden halvimmat q % tunneista. Hankeyhtiö ajaa omalla taloudellaan, ei Kuopion Energian tarpeen mukaan.
- **Moottorien kaasu** ostetaan hankeyhtiöltä hinnalla g. Toimituslisää ja päästöoikeutta ei ole, kaasuvero pysyy.
- **Kaikki muu** kuten v0.4:n ajojärjestyksessä (`simulate`). Lämmön ja kaasun sopimushintoja ei ole julkisesti saatavilla, joten h ja g ovat skenaariomuuttujia (luokka H).

## 3. Ruudukko

- Hankeyhtiön elektrolyysi 20 ja 50 MW (Tampere 50 MW), metanointi 50 kg/h per MW.
- Ajotunnit q 40 ja 60 %.
- Lämmön hinta h 5, 15 ja 25 €/MWh (sama väli kuin VolagHyn lämmöllä, poikkeama 5).
- Kaasun hinta g: fossiilisen LNG:n hinta päästöoikeuksineen kyseisessä vuodessa ja kulmassa × 1,0 tai × 1,5. Kerroin 1,5 kuvaa liikenteen RFNBO-markkinan vaihtoehtoista arvoa ilman lähdettä.
- Moottorit 1 kpl ja 5 GWh tai 3 kpl ja 15 GWh. P6c samalla kokoonpanolla.
- Vuodet 2024 ja 2025, kulmat low ja high, biogeeninen ETS 0/1.

## 4. Raportointi

- P10 ja P6c sekä ero (M€/v) P6c:hen ja parhaaseen polttavaan vaihtoehtoon (P0, P1c tai P6c).
- Lämmön hinta, jolla P10 = P6c, interpoloituna h:n yli.
- Hankeyhtiön toimittama ja hylätty lämpö, moottorien kaasu, öljylämpö ja vaje.

## 5. Rajaukset

Hankeyhtiön kannattavuutta ei arvioida. Kuopio ei ole kaasun siirtoverkossa, joten myynti vaatii nesteytyksen, jonka kustannus jää hankeyhtiölle eikä näy tässä. Hankeyhtiön ajotunnit ovat yksinkertainen hintakynnys. Varaston tasetta ei seurata tässä ajossa: moottorit ostavat kaasua hankeyhtiöltä tarpeen mukaan, kuten P6c:ssä LNG:tä. Testiajo (200 h) tarkisti vain toimivuuden.
