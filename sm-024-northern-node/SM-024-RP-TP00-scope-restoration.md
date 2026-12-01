# Aether Continuity Institute

Work Package · SM-024-RP / TP 0 · Asema- ja laajuusmuistutus

| | | |
|---|---|---|
| Status | Scope note, working version 0.1 | |
| Language | FI | |
| Date | 2026-12-01 | |
| Parent | SM-024-RP (Published Working Draft v0.2) | |
| Relates to | WP-020; CN-030; SM-024 (Working Draft v0.4); SM-024-RP-TP13 (kaikki paperit); SM-024-RP-TP13-OM10E | |

# TP 0 — Asemakorjaus: TP 1.3 ja OM-10 ovat ohjelman komponentteja, ei keskuksia

## § 1 Lähtökohta (palautettu)

Alkuperäinen tutkimusasetelma (26.11.2026 keskustelu):

| Kokonaisuus | Tehtävä |
| --- | --- |
| WP-020 | Integraatiohypoteesi: miten eri järjestelmät ja toimijat muodostavat toimivan kokonaisuuden |
| CN-030 | Tekninen toteutuspolku ja pohjoisen infrastruktuurin konkreettiset mahdollisuudet |
| SM-024 | Järjestelmätason synteesi: mitä tapahtuu, kun kuljetusreitit, energia, omistus ja kaupallinen toiminta kohtaavat |

Varsinainen tutkimuskysymys:

> Onko Perämerellä ja pohjoisessa Suomessa muodostumassa taloudellisesti toimiva, useita kuljetusreittejä hyödyntävä ja häiriöitä kestävä logistis-energeettinen järjestelmä?

Suhteiden tarkennus (tämä § 1 korjaa mahdolliset liian läheiset riippuvuusmerkinnät):

* SM-024:n suhde WP-020:n Finding 3:een on **rajaava** (`qualifies`), ei riippuvuussuhde (`depends_on`).
* CN-030 on **itsenäinen, samansuuntaisesti liittyvä** havainto; sitä ei sulauteta SM-024:n väitteeksi.

## § 2 Miksi korjaus tehtiin

Maerskin Haparanta–Göteborg-yhteys (11/2026) oli **heräte**, ei tutkimuksen kohde. Se tarjosi konkreettisen rajapinnan (fyysinen infrastruktuurin käyttö, kaupallisen palvelun synty, raideleveys- ja terminaaliyhteensopivuus, kansainvälisen operaattorin rooli, paikallisen infrastruktuurin kytkös laajempaan verkostoon), josta kasvoi TP 1.3 ja OM-10.

TP 1.3 ei ole harhapolku, mutta sen painopiste on liukunut yhteisen infrastruktuurin **haavoittuvuuteen**, kun alkuperäinen synteesi edellytti kokonaisuuden **muodostumista ja toimintakykyä**. Tämä muistutus palauttaa painopisteen ilman, että mitään olemassa olevaa työtä poistetaan tai kumotaan.

## § 3 Laajennettu tutkimusohjelma (SM-024-RP)

* **TP 1.3**: verkon rakenne ja kapasiteetti (valmis: P1–P4, CASE-01, P3-REF)
* **OM-10**: yhteiset riippuvuudet ja korvauskyky (OM-10E mittarina, ei keskuksena)
* **TP 2.x: kaupallinen toiminta ja omistusrakenteet** (avaamaton)
* **TP 3.x: energia- ja materiaalivirrat** (avaamaton)
* **TP 4.x: toimijoiden välinen koordinointi** (avaamaton)

Tietorakenteen periaate (27.11.2026 keskustelu): julkaisut, tilastot, rekisterit ja havainnot ovat olioita; niiden väliset viittaukset, riippuvuudet, ristiriidat ja ajalliset yhteydet ovat synapseja; proxy-havainnot hakevat lisädataa; uusi data voi muodostaa uusia olioita ja muuttaa yhteyksiä. SM-024-RP kasvattaa ja testaa tätä rakennetta; TP 1.3 on yksi sen mittauskomponenteista.

## § 4 Falsifiointikriteerit (integraatiohypoteesi)

Maersk-yhteyttä (ja laajemmin pohjoista kokonaisuutta) koskeva integraatiohypoteesi tukeeutuu, jos havaitaan kaikkia seuraavia:

1. Yhteys toimii kaupallisesti ja **laajenee** (uudet lähdemääräykset, volyymit, mukana toinenkin operaattori).
2. Yhteys saa **riippumattomia käyttäjiä** (ei vain yhden operaattorin ja yhden terminaalin varassa; testi: P2:n näyttömatriisin "vähintään kaksi käyttäjää" ja "vapaan vaihtoehtokapasiteetin näyttö" -sarakkeet).
3. Yhteys säilyttää toimintakykynsä **eri häiriötilanteissa** (testi: OM-10E, EIC-free > 0 useimmilla häiriöluokista; kriittinen kynnys EIC-free = 0 raja hypoteesin soveltamisalaa).

Jos kriteeri 3 epäonnistuu talvihäiriöluokassa ja kriteerit 1–2 eivät toteudu, havainto rajaa WP-020:n Finding 3:n soveltamisalaa pohjoiseen: kyse on yksittäisestä kaupallisesta yhteydestä, jonka toimintakyky riippuu muualle sijoitetuista resursseista, infrastruktuurista ja päätöksenteosta.

## § 5 Vaikutus olemassa oleviin papereihin

* TP 1.3:n paperit säilyvät sellaisinaan; niiden tulkinta-asema muuttuu "komponentiksi" (§ 3).
* OM-10E säilyttää määritelmänsä; sen § 5 -kynnys liitetään nyt TP 0:n falsifiointikriteereihin.
* SM-024 emomuistioon ei tuoda mitään tästä ilman § 4:n kriteerien täyttymistä tai selkeää rajauspäätöstä.
* Clauden (PR #11) ja muiden jäsenten jatkotyölle: uudet paperit suositteltaan sijoitettaviksi TP 2.x–4.x -linjoille, ei lisäpaineeksi TP 1.3:lle.

*Merkinnät: [M]/[L]/[A]/[—] SM-024-RP:n käytännön mukaisesti. Tämä on asema- ja laajuusmuistutus, ei uusi empiirinen tulos; se ei muuta SM-024:n emomuistion todetuiksi johtopäätöksiksi.*