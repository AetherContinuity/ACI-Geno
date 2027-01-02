# ACI:n proxyopas

Käyttömenettely ja havaitut ansat ACI:n Cloudflare Worker -proxyille (tieto/CONTRACT.md §7).
Proxyjen omat README:t ovat reittien ensisijainen lähde; tämä opas kertoo, miten niitä käytetään
säästeliäästi ja mitä on todettu. Päivämäärät ovat havaintopäiviä, eivät takuita.

**Ennen jokaista hakua**
1. Katso `tieto/loki/haut.jsonl` ja kortin kohta 8: onko sama data jo haettu tai commitoitu?
2. Yksi hakija kerrallaan. Raskaan haun tekee yksi istunto, muut lukevat tuloksen.
3. Ei raskaita hakuja kuun ensimmäisenä UTC-vuorokautena (kaappausikkuna, sääntö S-04).
4. Kirjaa haku heti lokiin, myös epäonnistunut, ja aja `python3 tieto/tools/validoi_tieto.py --repo-juuri .`.

Kaikki proxyt ovat osoitteessa `https://<nimi>.ruotsalainen-marko.workers.dev`, repo
`AetherContinuity/<nimi>`, käyttöönotto Cloudflaren Git-integraatiolla mainista. Kaikki haut tulevat
samasta Workerista: kohde näkee yhden hakijan, ei istuntoja.

Lähde, ellei toisin mainita: `tieto/LAHTOAINEISTO.md` (2.12.2026), joka kokoaa Claude-istuntojen
havainnot 29.8.–2.12.2026.

## aci-fingrid-proxy

### 1. Tila ja todennettu ajankohta
Käytössä. Parametrit todettu 29.8.2026; 400 rivin katto ja `page`-parametrin ohitus todettu 21.9.2026.

### 2. Lähteet ja käyttöympäristö
Fingridin avoin data. Työtila ja Actions.

### 3. Omat lähdemateriaalit
Repo `AetherContinuity/aci-fingrid-proxy`.

### 4. Reitit, parametrit ja metodit
GET, parametrit `ds` (datasetti), `start` ja `end` (ISO 8601, Z), `size` (rivimäärä).
Datasetit TN-025:lle: 124 kulutus 15 min, 74 tuotanto, 75 tuuli 15 min, 201 kaukolämpö-CHP 3 min,
202 teollisuus-CHP 3 min, 30 P1 pohjois–etelä 1 min, 31 FI–SE1, 140 FI–EE.

### 5. Vastauksen tarkistus ja hiljaiset ansat
- `startTime`/`endTime` ohitetaan ja palautetaan tuore data: oikeat nimet ovat `start`/`end`.
- `pageSize`, `perPage`, `limit`, `count`, `rows` ohitetaan; ilman `size`a tulee yksi piste.
- Enintään 400 riviä per kutsu; `page` ei välity.
- 429 palautuu HTTP 200:lla viestinä `{"error":"Fingrid returned 429"}`: tarkista runko.
  Lokiin `runko=lahde_virhe`, `virhe_luokka=fingrid-429`.
- **Pythonin oletus-User-Agent (`Python-urllib/…`) saa 403:n** (14.12.2026); curl toimii. Aseta oma User-Agent,
  esim. `aci-geno-tutkimus/1` (`tieto/analyysit/dsr-2026/hae.py`).
- **DS 105 (spot) palauttaa vakionollaa** oikeilla aikaleimoilla (4.9.2026). Hinta ENTSO-E:stä.
- Rivit tulevat uusin ensin.
- 15 min resoluutio alkoi 13.6.2023; vanhempi historia tunneittain.

### 6. Säästeliäs käyttö
- Viipaleet `size` ≤ 380 (S-06).
- Peräkkäin, ei rinnakkain; vähintään 1,8 s edellisen haun lopusta (S-07). Rinnakkaiset kutsut
  laukaisivat 429:n heti (11.9.2026).
- Virheen jälkeen backoff 6–8 s, enintään kolme yritystä (S-08).
- Monivuotiset historiahaut eivät toimi proxyn kautta (18.11.2026); pitkät jaksot ladataan
  CSV:nä data.fingrid.fi:stä.

### 7. Käyttöehdot ja julkaisu
Fingridin lähde- ja lisenssiviite säilytetään jatkojalostetussa aineistossa (sopimus §6).

### 8. Olemassa olevat työkalut ja valmiit tulokset
- SM-020: 1.1.2025–23.8.2026 (14 400 h), DS 124/74/75/60/89/180/187/194/30/142.
- ogas3 `tools/sarjakeruu.py` → `data/sarjat/`; `tools/wem_tallenne.py` → `data/wem-tallenne/`;
  `tools/wem_lopputulos.py`, `tools/datavahti.py`.

### 9. Provenienssi ja syötekerros
Fingridin mittaus- ja arvioaineistoa; osa tuotannosta arvioidaan (`S0-S1-aineistorekisteri.md` §2).

### 10. Tuntemattomat ja muutoshistoria
- Ristiriita 11.9. ja 29.8. välillä (`size` 20 000 vs 400) ratkaistu 21.9.2026: 400 on katto.
- Proxyn README:tä ei ole tarkistettu tätä opasta varten.

## aci-entsoe-proxy

### 1. Tila ja todennettu ajankohta
Käytössä. Olemassaolo ja repo kirjattu 30.11.2026.

### 2. Lähteet ja käyttöympäristö
ENTSO-E Transparency Platform. Työtila ja Actions.

### 3. Omat lähdemateriaalit
Repo `AetherContinuity/aci-entsoe-proxy`.

### 4. Reitit, parametrit ja metodit
`/day-ahead-price?bzn=FI&periodStart=YYYY-MM-DDTHH:MMZ&periodEnd=…`. A80/A78-katkoreitit käytössä
ogas3:ssa (`tools/itameri_katkot.py`); niiden parametreja ei dokumentoitu lähtöaineistossa.
`/load`, `/generation-by-type` ja `/cross-border-flow`: aika muodossa `YYYY-MM-DDTHH:MM:SSZ`, enintään 15 vrk kerrallaan käytössä
(`tieto/analyysit/wem-seuranta/se1_tase.py`, 31.12.2026). Vasteaika vaihtelee: 2.1.2027 noin 15 s pyyntöä kohden, kahden vuoden sarja 12–15 min.

### 5. Vastauksen tarkistus ja hiljaiset ansat
FI day-ahead on 15 min MTU 1.10.2025 alkaen, aiemmin 60 min. Sarjan resoluutio tarkistetaan.

### 6. Säästeliäs käyttö
ei dokumentoitu lähtöaineistossa.

### 7. Käyttöehdot ja julkaisu
ei dokumentoitu lähtöaineistossa.

### 8. Olemassa olevat työkalut ja valmiit tulokset
ogas3 `tools/itameri.py`, `tools/itameri_katkot.py`, `tools/itameri_tuotanto.py`, `tools/frg_hinnat.py`
→ `data/itameri/`. SM-020: ENTSO-E day-ahead FI/SE1/SE3/EE.

### 9. Provenienssi ja syötekerros
Markkinahinta ei ole paikallinen siirtohinta eikä toimijan toteutunut hankintahinta (`S0-S1-aineistorekisteri.md` §2).

### 10. Tuntemattomat ja muutoshistoria
Rajat, lisenssi ja virhekäyttäytyminen tarkistamatta.

## aci-pxweb-proxy

### 1. Tila ja todennettu ajankohta
Käytössä. Rajapinta todettu 31.8.2026.

### 2. Lähteet ja käyttöympäristö
Tilastokeskus StatFin, Verohallinto. Työtila ja Actions.

### 3. Omat lähdemateriaalit
Repo `AetherContinuity/aci-pxweb-proxy`.

### 4. Reitit, parametrit ja metodit
`up=statfin|vero`, `p=<tietokantapolku>`. GET palauttaa metatiedot, POST (PxWeb-kyselyrunko) datan.

### 5. Vastauksen tarkistus ja hiljaiset ansat
- json-stat2:n `dimension[k].category.index` on sanakirja koodi→sijainti, ei lista: listana luettuna
  rivit nimetään väärin ilman virhettä.
- Muuttujakoodit muuttuivat 8.6.2026; verkosta löytyvät esimerkit ovat vanhentuneita.

### 6. Säästeliäs käyttö
Aina GET ensin, sitten rajattu POST. Tyhjä `query` hylätään (300 000 solun raja).

### 7. Käyttöehdot ja julkaisu
ei dokumentoitu lähtöaineistossa.

### 8. Olemassa olevat työkalut ja valmiit tulokset
ei dokumentoitu lähtöaineistossa.

### 9. Provenienssi ja syötekerros
Tilastoaineisto; luokka tapauskohtaisesti.

### 10. Tuntemattomat ja muutoshistoria
Lisenssiviite tarkistamatta.

## aci-policy-proxy

### 1. Tila ja todennettu ajankohta
Käytössä. Reitit todettu 1.9.–17.11.2026.

### 2. Lähteet ja käyttöympäristö
Hankeikkuna v2, Eduskunta v1, Finlex, Digitraffic (`?meri=`). Työtila ja Actions.

### 3. Omat lähdemateriaalit
Repo `AetherContinuity/aci-policy-proxy`.

### 4. Reitit, parametrit ja metodit
`?hi=`, `?hi_since=`, `?asia=`, `?votes=`, `?fx=`, `?doc=`, `?meri=`, `?edk_search=`, `?dyn=`. `?hi=kohteet/haku` on POST.
- **Asiakirjan koko teksti:** `?edk_search=` JSONilla `{"category":"asiakirja","maxResults":2,"startFromIndex":0,"expression":{"and":[{"property":"eduskuntatunnus","match":"HE 354/2026 vp"}]}}` palauttaa `results[].asiakirja.fullText` (HE 354/2026 vp: 454 000 merkkiä, 14.12.2026). Vain `asiakirja` kelpaa kategoriaksi; `vaskiasiakirja`, `dokumentti` ja `valtiopaivaasiakirja` antavat 400. eduskunta.fi:n PDF-osoite palauttaa Actionsille sivuston HTML-kuoren, ja valtioneuvosto.fi sekä tem.fi palauttavat Actionsille 403:n (14.12.2026).
- **Kuopion Dynasty:** `?dyn=meeting_handlers | meetings&dynid=<toimielin> | meeting&dynid=<kokous> | meetingitem&dynid=<kokous>-<asia> | rss/meetingitems&show=100`, välimuisti 15 min. Käytä tätä ennen WebFetchiä tai Actions-hakua.

### 5. Vastauksen tarkistus ja hiljaiset ansat
- Hankeikkunan `kohteet/haku`: tuntematon hakukenttä ohitetaan ja koko korpus palautuu; vain `teksti` suodattaa.
- Tulokset ovat sisäkkäisiä (`kohde.tunnus`, ei juuressa).
- Eduskunnan `search` järjestää eikä suodata: `?asia=` palauttaa parhaan osuman, vaikka pyydettyä ei ole.
  Palautettua tunnusta verrataan pyydettyyn. Sama koskee `?edk_search=`-asiakirjahakua: tarkista `asiakirja.eduskuntatunnus`.
- Finlexin `?fx=akn/fi/doc/government-proposal/<v>/<n>/fin@` palauttaa 404, kunnes Finlex on julkaissut HE:n (HE 354/2026: 404 vielä 14.12.2026, HE 350/2026: 200).

### 6. Säästeliäs käyttö
Kuukausikaappaus (ogas3 `monthly-snapshot.yml`) hakee Hankeikkunan; muut lukevat commitoidun tuloksen.

### 7. Käyttöehdot ja julkaisu
Hankeikkuna CC BY 4.0, lähdeviite säilytetään. Digitraffic talvimerenkulku: julkaistaan vain koosteet
merialue × kuukausi; ei alusten tai murtajien tunnisteita, sijainteja eikä yksittäisiä tapahtumia.

### 8. Olemassa olevat työkalut ja valmiit tulokset
ogas3 `snapshots/<kk>.json` (`queries[].error` kertoo lähdevirheet); `tools/talvimeri.py` → `data/talvimeri/`.

### 9. Provenienssi ja syötekerros
Hankeikkuna on ministeriöiden itse raportoimaa prosessidataa; Eduskunta ja Finlex ovat tapahtumia ja säädöksiä.

### 10. Tuntemattomat ja muutoshistoria
Proxyn README:tä ei ole tarkistettu tätä opasta varten.

## aci-ecb-proxy

### 1. Tila ja todennettu ajankohta
Käytössä. Reitit todettu 1.–3.9.2026.

### 2. Lähteet ja käyttöympäristö
Eurostat-korot, ECB SDMX, Valtiokonttori, Suomen Pankki. Työtila ja Actions.

### 3. Omat lähdemateriaalit
Repo `AetherContinuity/aci-ecb-proxy`.

### 4. Reitit, parametrit ja metodit
`series=`, `?ecb=`, `?vk=`, `?vkdebt=`, `?vkapi=`, `?bof=`.

### 5. Vastauksen tarkistus ja hiljaiset ansat
Valtiokonttori: `momentti` muodossa `27.01.29.`; muut muodot palauttavat tyhjää ilman virhettä.
Yli 3 vuoden ikkuna palauttaa tyhjää.

### 6. Säästeliäs käyttö
Pitkät sarjat 3 vuoden ikkunoina.

### 7. Käyttöehdot ja julkaisu
Valtiokonttori CC BY 4.0, lähdeviite säilytetään.

### 8. Olemassa olevat työkalut ja valmiit tulokset
ei dokumentoitu lähtöaineistossa.

### 9. Provenienssi ja syötekerros
Viranomaisaineisto; luokka tapauskohtaisesti.

### 10. Tuntemattomat ja muutoshistoria
Cache API ei toimi `*.workers.dev`:ssä (3.9.2026); välimuisti vaatisi Workers Cachen.

## aci-yva-proxy

### 1. Tila ja todennettu ajankohta
Käytössä. Todettu 9.9.2026. O–Ö-hakemisto palautti 406:n 2.12.2026, kun neljä istuntoa haki saman Workerin kautta.

### 2. Lähteet ja käyttöympäristö
ymparisto.fi YVA-hankkeet (HTML-jäsennin). Työtila ja Actions.

### 3. Omat lähdemateriaalit
Repo `AetherContinuity/aci-yva-proxy`.

### 4. Reitit, parametrit ja metodit
`?index=`, `?filter=`, `?project=`.

### 5. Vastauksen tarkistus ja hiljaiset ansat
HTML-jäsennin, ei API: sivun muutos voi muuttaa tulosta ilman virhettä.

### 6. Säästeliäs käyttö
Yksi hakija kerrallaan. Indeksin hakee ogas3:n kaappaus; muut lukevat `snapshots/yva-rekisteri.json`.

### 7. Käyttöehdot ja julkaisu
ei dokumentoitu lähtöaineistossa.

### 8. Olemassa olevat työkalut ja valmiit tulokset
ogas3 `snapshots/yva-rekisteri.json`.

### 9. Provenienssi ja syötekerros
Hankeilmoitukset; luokka tapauskohtaisesti.

### 10. Tuntemattomat ja muutoshistoria
406 2.12.2026: lähde rajoitti saman Workerin rinnakkaisia hakuja.

## aci-avoimuus-proxy

### 1. Tila ja todennettu ajankohta
Käytössä. Todettu 11.9.2026.

### 2. Lähteet ja käyttöympäristö
VTV Avoimuusrekisteri. Työtila ja Actions.

### 3. Omat lähdemateriaalit
Repo `AetherContinuity/aci-avoimuus-proxy`.

### 4. Reitit, parametrit ja metodit
`?spec=`, `?r=terms_all`, `?term_route=`, `?report=`. Polku `open-data-` väliviivalla.

### 5. Vastauksen tarkistus ja hiljaiset ansat
403 ja 429 ovat volyymirajoja, eivät tavallisia virheitä.

### 6. Säästeliäs käyttö
- 403 tai 429: lopeta, ei uutta yritystä (S-13).
- Kevyt käyttö; ei raskaita hakuja (S-12). Sama tulos käytetään uudelleen 30 vrk.
- Ensin VTV:n valmiit koosteet (`?report=`), sitten jaksohaku.
- Workerissa kaikki tulee yhdestä IP:stä: väärinkäyttö sulkee pääsyn kaikilta.

### 7. Käyttöehdot ja julkaisu
VTV:n ehdot: kevyt käyttö, palvelu voi rajata yksittäisen käyttäjän.

### 8. Olemassa olevat työkalut ja valmiit tulokset
ei dokumentoitu lähtöaineistossa.

### 9. Provenienssi ja syötekerros
Ilmoitusperusteinen rekisteri.

### 10. Tuntemattomat ja muutoshistoria
Massahakureitti poistettu (11.9.2026).

## aci-nve-proxy

### 1. Tila ja todennettu ajankohta
Käytössä. `/era5/hourly` todettu 24.9.2026 ja 2.12.2026 (Kuopio 62,89 N / 27,68 E, HTTP 200, 48 tuntia).

### 2. Lähteet ja käyttöympäristö
NVE, SYKE Hydrologiarajapinta, Open-Meteon historiallinen arkisto. Työtila ja Actions.

### 3. Omat lähdemateriaalit
Repo `AetherContinuity/aci-nve-proxy`, `worker.js` (`handleERA5Hourly`).

### 4. Reitit, parametrit ja metodit
`/syke`, `/era5`, `/era5/hourly?lat=&lng=&start=YYYY-MM-DD&end=YYYY-MM-DD`.
Todettu `worker.js`:stä 2.12.2026:
- `start` ja `end` ovat päivämääriä; `end` on **sisältyvä** päivä (2024-12-31…2025-01-01 → 48 tuntia).
- Proxy pyytää `timezone=UTC`; aikaleimat ovat UTC:tä ilman Z-merkkiä.
- Raja `(end − start) ≤ 400` vrk; lat 55–72, lng 15–35.
- Vastaus: `source`, `lat`, `lng`, `start`, `end`, `n`, `time[]`, `temperature_2m[]`.

### 5. Vastauksen tarkistus ja hiljaiset ansat
- `n` verrataan odotettuun tuntimäärään; `temperature_2m` voi sisältää `null`-arvoja, jotka hylätään.
- **Sarja ei ole puhdasta ERA5:ttä.** Proxy ei anna `models`-parametria, joten Open-Meteo käyttää
  oletusyhdistelmää (ERA5, ERA5-Land, ECMWF IFS 9 km vuodesta 2017). Vastauksen `source`-teksti
  "ERA5 via Open-Meteo archive" on epätarkka.

### 6. Säästeliäs käyttö
Täysi vuosi yhdellä kutsulla. Validaattori laskee ikkunan sisältyvästä `end`-päivästä, joten se on
yhden päivän proxya tiukempi (S-11).

### 7. Käyttöehdot ja julkaisu
Open-Meteo: CC BY 4.0, lähdeviite "Weather data by Open-Meteo.com" (open-meteo.com/en/licence).
ERA5: Copernicus C3S, CC BY 4.0, "Generated using Copernicus Climate Change Service data".
Open-Meteon ilmainen rajapinta on ei-kaupalliseen käyttöön.

### 8. Olemassa olevat työkalut ja valmiit tulokset
`tieto/tools/era5_tuntisarja.py` + workflow `tieto-lampotila`. ogas3 `tools/itameri_lampotila.py`
hakee Open-Meteon ja FMI:n suoraan Actionsista (`data/itameri/lampotila-2025-2027.json`, 10/2025 alkaen).

### 9. Provenienssi ja syötekerros
Reanalyysi/analyysi, ei asemahavainto. Kuopion paikallisen lämpötilan sijaisena luokka A,
`korvaa_paikallisen_havainnon=true` (sopimus §10, kysymys 5).

### 10. Tuntemattomat ja muutoshistoria
- 12.3 (24.9.2026) lisäsi `/era5/hourly`.
- Mallisekoitus kirjattu 2.12.2026.

## aci-corine-proxy

### 1. Tila ja todennettu ajankohta
Käytössä BEM:ssä. Todettu 22.9.2026.

### 2. Lähteet ja käyttöympäristö
Sentinel Hub Statistical API (CDSE). Työtila ja Actions.

### 3. Omat lähdemateriaalit
Repo `AetherContinuity/aci-corine-proxy`.

### 4. Reitit, parametrit ja metodit
CORINE, NDVI, MNDWI, NDCI; `?polygon=`.

### 5. Vastauksen tarkistus ja hiljaiset ansat
ei dokumentoitu lähtöaineistossa.

### 6. Säästeliäs käyttö
ei dokumentoitu lähtöaineistossa.

### 7. Käyttöehdot ja julkaisu
ei dokumentoitu lähtöaineistossa.

### 8. Olemassa olevat työkalut ja valmiit tulokset
ei dokumentoitu lähtöaineistossa.

### 9. Provenienssi ja syötekerros
Kaukokartoitusjohdannaiset; ei TN-025:n käytössä.

### 10. Tuntemattomat ja muutoshistoria
Ei TN-025:n tarve.

## aci-metsa-proxy

### 1. Tila ja todennettu ajankohta
Käytössä BEM:ssä. Todettu 21.9.2026.

### 2. Lähteet ja käyttöympäristö
Metsäkeskus WFS, Sentinel-2 (Earth Search), Ryhti, Ruokavirasto. Työtila ja Actions.

### 3. Omat lähdemateriaalit
Repo `AetherContinuity/aci-metsa-proxy`.

### 4. Reitit, parametrit ja metodit
`?typeName=`, `props=`, `src=`.

### 5. Vastauksen tarkistus ja hiljaiset ansat
ei dokumentoitu lähtöaineistossa.

### 6. Säästeliäs käyttö
`props=` rajaa kentät ja jättää geometrian pois.

### 7. Käyttöehdot ja julkaisu
ei dokumentoitu lähtöaineistossa.

### 8. Olemassa olevat työkalut ja valmiit tulokset
ei dokumentoitu lähtöaineistossa.

### 9. Provenienssi ja syötekerros
Viranomaisrekisterit ja kaukokartoitus; ei TN-025:n käytössä.

### 10. Tuntemattomat ja muutoshistoria
Ei TN-025:n tarve.

## aci-baltic-proxy

### 1. Tila ja todennettu ajankohta
Puutteellinen kortti. Käyttöönotto 3.11.2026; reittejä ei dokumentoitu lähtöaineistossa.
Ei uusia moduulin hakuja ennen kuin kohdat 4–7 on täytetty.

### 2. Lähteet ja käyttöympäristö
Elering, ENTSOG. Käyttöympäristö katalogissa tyhjä, kunnes kortti on täydennetty.

### 3. Omat lähdemateriaalit
Repo `AetherContinuity/aci-baltic-proxy`.

### 4. Reitit, parametrit ja metodit
ei dokumentoitu lähtöaineistossa.

### 5. Vastauksen tarkistus ja hiljaiset ansat
ei dokumentoitu lähtöaineistossa.

### 6. Säästeliäs käyttö
ei dokumentoitu lähtöaineistossa.

### 7. Käyttöehdot ja julkaisu
ei dokumentoitu lähtöaineistossa.

### 8. Olemassa olevat työkalut ja valmiit tulokset
ogas3 `tools/btd.py` → `data/btd/`.

### 9. Provenienssi ja syötekerros
ei dokumentoitu lähtöaineistossa.

### 10. Tuntemattomat ja muutoshistoria
Kortti täydennetään proxyn README:stä ja `btd.py`:stä erillisessä PR:ssä.

## aci-transmission-proxy

### 1. Tila ja todennettu ajankohta
Puutteellinen kortti. Reittejä ei dokumentoitu lähtöaineistossa. Ei uusia moduulin hakuja ennen täydennystä.

### 2. Lähteet ja käyttöympäristö
ei dokumentoitu lähtöaineistossa. Käyttöympäristö katalogissa tyhjä.

### 3. Omat lähdemateriaalit
Repo `AetherContinuity/aci-transmission-proxy`.

### 4. Reitit, parametrit ja metodit
ei dokumentoitu lähtöaineistossa.

### 5. Vastauksen tarkistus ja hiljaiset ansat
ei dokumentoitu lähtöaineistossa.

### 6. Säästeliäs käyttö
ei dokumentoitu lähtöaineistossa.

### 7. Käyttöehdot ja julkaisu
ei dokumentoitu lähtöaineistossa.

### 8. Olemassa olevat työkalut ja valmiit tulokset
ei dokumentoitu lähtöaineistossa.

### 9. Provenienssi ja syötekerros
ei dokumentoitu lähtöaineistossa.

### 10. Tuntemattomat ja muutoshistoria
Kortti täydennetään proxyn README:stä erillisessä PR:ssä.
## fmi-wfs

### 1. Tila ja todennettu ajankohta
Suora FMI:n avoimen datan WFS 2.0.0 -haku. Tässä toteutuksessa asema on Kuopio Savilahti, fmisid 101586. Koodin synteettiset testit eivät vielä todista oikean lähdevastauksen rakennetta tai haun onnistumista.

### 2. Lähteet ja käyttöympäristö
Ilmatieteen laitoksen avoin data, https://opendata.fmi.fi/wfs. Haku tehdään GitHub Actionsista; työtilan suoraa verkkoyhteyttä ei oleteta.

### 3. Omat lähdemateriaalit
OGAS3:n tools/itameri_lampotila.py on olemassa oleva vertailutoteutus. TN-025:n erillinen toteutus: tieto/tools/fmi_savilahti.py.

### 4. Reitit, parametrit ja metodit
GET, WFS 2.0.0, request=getFeature, storedquery_id=fmi::observations::weather::hourly::simple, fmisid=101586, parameters=TA_PT1H_AVG. Aseman tunniste tarkistetaan erillisellä fmi::ef::stations-stored queryllä. Havaintojakso haetaan peräkkäisinä enintään seitsemän vuorokauden paloina.

### 5. Vastauksen tarkistus ja hiljaiset ansat
Asemarekisterin vastauksen on yksikäsitteisesti yhdistettävä tunniste 101586 nimeen, jossa esiintyy Savilahti. Havaintorivien on sisällettävä BsWfsElement, tasatunnin UTC Time ja ParameterValue; ParameterName, jos mukana, on oltava TA_PT1H_AVG. FMI:n tunnin keskiarvon aikaleima on tunnin loppu ja siirretään tunnin alkuun. Duplikaatit, väärä suure, virheellinen aikaleima ja jakson ulkopuoliset arvot hylätään. Tyhjät ja NaN-arvot jäävät aukoiksi.

### 6. Säästeliäs käyttö
Yksi pyyntö kerrallaan, seitsemän vuorokauden jaksot, 0,5 sekunnin tauko jaksojen välissä. Ei rinnakkaisia pyyntöjä. Workflow'n concurrency-ryhmä estää saman workflow'n rinnakkaisajot.

### 7. Käyttöehdot ja julkaisu
Lähtöaineiston mukaan FMI:n avoimen datan lisenssi on CC BY 4.0. Julkaistavaan manifestiin tallennetaan lähde, asema, suure ja lisenssiattribuutio. Lisenssimerkintä ei yksin todista aineiston eheyttä tai paikallista edustavuutta.

### 8. Olemassa olevat työkalut ja valmiit tulokset
OGAS3:n tools/itameri_lampotila.py kerää useita FMI-asemia, mukaan lukien Savilahden. Sen tallennettu sarja alkaa lokakuusta 2025 eikä kata vuoden 2024 kalibrointivuotta.

### 9. Provenienssi ja syötekerros
FMI-aseman tuntihavainto merkitään aineistolaji=havainto, luokka=O. Aseman mittaus ei yksin osoita koko kaukolämpöalueen lämpötilan edustavuutta. Havaintovastauksen rivit eivät välttämättä toista fmisid-tunnistetta; asema tarkistetaan erillisestä asemarekisteristä ja fmisid lähetetään jokaisessa havaintopyynnössä. Sarjaa ei yhdistetä ERA5-reanalyysiin.

### 10. Tuntemattomat ja muutoshistoria
Oikean WFS-vastauksen rakennetta ja vuoden 2024 saatavuutta ei ole vielä varmennettu Actions-ajolla. Jos lähdevastaus poikkeaa synteettisesti testatusta muodosta, haku pysähtyy eikä dataa hyväksytä. Päivitä tämä kortti, jos lähteen käyttäytyminen osoittautuu erilaiseksi.

## kuopio-dynasty

### 1. Tila ja todennettu ajankohta
Suora haku Kuopion kaupungin Dynasty-kokousjärjestelmästä (kuopio.oncloudos.com) GitHub Actionsista. Todennettu 8.12.2026, ogas3-ajo 48052975939: 282 kokousta, 292 pyyntöä, ei 403- tai 429-vastauksia.

### 2. Lähteet ja käyttöympäristö
https://kuopio.oncloudos.com/cgi/DREQUEST.PHP, sivut meeting_frames → meetings → meeting → meetingitem. Vain Actionsista; työtilasta ei testattu.

### 3. Omat lähdemateriaalit
ogas3 tools/eu_avustukset.py, workflow eu-avustukset.

### 4. Reitit, parametrit ja metodit
GET, `page=<sivu>&id=<tunnus>`. Linkit ovat yksinkertaisissa lainausmerkeissä, ja pykälän otsikko on aria-label-attribuutissa.

### 5. Vastauksen tarkistus ja hiljaiset ansat
Kaksoislainausmerkkejä olettava jäsennin palauttaa nolla osumaa ilman virhettä (ogas3-ajo 48052613467). Toimielinkohtaiset luettelot ulottuvat vain kuluvaan ja edelliseen vuoteen, joten haku on alaraja. Kuopion Energian omat päätökset eivät ole Dynastyssä.

### 6. Säästeliäs käyttö
1,5 sekunnin väli pyyntöjen välissä, enintään 600 pyyntöä ajossa, ei rinnakkaisia pyyntöjä.

### 7. Käyttöehdot ja julkaisu
Julkiset pöytäkirjat. Tulokseen tallennetaan vain pykäläotsikot ja tunnukset, ei henkilönimiä.

### 8. Olemassa olevat työkalut ja valmiit tulokset
ogas3 data/eu-avustukset/tulos.json ja dynasty-raw/.

### 9. Provenienssi ja syötekerros
Pykäläotsikko on havainto (O). Sen tulkinta EU-hakemukseksi on luokiteltu käsin.

### 10. Tuntemattomat ja muutoshistoria
Liitteitä ja päätöstekstejä ei haeta. 8.12.2026: ensimmäinen kortti.

## syke-prtr

### 1. Tila ja todennettu ajankohta
SYKEn PRTR-rajapinta (E-PRTR:n Suomen data). Todennettu 8.12.2026, ogas3-ajot 48114579521 ja 48118250459.

### 2. Lähteet ja käyttöympäristö
https://syke-prtr-fastapi-d-cont.azurewebsites.net/api/v1. Vain Actionsista; työtilan agenttiproxy hylkää yhteyden.

### 3. Omat lähdemateriaalit
ogas3 tools/prtr.py, workflow prtr. Rajapinnan lähdekoodi: github.com/sykefi/prtr (api/main.py).

### 4. Reitit, parametrit ja metodit
GET `/prtr-metadata`, `/facilities?name_search_str=&placename=&limit=`, `/releases?facility_id=&pollutant_code=&reporting_year=&limit=`.

### 5. Vastauksen tarkistus ja hiljaiset ansat
Laitos voi olla rekisterissä ilman CO₂-rivejä (Haapaniemi 0000003158: vain NOx, As, Zn). Tyhjä releases-vastaus ei tarkoita nollapäästöä. Biogeeninen CO₂ lasketaan erotuksena CO2 − CO2EXCLBIOMASS.

### 6. Säästeliäs käyttö
Yksi pyyntö kerrallaan, sekunnin väli.

### 7. Käyttöehdot ja julkaisu
Julkinen E-PRTR-data, julkaistavissa lähdeviittein.

### 8. Olemassa olevat työkalut ja valmiit tulokset
ogas3 data/prtr/tulos.json ja HAVAINNOT.md.

### 9. Provenienssi ja syötekerros
Laitoksen raportoima vuosipäästö (O). Rajapinnan tiedot ovat vuosilta 2017–2024.

### 10. Tuntemattomat ja muutoshistoria
Rajapinta on SYKEn kehitysversio (d-cont). 8.12.2026: ensimmäinen kortti.

## kohesio

### 1. Tila ja todennettu ajankohta
EU:n Kohesio-rajapinta. 8.12.2026 ogas3-ajo 48052613467 sai vastauksen 403. Estoa ei kierretty.

### 2. Lähteet ja käyttöympäristö
kohesio.ec.europa.eu. Actionsista 403. Työtilasta ei testattu.

### 3. Omat lähdemateriaalit
ogas3 tools/eu_avustukset.py, käyttämätön kohesio()-funktio.

### 4. Reitit, parametrit ja metodit
Ei toimivaa reittiä. Julkinen maakohtainen lataus (FI-latest.csv) on laillinen vaihtoehto, mutta sen suoraa osoitetta ei ole selvitetty.

### 5. Vastauksen tarkistus ja hiljaiset ansat
403 on lopetus. Käyttäjäagentin vaihtaminen eston kiertämiseksi on kielletty.

### 6. Säästeliäs käyttö
Ei hakuja ennen kuin julkinen latausosoite tunnetaan.

### 7. Käyttöehdot ja julkaisu
Selvittämättä.

### 8. Olemassa olevat työkalut ja valmiit tulokset
Ei tuloksia.

### 9. Provenienssi ja syötekerros
Ei käytössä.

### 10. Tuntemattomat ja muutoshistoria
8.12.2026: ensimmäinen kortti.
