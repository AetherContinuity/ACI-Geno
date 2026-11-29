# SEURANTA

ACI-papereiden versioiden siirtymäloki. Uusin merkintä ylimpänä.

---

## 2026-11-30 · SM-024 · Pohjoinen solmu (v0.2 → v0.3)

* **Maerskin ja VÄTE Railin yhteyden empiirinen oikaisu (§ 01):**
  * Vahvistettu Järnvägar.nu-lähteestä (7.11.2026) ruotsalainen VÄTE Rail AB junan operaattoriksi (19 vaunua, 38 konttia, enintään 76 TEU) sekä käynnistysvaiheen veturinkuljettajapula operatiiviseksi rajoitteeksi (OM-8).
  * Tarkennettu, ettei yhteys ole vielä puhdas juna–juna-ketju Oulusta Göteborgiin: kahdesta viikoittaisesta junaparista toisella kontit siirretään Oulun junasta Göteborgin junaan Haaparannassa, toisella ne tuodaan Haaparantaan maanteitse.
  * Selkeytetty vuoromääritelmä (2 junaparia/vko = 4 junaliikettä/vko, teoreettinen kapasiteetti 15 808 TEU/v) poistamalla aiempi monitulkintainen ilmaus "neljä viikkovuoroa".
* **Sisäisten ristiriitojen siivous ja kuljetusmuotojen erottelu (§ 04 & § 07):**
  * Korjattu § 04:n taulukossa Nurminen Logistics historialliseksi liikenteeksi (4/2024–2026, lopettamispäätös 2/2026) vastaamaan § 01:tä.
  * Erotettu Narvikin yhteydessä Suomen satunnainen käyttö ja Norjan oma vakiintunut liikenne (CargoNetin Arctic Rail Express Oslo–Narvik, 9 junaa/vko tågplan 2026:ssa).
  * Erotettu kotimaan runkoradalla Vuosaari–Oulu/Tornio perävaunujen yhdistetty kuljetus (päättyi 2013/2014), käynnissä oleva konttijunaliikenne (CMA CGM:n Vuosaari–Tornio-konttijuna ArcticRail Oy:n ajamana 7/2026 alkaen sekä Oritkari/Röyttä) ja häiriötilanteen kääntösuunta.
  * Täydennetty Aurora Linen siirtokapasiteetin lisäys Fingridin tarkoilla MW-luvuilla (noin 800 MW Ruotsista Suomeen, noin 900 MW Suomesta Ruotsiin) aiemman suhteellisen +35 % -arvion rinnalle.
* **Pohjoismaisen koordinoinnin täsmennys (§ 07):**
  * Lisätty Norjan liikenneministerin vastaus Stortingetin kirjalliseen kysymykseen (18.9.2026): tarkennettu väite muotoon, jossa rauhan ajan suunnittelu- ja viranomaiskoordinaatio on olemassa (Platform North, Trafikverket–Jernbanedirektoratet-foorumi), mutta julkinen näyttö ei osoita sitovaa monenvälistä kapasiteetinjakomenettelyä kriisitilanteeseen.
* **Kolmitasoinen omistajuusjako ja falsifiointiehto (§ 08):**
  * Jäsennetty § 08:n loppuosan omistajuus- ja kytkentäanalyysi kolmeen tasoon (fyysisen verkon omistajuus, operatiivinen omistajuus ja järjestelmätason päätösvalta) sekä kirjattu eksplisiittinen falsifiointiehto (H_0), jonka mukaan sitovaksi ja toimivaksi osoitettu yhteinen päätösvalta kumoaa omistajuusvajeväitteen ilman yhtä keskitettyä omistajaa.
* **Redundanssin ajallinen ulottuvuus ja korjausikkuna (§ 08):** Lisätty periaate, jonka mukaan häiriötilanteen redundanssia ei voida rakentaa häiriön alettua — se on joko valmisteltu etukäteen tai sitä ei ole. Kolmijako: rakentamatta jätetty vaihtoehto ei ole olemassa; rakennettu mutta ylläpitämätön vaihtoehto on olemassa, mutta sen toimintakyky voi olla kadonnut; rakennettu ja toimintavalmiudessa oleva vaihtoehto muodostaa todellista redundanssia. Huomioitu, että korjausikkuna voi sulkeutua jo ennen häiriötä, jos tarvittavan vaihtoehdon rakentamisaika ylittää jäljellä olevan valmistautumisajan.
* **Lähdeluettelon täydennys:** Lisätty viitteet julkaisuihin Järnvägar.nu (7.11.2026), Stortinget (kirjallinen kysymys 18.9.2026), Fingrid (Aurora Linen MW-luvut) sekä Resiina (Vuosaari–Oritkari/Röyttä-konttiliikenne).
* **Englanninkielinen renderointi ja PDF-tulostus:** Englanninkielinen versio (`sm-024-northern-node/SM-024.md`) synkronoitu v0.3:een ja koottu PDF-muistioksi (`sm-024-northern-node/SM-024.pdf`, A4, 17 sivua, koonti `build_pdf.py`, upotetut DejaVu-fontit).
