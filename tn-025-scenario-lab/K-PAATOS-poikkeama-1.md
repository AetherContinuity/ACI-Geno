# K-PÄÄTÖS — poikkeama 1

**7.12.2026** · kirjattu ennakkokirjauksen (#50) lukitsemisen jälkeen ja ennen yhtään ajoa · koskee [K-PAATOS-ennakkokirjaus-v0.1.md](K-PAATOS-ennakkokirjaus-v0.1.md)

Lukittuja hypoteeseja H1–H4 ja niiden kumoamisehtoja ei muuteta. Poikkeama lisää yhden strategian ja yhden tilamuuttujan. Tulokset raportoidaan sekä alkuperäisellä strategiajoukolla (P1–P6) että poikkeaman mukaisella (P1–P6 + P4b), jotta lisäyksen vaikutus näkyy.

## 1. Uusi strategia P4b

| ID | Strategia | Omistajan pääoma |
|---|---|---|
| P4b | Satama ilman omaa elektrolyysiä ja metanointia: metanoli ostetaan VolagHylta Sorsasalosta, Haapaniemessä normaalipaineinen metanolivarasto ja metanolikäyttöiset moottorit. HP2 poistuu. | varasto ja moottorit |

**Peruste.** VolagHyn prosessissa metanoli on välituote (elektrolyysi → CO₂-talteenotto → metanolikierto → MTJ-synteesi; VolagHyn YVA-esittely 11.3.2026). Metanoli varastoidaan ilman nesteytystä ja kiehumishäviötä, mikä poistaa P4:n varastoaukon. Haapaniemessä HP2:lta vapautuva verkkoliittymä ja kaukolämpöliitäntä palvelevat moottoreita.

**Ehdot.** P4b on käytettävissä vain tiloissa, joissa VolagHy toteutuu. Metanolin hinta on lentopolttoaineen vaihtoehtoiskustannus, ei VolagHyn tuotantokustannus, ja se on skenaariomuuttuja (`?` rekisterissä, raportoidaan tasapainopisteenä: metanolin hinta, jolla P4b on yhtä hyvä kuin P6). Toimituksen keskeytymisriski on P4b:n ja VolagHyn yhteinen, ei riippumaton.

**Keskittymä.** Tiloissa, joissa sekä SMR (Sorsasalo) että VolagHy toteutuvat, raportoidaan erikseen se osuus kaupungin lämmöstä, joka kulkee Sorsasalon–Haapaniemen järvenpohjakäytävän kautta. Tämä on havainto, ei hypoteesi.

## 2. Uusi tilamuuttuja: CO₂-lähde (P4)

| Tila | Määrä | Ehto |
|---|---|---|
| Haapaniemen savukaasut | rekisterin polttoainetehosta ja päästökertoimesta | vain jos strategiassa on polttoon perustuvaa tuotantoa käynnissä samalla tunnilla tai varastoitavissa |
| Biokaasun jalostuksen CO₂ (Gasum Kuopio) | rekisteri | sopimus oletetaan; kapasiteetti ei ole toteutunut tuotanto |
| Kiuruvesi | rekisteri | kilpailtu: laitos on Suomen Lantakaasun (Valio ja St1 Biokraft), ja talteenotto on suunnattu e-polttoaineisiin; ajetaan vain herkkyytenä, ei perustilana |
| Ei lähdettä | 0 | P4:n PtX-osa ei käy |

CO₂:n saatavuus lasketaan tunneittain strategian oman tuotantorakenteen mukaan. Erityisesti: jos SMR korvaa polton (P2/P3 yhdistettynä Satamaan), Haapaniemen savukaasulähde poistuu.

**Havainto, joka raportoidaan:** P4:n vuotuinen CO₂-tarve suhteessa kunkin lähteen määrään, ja niiden tilojen osuus, joissa P4:n PtX-osa ei saa CO₂:ta.

## 3. P6:n polttoaine

Kiuruveden päälaitos nesteyttää biokaasun (rekisteri `lantakaasu_kiuruvesi_biogas_mwh`). Bio-LNG on P6:n mahdollinen polttoaine ostosopimuksella, mikä raportoidaan P6:n uusiutuvana varianttina fossiilisen LNG:n rinnalla. Saatavuus ja hinta ovat St1:n myyntisopimuksen takana.

## 4. Rekisterin lisäykset

`parametrit/rekisteri-v0.1.json`: `kiuruvesi_co2_t_per_y`, `gasum_kuopio_biomethane_mwh`, `biogas_co2_t_per_mwh_ch4`, `wood_co2_t_per_mwh_fuel`, `methanol_price_eur_mwh`, `methanol_storage_capex_eur` ja `lantakaasu_kiuruvesi_biogas_mwh`. Luokat ja lähteet tiedostossa.
