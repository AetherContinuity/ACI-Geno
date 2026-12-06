# ACI — järjestelmäkartta 6.12.2026
Tila: osittain tarkastettu arkkitehtuurikuvaus, ei tuotantorajapintojen sertifiointi.
## Vastuut
| Järjestelmä | Vastuu | Näytön tila |
|---|---|---|
| ACI | Tutkimusmenetelmät ja julkaisut | tutkimuskehys |
| [ACI-TIKKA](https://github.com/AetherContinuity/aci-tikka) | Havainnot, kokemushistoria, reflektio, tehtävät | lähdekoodia ja testitiedostoja olemassa; ei tässä katselmuksessa ajettu |
| Haka | Lähteiden välitys | TIKKAn rajattu JSON-RPC-asiakas tarkastettu |
| WEM/HEM | Sähkö- ja vesijärjestelmän havainnot | työnjako TIKKAn arkkitehtuurissa |
| BEM | Biodiversiteetin seuranta | tässä katselmuksessa tarkistamatta |
| OGAS3 | Institutionaaliset tapahtumat | työnjako TIKKAn arkkitehtuurissa |
| ACI-Geno | Fysikaaliset kokeet | S1/S2 toteutettu |
## Identiteetti ja hallinta
TIKKA jatkaa CORVUS-identiteettiä; vanhat tiedostonimet eivät tarkoita erillistä aktiivista agenttia. Katso [perustuslaki](https://github.com/AetherContinuity/aci-tikka/blob/main/governance/CONSTITUTION.md) ja [arkkitehtuuri](https://github.com/AetherContinuity/aci-tikka/blob/main/ARCHITECTURE.md).
Haka-asiakas sallii aci_status, aci_entsoe_price ja aci_weather_hourly; tarkistaa HTTP-tilan ja SHA256:n. Eheys ei todista väitteen totuutta. Käyttöoikeudet ja ihmisen hyväksyntä säilyvät. Ei oletettua automaattista TIKKA–Satama- tai WEM–Satama-rajapintaa.
## Tietosopimus
Kohde, suure, arvo, yksikkö, tietolaji, lähde, valid_at, known_at, retrieved_at, expires_at ja epävarmuus. Havainto, ennuste, simulaatio ja oletus erillään. Vanhentunut tieto ei ole nolla. Ei tulevaisuustietoa päätöshetkeen.
## Satama
Aloita [S2-käsikirjasta](s2/HANDBOOK.md). Tämä kartta sijaitsee S2-työhaarassa, ei vielä koko organisaation hyväksyttynä päädokumenttina. Päivitä toteutuksen muuttuessa; säilytä historialliset dokumentit.
