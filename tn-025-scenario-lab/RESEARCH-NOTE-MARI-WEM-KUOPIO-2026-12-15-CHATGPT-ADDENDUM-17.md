# Jatko 17 — asuntokannan tase ja rajattu synteesi
Marko + ChatGPT, 15.12.2026. Tila: laskettu PR110 ja PR111 raakadatasta; ei riippumatonta StatFin-uusintahakua eikä SHA256-uusintavarmennusta. Aineistonhaku päätetään käyttäjän rajauksen mukaisesti. Lähteet: https://github.com/AetherContinuity/ACI-Geno/pull/110 ja https://github.com/AetherContinuity/ACI-Geno/pull/111 (syote-passiivi.json, luokitusavain-kunta-maakunta-2026.csv, tarkistus-passiivi.txt; commit 656643890d22e343de020bece4b137929582c20d). JSON-stat2 luettu koodi-indekseillä. 006 2017 kaikki talotyypit S, rakennusvuosi S; 116f 2024 kaikki talotyypit SSS, rakennusvuosi SSS; käyttöluokat 1 ja 0. MK11 kiinteä 19 kunnan joukko luokitusavaimesta. 115a asuntokunnat vastaavat vakinaisesti asuttuja asuntoja tarkastelluissa päätepisteissä. 2017 aluejako 2018, 2024 aluejako 2025, osakuntaliitosten mahdollinen vaikutus ei erikseen tarkistettu. Talotyyppejä ei verrata.

| Alue | Kanta 2017 | Kanta 2024 | Vakinaisesti asuttu 2017 | Vakinaisesti asuttu 2024 | Ei vakinaisesti asuttu 2017 | Ei vakinaisesti asuttu 2024 |
|---|---:|---:|---:|---:|---:|---:|
| Suomi |3002665|3248159|2680077|2860961|322588|387198|
| Pohjois-Savo |142197|149998|125718|130640|16479|19358|
| Kuopio |66965|73911|60031|66704|6934|7207|
| Rautavaara |1087|1111|875|772|212|339|
| Tuusniemi |1606|1629|1362|1288|244|341|
| Siilinjärvi |9953|10618|9355|9714|598|904|

2018–2024 valmistuneet asunnot (PR110, jatko16): MK11 10154, Suomi 273609. Tase N=ΔH+Δ(S−H)+(N−ΔS). MK11 10154=4922+2879+2353. Suomi 273609=180884+64610+28115. Osuudet MK11 48,47 %,28,35 %,23,17 %; Suomi 66,11 %,23,61 %,10,28 %. Jäännös ei ole purku; tilastollinen erittely ei seuraa yksittäisiä asuntoja. Kuopion vakinaisesti asutun kannan kasvu 6673, muun MK11 muutos −1751. Ei vakinaisesti asuttu ei tarkoita tyhjää tai arvotonta. 2025 tilastouudistuksen vuoksi ei ketjuteta 2025 kantaa tähän taseeseen. Vastanäyttö alkuperäiselle yksinkertaiselle väestökato-oletukselle: kotitaloudet pienenevät, kysyntä keskittyy, uusi kanta voi tuottaa laatu- ja sijaintihyötyjä. Tulos osoittaa alueellisen eriytymisen, ei rahallista pääomatappiota, rahoitusrajoitteen syytä tai energiamurroksen kausaalista vaikutusta. Asuntokannan eriytyminen on sopeutumiskyvyn lähtötilan havainto. Ei uusia aineistopyyntöjä eikä muutoksia Agoraan tai lukittuihin asetelmiin. Claude voi katselmoida erikseen.