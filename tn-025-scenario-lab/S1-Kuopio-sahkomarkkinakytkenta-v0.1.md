# TN-025 S1 — Kuopion sähkömarkkinakytkentä v0.1

**Päiväys:** 2026-12-03  
**Tila:** rajaus- ja toteutussuunnitelma; ei vielä laskentamalli  
**Kohde:** Kuopion keskusverkon kaukolämpöjärjestelmä  
**Rajaus:** sähkömarkkina tuodaan malliin ulkoisina tuntisyötteinä. Tässä työssä ei mallinneta Nord Poolin tarjousalueita, rajasiirtoja eikä koko Itämeren sähköjärjestelmää.

## 1. Tutkimuskysymys

Miten sähkön tuntihinta ja sähkön saatavuuden mahdollinen rajoitus muuttavat Kuopion kaukolämmön tuotantojärjestystä, polttoaineiden käyttöä, lämpövaraston latausta ja lämmön toimituskykyä?

Sähkömarkkina on tässä Kuopion järjestelmän ulkoinen reunaehto, ei oma markkinamallinsa.

## 2. Aikajaksot pidetään erillään

### 2024 — historiallinen vertailutaso

Nykyinen 8 784 tunnin S1-2024-ajo säilytetään muuttamattomana vertailuna. Haapaniemen sähkökattila ei ollut vielä käytössä, joten sitä ei lisätä vuoden 2024 toteutunutta järjestelmää kuvaavaan baselineen.

### Kevät 2026 alkaen — nykyjärjestelmän kokoonpano

Kuopion Energian 10.6.2026 tiedotteen mukaan 60 MW:n sähkökattila otettiin vastaan koekäytön jälkeen. Käyttäjän vahvistuksen mukaan laitos on luovutettu ja valmis tuotantoon. Sähkökattila käsitellään siten 2026+ kokoonpanossa tuotantovalmiina, ei suunniteltuna tai keskeneräisenä hankkeena. Tuntikohtainen ajoteho määräytyy kuitenkin markkinahinnan, sähköliittymän käytettävissä olevan tehon, ohjauksen ja mahdollisten käyttörajoitteiden mukaan.

Nimellismuunnos: enintään 60 MWe sähköä → 60 MWth lämpöä. Tämä ei tarkoita 60 MW:n jatkuvaa tai jokaisella tunnilla käytettävissä olevaa tehoa.

## 3. Malliin tuotavat ulkoiset sähkömuuttujat

| Muuttuja | Yksikkö | Rooli | Tila |
|---|---|---|---|
| Sähkön markkinahinta | €/MWh | Sähkökattilan taloudellisen käyttöehdon syöte | Hankittava aikaleimattu sarja |
| Sähkökattilan käytettävissä oleva sähköteho | MW | Tekninen / sopimuksellinen saatavuusraja | Tuntematon tuntitasolla |
| Kuopion liittymän tai sisäverkon sallittu lisäkuorma | MW | Estää hinnan perusteella tapahtuvan epärealistisen ajon | Vahvistettava |
| Sähkön saatavuuden stressirajoite | MW tai saatavuuskerroin | Eri asia kuin korkea hinta; käytetään vain erikseen määritellyssä stressikokeessa | Hypoteesi, ei nykytilan havainto |

Rajasiirtojen fyysisiä virtoja, kaupallisia vaihtoja, flow-based-parametreja tai naapurialueiden markkinamallia ei tuoda S1:een tässä vaiheessa. Niitä voidaan käyttää myöhemmin ulkoisen hintasarjan tai perustellun stressiskenaarion taustaselityksenä.

## 4. Kuopion sisäinen tuotantokytkentä

Sähkökattilan käyttöä ei ohjata kiinteällä prioriteetilla. Tuntikohtainen päätös perustuu vaihtoehtoisen lämmöntuotannon rajakustannusten vertailuun.

Vähintään erotetaan:

1. sähkökattilan lämpöteho ja vastaava sähkönkulutus;
2. CHP:n lämpö- ja sähköteho sekä polttoaineenkulutus;
3. erillisten lämpökeskusten lämpöteho ja polttoaine;
4. lämpövaraston lataus, purku, varaustila ja häviöt;
5. sähkön hinnan lisäksi sähkökattilan käytön muut muuttuvat kustannukset;
6. sähköverkon ja kaukolämpöverkon rajoitteet.

CHP:n yksikkökohtaisia käyttöalueita ei saa päätellä vanhojen nimellispisteiden lineaarisesta skaalauksesta. Haapaniemi 2:n ja 3:n nykyiset sähkö–lämpö-käyrät, minimikuormat ja saatavuus ovat avoimia syötteitä. Kunnes ne saadaan, CHP:n sähkö–lämpö-kytkentä pysyy erillisenä skenaarioparametrina eikä sitä esitetä todennettuna käyttöalueena.

## 5. Ensimmäinen toteutusjärjestys

1. Päivitetään tuotantorekisteriin sähkökattilan käyttötila keväästä 2026 alkaen. Säilytetään S1-2024 historiallinen baseline ennallaan.
2. Luodaan erillinen S1-2026+ nykyjärjestelmän kokoonpano, jossa sähkökattila on mukana enintään 60 MWth / 60 MWe nimellisarvolla.
3. Lisätään sähkökattilalle tuntikohtainen käytettävissä olevan tehon raja ja sähkön hintasyöte. Puuttuvaa saatavuustietoa ei korvata 100 %:n oletuksella.
4. Määritellään lämpökattilan käyttöehto vaihtoehtoisen lämmön rajakustannuksen perusteella. Polttoaineiden, päästöjen, verojen, siirron ja muuttuvien kustannusten puuttuvat osat merkitään avoimiksi.
5. Kytketään lämpövaraston varaustila samaan tuntiajoon. Lataus on sallittu vain, kun sähkökattilan tuotanto, sähkörajoite ja varaston vastaanottokyky toteutuvat yhtä aikaa.
6. Vasta tämän jälkeen tehdään erillinen sähkön saatavuuden stressikoe. Korkea hinta ja fyysinen saatavuusrajoite ovat kaksi eri koetta.

## 6. Falsifioitavat testit

- **T1 — energiatase:** sähkökattilan sähkönkulutus ja lämpötuotanto täsmäävät määriteltyyn hyötysuhteeseen ja tuntikestoon.
- **T2 — tehoraja:** sähkökattilan sähköteho ei ylitä 60 MW eikä erikseen määriteltyä tuntikohtaista saatavuusrajaa.
- **T3 — hintakynnys:** sähkökattila ei käy, jos sen laskettu lämpörajahinta ylittää valitun vaihtoehtoisen tuotannon rajakustannuksen, ellei erillistä toimitusvarmuus- tai varastointiperustetta ole kirjattu.
- **T4 — varastotase:** lataus ja purku, häviöt sekä alku- ja lopputila sulkeutuvat jokaisella tunnilla.
- **T5 — sähkörajoite:** sähkökattilan käyttö ei ylitä Kuopion verkolle määriteltyä sallittua lisäkuormaa.
- **T6 — aikajaksot:** vuoden 2024 baseline ei muutu, kun 2026+ sähkökattilaskenaario lisätään.
- **T7 — stressin erottelu:** korkean sähkön hinnan koe ja fyysisen sähkötehon rajoituksen koe tuottavat erilliset, tunnistettavat tulokset.

## 7. Rajauksen ulkopuolelle jätetään

- koko Nord Poolin tai Euroopan sähkömarkkinan simulointi;
- SE1–FI-, FI–EE- tai muiden rajayhteyksien fyysisen virran ennustaminen;
- flow-based-kapasiteetin laskenta;
- Puolan, Saksan tai Baltian tuotantorakenteiden mallintaminen;
- oletus, että korkea markkinahinta tarkoittaa automaattisesti fyysistä sähköpulaa Kuopiossa.

## 8. Lähteet

- Kuopion Energia, 10.6.2026: [Sähkökattila monipuolistaa kaukolämmön tuotantoa](https://www.kuopionenergia.fi/ajankohtaista/sahkokattila-monipuolistaa-kaukolammon-tuotantoa-joustavuus-lisaantyy-polttoaineiden-kaytto-vahenee/) — sähkökattilan vastaanotto koekäytön jälkeen, 60 MW sähköä ja lämpöä sekä varaston yhteiskäyttö.
- Kuopion Energia: [Kestävä kehitys](https://www.kuopionenergia.fi/vastuullisuus/kestava-kehitys/) — sähkökattilan lämpötuotanto keväästä 2026 alkaen.
- Kuopion Energia, 12.3.2025: [Kaukolämpöä sähköllä ensi vuonna](https://www.kuopionenergia.fi/ajankohtaista/kaukolampoa-sahkolla-ensi-vuonna-joustavasti-polttoaineita-saastaen/) — alkuperäinen investointi- ja nimellistehotieto.
- TN-025: `S1-tuotantorekisteri.md`, `S1-koko-vuoden-ajo-2024.md` ja `experiments/S1-2024-baseline.json` — nykyisen mallin syötteet, rajoitteet ja vuoden 2024 vertailutaso.

**Hyväksymisperiaate:** tämä suunnitelma ei muuta vuoden 2024 tuloksia eikä väitä puuttuvia teknisiä tai kaupallisia parametreja tunnetuiksi. Jokainen uusi syöte tarvitsee lähteen, aikaleiman, yksikön ja näyttöluokan.
