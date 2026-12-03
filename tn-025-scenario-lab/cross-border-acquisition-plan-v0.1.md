# TN-025 — Rajasiirtojen aineistonkeruun suunnitelma v0.1

**Tunnus:** TN025-CB-ACQ-001  
**Päiväys:** 2026-12-03  
**Tila:** aineistoinventaario tehty; lataukset odottavat manuaalista hankintaa / erillistä testattua keruureittiä  
**Emodokumentti:** [cross-border-market-mechanism-matrix-v0.1.md](cross-border-market-mechanism-matrix-v0.1.md)

## 1. Ensimmäisen aineistoajon rajaus

Ensimmäinen vertailuvuosi on Suomen paikallinen kalenterivuosi 2024. Se valitaan, koska mFRR:n neljä Fingrid-sarjaa (ID 33, 34, 106, 244) ovat jo repossa vuodelta 2024 ja niiden aineistot on normalisoitu/validoitu erikseen.

Suomen paikallinen kalenterivuosi 2024 vastaa UTC-väliä:

- alku: 2023-12-31T22:00:00Z
- loppu: 2024-12-31T22:00:00Z

Loppu on eksklusiivinen aikaraja. Aineiston jokaisen rivin startTime/endTime on silti tarkistettava lähteen oman aikaleimasemantiikan mukaan.

Ensimmäisen ajon tarkoitus on erottaa neljä asiaa:
1. toteutunut fyysinen rajavirta;
2. markkinoiden day-ahead + intraday -kaupallinen rajasiirto;
3. Suomen tuotanto ja kulutus;
4. mFRR-aktivointi ja säätöhinta.

Tämä ei vielä mittaa flow-based-rajoitteiden sitovuutta eikä osoita sopimusvelvoitteita.

## 2. Fingridin tunnistetut rajasiirtosarjat

| Dataset ID | Sarja | Resoluutio 2024 | Suuntakonventio | Käyttö |
|---|---|---|---|---|
| 60 | Mitattu FI–SE1-rajavirta | 15 min | Positiivinen FI→SE1; negatiivinen SE1→FI | Fyysinen virta |
| 31 | Kaupallinen FI–SE1-siirto | 15 min (tarkistettava latauksen metadatasta) | Positiivinen vienti Suomesta; negatiivinen tuonti | DA+ID kaupallinen siirto |
| 55 | Mitattu FI–EE-rajavirta | 15 min | Positiivinen FI→EE; negatiivinen EE→FI | Fyysinen virta |
| 140 | Kaupallinen FI–EE-siirto | 1 h ennen 22.1.2025 | Positiivinen vienti Suomesta; negatiivinen tuonti | DA+ID kaupallinen siirto |

Lähteiden nykyiset dataset-kuvaukset:
- ID 60: https://data.fingrid.fi/en/datasets/60
- ID 31: https://data.fingrid.fi/en/datasets/31
- ID 55: https://data.fingrid.fi/en/datasets/55
- ID 140: https://data.fingrid.fi/en/datasets/140

**Tärkeä yksikköhuomio:** Fingridin ID 55:n katalogi näyttää yksiköksi MWh/h ja 15 minuutin jakson; ID 60 ilmoittaa yksiköksi MW ja 15 minuutin jakson. Alkuperäisiä yksikkömerkintöjä ei harmonisoida hiljaisesti. Ne säilytetään raw-metadatassa ja normalisointiraportissa. Jos ID 55:n arvon semantiikka on 15 minuutin keskimääräinen teho, se voidaan muuntaa MW:ksi vasta lähteen määritelmän vahvistamisen jälkeen.

ID 140:n tuntiresoluutio tarkoittaa, että 2024 FI–EE-kaupallista sarjaa ei saa esittää 15 minuutin havaintoina kopioimalla tuntiarvo neljään varttiin. Ensimmäinen yhteisanalyysi tehdään tuntitasolla.

## 3. Lataus- ja tallennusmenettely

Fingridin latauspalvelu sallii usean datasetin valinnan samaan lataukseen, mutta sarjat pidetään raaka-arkistossa erillisinä tiedostoina ja alkuperäisine metatietoineen.

Suositellut tiedostonimet:
- `60_2024-01-01T0000_2025-01-01T0000.json`
- `31_2024-01-01T0000_2025-01-01T0000.json`
- `55_2024-01-01T0000_2025-01-01T0000.json`
- `140_2024-01-01T0000_2025-01-01T0000.json`

Nimien päivämäärät kuvaavat Suomen paikallista aikarajausta latauslomakkeessa; tiedostoon kirjataan lisäksi täsmällinen API-/UTC-aikaväli ja käytetty aikavyöhyke. Jos latauspalvelu tulkitsee lomakkeen aikarajat eri tavalla, tiedostonimiä ei käytetä aikarajojen todisteena.

Raakatiedostot:
`tn-025-scenario-lab/evidence/raw/fingrid/2024/`

Johdannaiset:
`tn-025-scenario-lab/evidence/derived/cross-border-2024/`

Jokaisesta raw-tiedostosta kirjataan:
- SHA-256 alkuperäisistä tavuista;
- tiedoston koko;
- dataset ID ja katalogin metadata-/kuvausversio;
- noutoaika;
- valittu alku- ja loppuaika sekä aikavyöhyke;
- rivimäärä, aikaleimojen minimi/maksimi, duplikaatit, puuttuvat jaksot;
- yksikkö ja suuntakonventio;
- mahdollinen latauspalvelun varoitus tai katkaisuepäily.

Raakatiedostoja ei muokata eikä korvata normalisoinnin yhteydessä.

## 4. Normalisoinnin säännöt

Ensimmäinen analyysitaso on tunti, jotta sarjat voidaan kohdistaa ID 140:n 2024 tuntiresoluutioon ja mFRR-aineistoon.

- ID 60 ja ID 55: 15 minuutin havaintojen tuntikeskiarvo lasketaan vain, jos kaikki neljä varttia ovat saatavilla ja yksikkö on vahvistettu tehosuureeksi. Muussa tapauksessa tunti merkitään osittaiseksi/puuttuvaksi.
- ID 31: 15 minuutin kaupalliset havainnot aggregoidaan tuntikeskiarvoksi samalla kattavuussäännöllä.
- ID 140: tuntihavainto säilytetään sellaisenaan.
- Ei nollatäyttöä, interpolointia eikä tuntiarvon monistamista varttisarjaksi.
- Kaikki fyysisen ja kaupallisen virran etumerkit muunnetaan yhteiseen Suomen näkökulmasta määriteltyyn suuntakonventioon vain johdannaisessa; raw-arvo säilyy muuttumattomana.

Yhteinen Suomen näkökulman suuntakonventio:
- positiivinen = vienti Suomesta;
- negatiivinen = tuonti Suomeen.

Tällä konventiolla:
- ID 60:n ja ID 55:n Fingridin alkuperäiset etumerkit ovat jo Suomen vientisuuntaan positiivisia;
- ID 31 ja ID 140 ovat katalogikuvausten mukaan vienti positiivinen / tuonti negatiivinen.

Ennen laskentaa varmistetaan, että kaikkien neljän sarjan suuntakonventiot ovat todellisuudessa näin määriteltyjä ladatun tiedoston metatiedoissa.

## 5. Mitä ensimmäinen ajo voi ja ei voi osoittaa

Voi osoittaa:
- kuinka usein SE1→FI-tuonti ja FI→EE-vienti esiintyvät samanaikaisesti;
- fyysisen rajavirran suuruuden, keston ja suunnan;
- poikkeaako kaupallinen siirto fyysisestä virtauksesta;
- esiintyvätkö virran suunnanmuutokset samoilla tunneilla kuin mFRR-hintapiikit tai aktivointimäärien muutokset;
- aineiston puuttuvat jaksot ja resoluutioerot.

Ei voi yksin osoittaa:
- että vienti perustuu pitkäaikaiseen toimitussopimukseen;
- että jokin FTR on fyysisen siirron syy;
- että flow-based-rajoite oli sitova;
- että korkea mFRR-hinta johtui juuri rajasiirron rajoitteesta;
- että fyysinen virta vastaa kahden alueen välistä yksinkertaista kaupallista reittiä.

## 6. ENTSO-E-ristivarmistus ja proxy-rajoite

ENTSO-E Transparency Platformin Physical Flows (12.1.G) määrittelee mitatut fyysiset virrat tarjousalueiden välillä. Scheduled Commercial Exchanges (12.1.F) kattaa day-ahead- ja intraday-aikatauluja sekä nettopositioita. Näitä ei yhdistetä yhdeksi suureeksi.

Lähteet:
- Physical Flows: https://transparencyplatform.zendesk.com/hc/en-us/articles/16583889683476-Physical-Flows-12-1-G
- Scheduled Commercial Exchanges: https://transparencyplatform.zendesk.com/hc/en-us/articles/16583853635092-Scheduled-Commercial-Exchanges-12-1-F

Nykyisessä `aci-entsoe-proxy`-repossa on `/cross-border-flow`-reitti (A11), joka tekee erilliset pyynnöt kumpaankin suuntaan. Repon README merkitsee reitin live-testauksen keskeneräiseksi, vaikka lähdekoodin kommentit sisältävät myös aiempaa live-testiviittausta. Tämä dokumentaation ristiriita on ratkaistava ennen kuin proxy-vastausta käytetään vahvistettuna aineistona.

Fingridin neljä dataset-sarjaa ovat ensimmäisen ajon ensisijainen lähde. ENTSO-E A11 otetaan rinnakkaiseksi ristivarmistukseksi vasta, kun reitti on testattu live-aineistolla ja XML:n puuttuvien pisteiden carry-forward-käsittely on auditoitu. ENTSO-E:n A11-sarja ei yksin korvaa kaupallista siirtosarjaa.

## 7. Avoimet tekniset tehtävät

1. Vahvista Fingridin ID 55:n yksikkösemantiikka ja 15 minuutin havaintojen tulkinta.
2. Vahvista ID 31:n 2024 resoluutio ja mahdolliset muutokset datasetin historiassa.
3. Tarkista latauspalvelun UTC-/paikallisaikatulkinta ja rajojen inklusiivisuus.
4. Lataa neljä raw-tiedostoa ja laske niiden tarkistussummat.
5. Aja kattavuus- ja suuntatarkastus ennen mitään yhteisanalyysiä.
6. Tee tuntitason johdannainen ilman imputointia.
7. Lisää FI–SE3 kaupallinen sarja (ID 32) vain, jos analyysi osoittaa sen tarpeelliseksi; älä laajenna ensimmäistä ajoa tarpeettomasti.

## 8. Hyväksymisehto

Ensimmäistä yhteisanalyysiä ei julkaista ennen kuin:
- kaikki neljä raw-tiedostoa ovat arkistossa;
- jokaisen lähteen aikaraja, resoluutio, yksikkö ja suuntakonventio on vahvistettu;
- puuttuvat ja duplikaattijaksot on raportoitu;
- johdannaisen muunnokset ja tarkistussummat ovat toistettavissa;
- fyysinen virta ja kaupallinen siirto pysyvät erillisinä muuttujina.
