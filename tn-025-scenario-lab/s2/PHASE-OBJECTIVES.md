# TN-025 Satama S2 — kehitysvaiheen tavoitteet
6.12.2026 | v0.1 | Kuopio

## Päätavoite
Kumulatiivisesti oppiva energiajärjestelmien tutkimusalusta, joka yhdistää fysikaalisen toiminnan, talouden, ennakoivan ohjauksen ja yhteiskunnallisen kestokyvyn. Sataman paremmuus ei ole lähtöoletus. Syvennetään Kuopion tapausta, ei laajenneta uusiin kaupunkeihin tai tarpeettomiin infrastruktuuripalveluihin.

## Lähtötilanne
Kronologinen laskenta, aineiston hankinta, koeautomaatio ja tutkimusmuisti ovat olemassa. Talous, markkinatilitys, ennakoiva ohjaus, monihäiriöt, riippumaton validointi ja käyttöliittymä ovat keskeneräisiä. Tämä on laadullinen arvio, ei kattava auditointi tai mitattu valmiusaste.

## Tavoitteet etenemisjärjestyksessä
| Tavoite | Sisältö | Näyttö edistymisestä |
|---|---|---|
| 1. Markkinatalous | Spot, sopimuspohjainen hankinta, mFRR, kapasiteetti, toimitus ja tilitys erikseen | Toistettava vertailu ilman kaksinkertaista tuloutusta; toteutumisaste ja vaihtoehtoiskustannus |
| 2. Elinkaaritalous | CAPEX, OPEX, huolto, uusiminen, rahoitus, kassavirta, lämpöarvo ja loppuvarannot | Yhtäläisen palvelun vertailu; nollatuki vertailuna; yrityksen, kaupungin ja yhteiskunnan talous erillään |
| 3. Tuotantorakenteet | HP2 jatko/modernisointi/poistuma, HP3, Satama, SMR, Mustakorpi ja VolagHy | Yhteismitalliset sähkö- ja lämpöpalvelut, ehdolliset hankkeet ja sopimusriskit näkyvissä |
| 4. Ohjaus ja kestokyky | Sää-, hinta- ja kysyntäennusteet, varanto, ennustevirheet, yhteisviat ja palautuminen | Vertailu nykyiseen ohjaukseen ilman tulevaisuustiedon vuotoa; vaje ja palautumisaika |
| 5. Validointi ja energiajärjestelmäpeli | Riippumaton katselmointi, toistettavuus, interaktiivinen skenaariokäyttöliittymä | Ulkopuolinen toistokoe ja käyttöliittymä, jonka tulokset perustuvat laskentamalliin |

## Oppimisen läpileikkaava tavoite
Havainto -> hypoteesi -> koe -> katselmointi -> oppiminen. Jokainen tutkimussarja päivittää [tutkimussynteesiä](RESEARCH-SYNTHESIS.md) ja tulosarkistoa; myös vastanäyttö ja epäonnistumiset säilytetään. TIKKA, WEM, Haka ja Satama täydentävät toisiaan; automaattista yhteistoimintaa ei oleteta toimivaksi ennen näyttöä. Säilytä syötteet, parametrit, commitit, testit ja epävarmuudet. Pysyvä tuntiaineistoarkisto on vielä avoin.

## Rajaus
Ei määräaikaa, budjettia, investointipäätöstä tai väitettä valmiista tuotannonohjauksesta. Ei uusia kaupunkitapauksia. Järjestys ohjaa tutkimusta, ei estä rinnakkaista riippumatonta tutkimusta. Nykyistä laskentaa jatketaan markkinataloudesta, ei pysäytetä dokumentointiin.

## Liittyvät dokumentit
[Synteesi](RESEARCH-SYNTHESIS.md) | [Käsikirja](HANDBOOK.md) | [Koeprotokolla](experimental-protocol-v0.1.md)
