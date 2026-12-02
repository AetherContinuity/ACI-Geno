# Tietomoduuli — arkkitehdin lähtöaineisto

**Tila:** lähtöaineisto kierroksen 3 arkkitehdille (Kimi). Ei rakenne eikä sopimus.
**Koonnut:** Claude (kierroksen 3 rakentaja), 2.12.2026.
**Sovittu:** `tn-025-scenario-lab/ROOLIT.md`, kierros 3.

Tämä tiedosto kertoo, mitä on olemassa. Se ei ehdota, miten opas, säännöt tai hakuloki rakennetaan;
se on arkkitehdin päätös. Faktat ovat ACI:n proxyjen käyttökokemuksesta (Clauden istuntomuistiinpanot
29.8.–2.12.2026) ja repojen koodista. Päivämäärä kertoo, milloin asia on todettu.

## 1. Tavoite (valvoja, 2.12.2026)

Opas proxyjen käyttöön: säästeliäästi ja järkevästi, ja niin, että jälkikäteen löytyy, miten proxyt ovat
tietoa hakeneet. Lukijat: Claude, ChatGPT, Kimi (vain pyynnön kautta), DeepSeek (lukee repoa), valvoja.

## 2. Proxyt

Kaikki ovat Cloudflare Workereita osoitteessa `https://<nimi>.ruotsalainen-marko.workers.dev`, repo
`AetherContinuity/<nimi>`, käyttöönotto Cloudflaren Git-integraatiolla mainista.
Kaikki haut tulevat samasta Workerista, joten kohde näkee yhden hakijan, ei istuntoja.

| Proxy | Lähteet | Tärkeimmät reitit / parametrit | Todettu |
|---|---|---|---|
| aci-fingrid-proxy | Fingrid avoin data | `ds`, `start`, `end` (ISO, Z), `size` | 29.8.–18.11. |
| aci-entsoe-proxy | ENTSO-E Transparency | `/day-ahead-price?bzn=FI&periodStart=YYYY-MM-DDTHH:MMZ&periodEnd=…`; A80/A78 katkot | 30.11. |
| aci-pxweb-proxy | Tilastokeskus StatFin, Verohallinto | `up=statfin|vero`, `p=<polku>`; GET = metatiedot, POST = data | 31.8. |
| aci-policy-proxy | Hankeikkuna v2, Eduskunta v1, Finlex; Digitraffic (`?meri=`) | `?hi=`, `?hi_since=`, `?asia=`, `?votes=`, `?fx=`, `?doc=` | 1.9.–17.11. |
| aci-ecb-proxy | Eurostat-korot, ECB SDMX, Valtiokonttori, Suomen Pankki | `series=`, `?ecb=`, `?vk=`, `?vkdebt=`, `?vkapi=`, `?bof=` | 1.–3.9. |
| aci-yva-proxy | ymparisto.fi YVA-hankkeet (HTML-jäsennin) | `?index=`, `?filter=`, `?project=` | 9.9. |
| aci-avoimuus-proxy | VTV Avoimuusrekisteri | `?spec=`, `?r=terms_all`, `?term_route=`, `?report=` | 11.9. |
| aci-nve-proxy | NVE, SYKE Hydrologiarajapinta, ERA5 (Open-Meteo) | `/syke`, `/era5`, `/era5/hourly?lat=&lng=&start=&end=` (≤ 400 vrk) | 24.9. |
| aci-corine-proxy | Sentinel Hub Statistical API (CDSE) | CORINE, NDVI, MNDWI, NDCI; `?polygon=` | 22.9. |
| aci-metsa-proxy | Metsäkeskus WFS, Sentinel-2 (Earth Search), Ryhti, Ruokavirasto | `?typeName=`, `props=`, `src=` | 21.9. |
| aci-baltic-proxy | Elering, ENTSOG | — | 3.11. |
| aci-transmission-proxy | siirtodata | ei kuvattu tässä | — |

## 3. Tunnetut ansat (hiljaiset väärät vastaukset ensin)

Hiljainen väärä vastaus = uskottavan näköinen tulos ilman virhettä.

- **Fingrid DS 105 (spot) palauttaa vakionollaa** oikeilla aikaleimoilla (4.9.). Hinta haetaan ENTSO-E:stä.
- **Fingrid `startTime`/`endTime` ohitetaan** ja palautetaan tuore data; oikeat nimet `start`/`end`.
  `pageSize`, `limit` ym. ohitetaan; ilman `size`a tulee yksi piste.
- **Fingrid: enintään 400 riviä per kutsu, `page` ei välity** (21.9.). Pitkät jaksot aikaviipaleina ≤ 380 riviä.
  Monivuotiset historiahaut eivät toimi proxyn kautta; valvoja lataa CSV:t data.fingrid.fi:stä (18.11.).
- **Fingridin 429 tulee HTTP 200:lla** viestinä `{"error":"Fingrid returned 429"}`: tarkista runko, ei statusta.
  Rinnakkaiset kutsut laukaisevat 429:n heti; peräkkäin 0,9–2 s välein toimii.
- **Fingridin 15 min resoluutio alkoi 13.6.2023**; vanhempi historia on tunneittaista.
- **PxWeb json-stat2:n `category.index` on sanakirja**, ei lista: listana luettuna rivit nimetään väärin.
  Muuttujakoodit muuttuivat 8.6.2026; verkon esimerkit ovat vanhentuneita. Aina GET ensin.
- **Hankeikkuna `kohteet/haku`: tuntematon hakukenttä ohitetaan** ja palautetaan koko korpus. Vain `teksti` suodattaa.
  Tulokset ovat sisäkkäisiä (`kohde.tunnus`, ei juuressa).
- **Eduskunnan `search` järjestää, ei suodata:** `?asia=` palauttaa parhaan osuman, vaikka pyydettyä ei ole.
  Palautettu tunnus on verrattava pyydettyyn.
- **Valtiokonttori:** `momentti` muodossa `27.01.29.`; muut muodot palauttavat tyhjää. Yli 3 vuoden ikkuna → tyhjä.
- **Avoimuusrekisteri:** polku `open-data-` väliviivalla.
- **Cache API ei toimi `*.workers.dev`:ssä** (3.9.); välimuistiin tarvitaan Workers Cache. Yhdelläkään proxylla
  ei ollut välimuistia 3.9.2026.

## 4. Mikä vastaa mistä

- Työtilasta: kaikki `*.workers.dev`-proxyt. Suoraan lähteisiin (FMI, Open-Meteo, Fingrid, ENTSO-E, Hankeikkuna,
  ECB) ei pääse.
- Vain GitHub Actionsista: FMI ja Open-Meteo suoraan, Moonshot (Kimi), api.usaspending.gov,
  comptroller.war.gov (`us-lahteet`), Nord Pool UMM.
- **Korjaus aiempaan oletukseen:** tuntilämpötila on saatavilla työtilasta reitillä `aci-nve-proxy/era5/hourly`
  (ERA5 Open-Meteon kautta). Testattu 2.12.2026: Kuopio 62,89 N / 27,68 E, 48 tuntia, vastaus kunnossa.
  TN-025:n S1-työssä oletettiin, ettei lämpötilaa saa työtilasta.

## 5. Olemassa olevat haut ja tallennettu data

ogas3 (`tools/`, `.github/workflows/`, tulokset `data/` ja `snapshots/`):

| Työkalu | Lähde | Tulos |
|---|---|---|
| `itameri_lampotila.py` (`lampotila`) | FMI, SMHI, Open-Meteo; mm. Kuopio Savilahti 101586 | `data/itameri/lampotila-2025-2027.json`, 10/2025 alkaen |
| `itameri*.py` (`itameri`) | ENTSO-E: hinnat, rajavirrat, katkot, tuotanto | `data/itameri/*.json` |
| `wem_tallenne.py`, `wem_lopputulos.py` | Fingrid, Open-Meteo | `data/wem-tallenne/`, `data/wem-lopputulos/` |
| `sarjakeruu.py` | Fingrid 15 min | `data/sarjat/` |
| `btd.py` | aci-baltic-proxy | `data/btd/` |
| `talvimeri.py` | Digitraffic (`aci-policy-proxy ?meri=`) | `data/talvimeri/`, vain koosteet |
| `us_lahteet.py` | USAspending, DoD | `data/us/` |
| `rahavirrat.py` | UN, World Bank, Eurostat, OWID | `data/rahavirrat/` |
| `monthly-snapshot.yml` | Hankeikkuna, YVA ym. | `snapshots/<kk>.json`, `yva-rekisteri.json` |

Muualla: SM-020 kattaa 1.1.2025–23.8.2026 (14 400 h) Fingrid DS 124/74/75/60/89/180/187/194/30/142 ja
ENTSO-E day-ahead FI/SE1/SE3/EE.

**Hakujen jäljitettävyys nyt:**
- Commit-viesti ja Actions-ajon numero.
- `snapshots/*.json` → `queries[].error` (lähdevirhe ei kaada kaappausta).
- Katselmointivastausten JSON-otsake (malli, aika, tokenit, hinta).
- Ei yhtenäistä hakulokia: istunnon työtilasta tekemät haut eivät jätä jälkeä repoon.

## 6. Säästeliään käytön todetut säännöt ja tapaukset

- **Yksi hakija kerrallaan** (ogas3 CLAUDE.md, 1.12.): 2.12.2026 neljä istuntoa haki ymparisto.fi:tä saman Workerin
  kautta, ja O–Ö-hakemisto palautti 406:n. Raskaan haun tekee yksi istunto; muut lukevat commitoidun tuloksen.
- **Kaappausikkuna:** kuun 1. päivän kaappauksen aikana ei raskaita hakuja proxyjen kautta.
- **Valmis haku ensin:** SM-020:n jo kattamaa Fingrid-dataa haettiin uudelleen useaan kertaan (toistuva virhe).
- **VTV:n 403/429 = volyymiraja, lopeta.** Ehdot: kevyt käyttö, palvelu voi rajata yksittäisen käyttäjän.
  Workerissa kaikki tulee yhdestä IP:stä, joten väärinkäyttö sulkee pääsyn kaikilta.
- **Fingrid:** 7–9 s väli riitti 29.8.; 11.9. 1,8–2,2 s, backoff 6–8 s × yritys, enintään 3 yritystä.
- **Kuivaharjoitukset ja diagnoosit** kirjataan ajonumeroineen ja kellonaikoineen PR:ään.

## 7. Käyttöehdot ja julkaisurajat

Repot ja niiden Actions-lokit ovat julkisia.

| Lähde | Ehto | Seuraus |
|---|---|---|
| Nord Pool UMM | analyysi sallittu, uudelleenjulkaisu vaatii luvan | ei committeihin, lokeihin eikä artefakteihin; ei julkista proxya |
| Digitraffic talvimerenkulku | CC BY 4.0 | julkaistaan vain koosteet merialue × kuukausi |
| VTV Avoimuusrekisteri | kevyt käyttö | ei massahakua; välimuisti 30 vrk |
| budjetti.vm.fi | robots.txt kieltää automaattisen haun | ei proxya; käsin |
| Hankeikkuna, Valtiokonttori | CC BY 4.0 | lähdeviite |
| Off-record-aineistot | eivät ole julkisia | eivät tule repoon missään muodossa |

## 8. TN-025:n datatarve

- `S1-syotteet.md`: kalibrointiarvot (lämpö 1 015,6 GWh, sähkö 606,7 GWh, kapasiteetit), L-viitteet.
- `S0-S1-aineistorekisteri.md` §5: puuttuvat paikalliset tuntisarjat (Haapaniemi 2/3, sähkökattila, lämpöakku,
  varalämpökeskukset, polttoainevarastot, menolämpötila); ei julkisina. Tietopyyntöjä ei lähetetä (valvoja).
- Kysyntämoduuli tarvitsee täyden kalibrointivuoden tuntilämpötilat (8 760/8 784 h). `itameri_lampotila` alkaa
  10/2025; ERA5-reitti kattaa täyden vuoden yhdellä kutsulla.
- Hinta: ENTSO-E FI day-ahead, 15 min 1.10.2025 alkaen.
- Vertailu: Fingrid DS 201 (kaukolämpö-CHP, 3 min), valtakunnallinen.

## 9. Avoimet kysymykset arkkitehdille

1. Kattaako moduuli kaikki ACI:n proxyt vai vain TN-025:n käyttämät?
2. Mihin hakuloki kirjoitetaan, kun haku tehdään työtilasta eikä Actionsista?
3. Miten rajatun lähteen (UMM) haku kirjataan niin, ettei sisältöä vuoda?
4. Miten opas pysyy ajan tasalla, kun proxyn reitit muuttuvat (proxyjen omat README:t vs tämä hakemisto)?
5. Lasketaanko ERA5 (malliaineisto) ja FMI (havainto) samaksi suureeksi vai eri provenienssiluokiksi?
