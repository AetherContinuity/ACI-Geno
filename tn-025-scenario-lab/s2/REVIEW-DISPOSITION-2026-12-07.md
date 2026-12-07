# SYSTEM-REPORT v0.4 / protocol v0.2 — katselmoinnin käsittely
7.12.2026 | Kuopio
Katselmoijan palaute käyttäjän välittämänä; ei riippumaton toistokoe. Säilytetään K00–K06 järjestys.
## Ennen K01
1. Tuntitalous: kustannukset ja tulot erikseen, null-propagaatio molemmille, tunnettu osasumma, varantoarvo ja vaihtoehtoiskustannus. Tunti -> vuosi aggregointi ilman puuttuvien arvojen nollaamista.
2. Analyyttiset yhden tunnin, laitteen ja varaston testit sekä aiemman tuloksen regressio; nämä ovat eri testityyppejä.
3. Pysyvä tuntiarkisto: varmennettu kirjoitus ja takaisinluku, hash, käyttöoikeudet ja aineistolisenssi. Ei oletettua R2/LFS-valmiutta eikä maksullista kapasiteettia ilman hyväksyntää.
4. A kiinteä sääntö vs B hetkellinen nettokustannus samasta tilasta; C kausaalinen 24 h ennakointi seuraavana vertailuna. K01:n 72 h sisältää 24 h hintaan 5, 24 h hintaan 200 ja 24 h hintaan 10 EUR/MWh. Rakennetaan lämpökilpailu ja varastorajoite. Hypoteesi: toteuttamiskelpoisten vaihtoehtojen nettokustannusjärjestyksen kääntyminen voi vaihtaa B:n valintaa. Hylkäys: ennalta rakennettu tiukka kustannusero ei muuta valintaa, tai taseet/rajoitteet rikkoutuvat. Luonnollinen identtisyys ei itsessään ole virhe. Täydellinen tieto vain erikseen nimetty vertailu, ei automaattinen optimiraja.
## Myöhemmät portit
K03: vuosikassavirta -> investointi-NPV, viides sopimuspolku, sama palvelu, rahoitus ja omistajariski. 60 vuoden reaalinen horisontti, 30 ja 40 vuoden herkkyydet. 750 EUR/kW on kalibroimaton tutkimusoletus. K05: jäännösvajeen mekanismi, useat häiriöt ja kestot, ei saariverkkoväitettä. K06: varautumisen kustannus ja maksaja; tapahtumatodennäköisyys vain perustellulla näytöllä tai herkkyytenä.
## Tulkinnat
K00 85.36 EUR/MWh = ostosähkökustannuksen lisäys / CH4-loppuvaranto, ei tuotantokustannus. 50.2 % sähköhyötysuhteella noin 170 EUR/MWh sähköä ennen muita kustannuksia ja hyötyjä. Verkostopuskurin kustannuksen mekanismeja testataan erikseen: ajoitus, häviöt, CHP-syrjäytyminen. Analyyttiset testit eivät yksin osoita koko mallin regressiota.
Raportin ja protokollan versiot ovat erillisiä dokumenttikohtaisia kehityssarjoja. Katselmointi ei muuta aktiivisia parametreja eikä käynnistä K01:tä. Toteutuksen portit ovat avoinna.
