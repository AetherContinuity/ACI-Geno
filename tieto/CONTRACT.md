# Tietomoduuli — rajapinta v0.1.1

**Tila:** normatiivinen rakennussopimus kierrokselle 3.  
**Rakentaja:** Claude. **Tarkastaja:** ChatGPT. **Valvoja:** Marko.  
**Rajapinnan omistaja:** Kimi. Rakentaja ei muuta tätä sopimusta. Ristiriita tai mahdottomuus kirjataan PR:ään kohtana **Sopimuspoikkeama**; sitä ei korjata hiljaa toteutuksessa.

Viittaukset lähtöaineistoon on tehty sen pyydössä näkyviin §-kohtiin, koska aineistossa ei ole rivinumeroita. Validointityökalun ja testien virheviittaukset sen sijaan sisältävät tiedoston ja rivinumeron.

Määritelmät:

- **on pakollista / ei saa** = hyväksymisen edellytys;
- **ihmistarkastus** = kone voi tarkistaa merkinnän olemassaolon, mutta ei sen totuudenmukaisuutta;
- **[A]** = arkkitehdin tekemä oletus tai lähtöaineistoa tiukempi menettelyvalinta;
- **[?]** = valvojan ratkaistava kysymys, lueteltu myös dokumentin lopussa.

## 1. Rajaus ja suhde olemassa olevaan rekisteriin

### 1.1 Moduuli on

1. Proxyjen ja Actions-suorahakujen **käyttöopas sekä hakujen jäljitettävyysrekisteri**.
2. Yhteinen, koneluettava hakulokiskeema ja siihen liittyvä validointityökalu.
3. Säästeliään käytön ja julkaisurajojen tarkistettava menettely.
4. Ohut, eksplisiittinen syötekerros julkisista tai julkaistavista aineistoista.
5. Ensimmäinen vertikaali viipale: Kuopion tuntilämpötilasarjan haku GitHub Actionsista, normalisoitu syötetiedosto, metatiedot ja hakulokimerkintä.

Moduuli kattaa hakukohteiden **katalogina kaikki lähtöaineiston §2:ssa nimetyt 12 proxya**. Koneelliset erikoissäännöt toteutetaan vain niille kohteille, joihin lähtöaineisto antaa riittävät faktat. Tämä ei tarkoita, että jokaiselle proxylle keksitään puuttuvat reitit tai parametrit.

### 1.2 Moduuli ei ole

- uusi proxy, välimuistipalvelu, hakupalvelu, tietokanta tai jatkuvasti ajettava palvelu;
- olemassa olevien `ogas3`-työkalujen tai tulosten korvaus;
- paikallisten Kuopion aineistoaukkojen täyttö arvaamalla;
- tietopyyntöjen lähettämistä;
- UMM:n tai off-record-aineiston tallennus- tai jakamisympäristö;
- mallin `heat_balance`-, `demand`- tai muun laskentasopimuksen muutos;
- sähkön, CO₂/metaaniketjun tai skenaariovertailun laajennus; ne kuuluvat kierrokseen 4.

### 1.3 Suhde `S0-S1-aineistorekisteri.md`:hen

`S0-S1-aineistorekisteri.md` säilyy aineistarajoitteiden, tietoaukkojen ja S0–S1-päätelmien lähteenä. Tietomoduuli **laajentaa sitä viittauksin, ei kopioi sen taulukoita**.

Syötemanifesti voi viitata esimerkiksi rekisterin §3:een tai §5:een. Hakuloki ja manifestit lisäävät vain:

- miten ja milloin aineisto haettiin;
- mitä pyyntöä käytettiin, jos pyynnön julkaisu on sallittua;
- missä julkaistava tulos on ja mikä sen tiiviste on;
- miten aineisto on tarkastettu;
- millä provenienssilla se syötetään malliin.

Jos hakutulos ja rekisteri ovat ristiriidassa, kumpaakaan ei muuteta automaattisesti. Ristiriita kirjataan PR:ään. Lähdedata ei muuta mallin sopimusta eikä mallin sopimus lähdedataa.

## 2. Tiedostorakenne

Polut ovat suhteessa ACI-Geno-repon juureen. `tn-025-scenario-lab` on ACI-Genon alihakemisto, eikä sitä käsitellä omana repojuurenaan. `tieto/LAHTOAINEISTO.md` ja muut tässä kohdassa luetellut moduulitiedostot sijaitsevat ACI-Genon juuren alla. Validointityökalun `--repo-juuri` ja Actions-workflow’n työjuuri osoittavat tähän juureen. Olemassa olevaa `tieto/LAHTOAINEISTO.md`:tä ei kirjoiteta oppaaksi eikä hakulokiksi.

```text
tieto/
  CONTRACT.md                    # tämä sopimus
  LAHTOAINEISTO.md               # olemassa oleva lähtöaineisto, ei muuteta toteutuksessa
  PROXYOPAS.md                   # ihmisille tarkoitettu opas, rakentaja täyttää sisällön
  proxyt.json                    # koneellinen proxykatalogi ja dokumentaation tila
  hakuloki-skeema.json           # koneellinen kenttäkuvaus, versio tn025-haku/1
  loki/
    haut.jsonl                   # kanoninen julkinen hakuloki
  syotteet/
    README.md                    # syötekerroksen lyhyt käyttöohje ja rajaus
    <aineisto_id>.json           # syötemanifesti
    <aineisto_id>.csv            # manifestin osoittama julkaistava data, jos sellainen on
  tools/
    validoi_tieto.py             # ainoa pakollinen validointityökalu
    era5_tuntisarja.py           # ensimmäisen Actions-haun ohut haku- ja normalisointivaihe
  tests/
    test_validoi_tieto.py        # stdlib unittest-testit
    fixtures/                    # vain synteettisiä syötteitä
.github/
  workflows/
    tieto-lampotila.yml          # manuaalisesti käynnistettävä ensimmäinen haku
```

Vaihtoehtoiset tiedostonimet tai alihakemistot eivät ole sallittuja ilman sopimuksen muutosta.

`hakuloki-skeema.json` on tämän sopimuksen koneellinen kenttäkuvaus, ei väite täyden JSON Schema -toteutuksen tuesta. `validoi_tieto.py` lukee sen ja toteuttaa lisäksi §4–§5:n ristiinsidonnaiset säännöt. Jos kuvaus ja sopimus eroavat, toteutus ei ole hyväksyttävä.

`proxyt.json`:ssa on täsmälleen yksi alkio jokaiselle seuraavalle lähtöaineistossa nimetylle proxylle:

- `aci-fingrid-proxy`
- `aci-entsoe-proxy`
- `aci-entsoe-proxy` ei saa esiintyä kahtena korttina eikä uutena aliaksena;
- `aci-pxweb-proxy`
- `aci-policy-proxy`
- `aci-ecb-proxy`
- `aci-yva-proxy`
- `aci-avoimuus-proxy`
- `aci-nve-proxy`
- `aci-corine-proxy`
- `aci-metsa-proxy`
- `aci-baltic-proxy`
- `aci-transmission-proxy`

Edellinen luettelo sisältää tahattoman toiston korjattuna seuraavasti: katalogissa on yksi `aci-entsoe-proxy`-alkio, joten eri proxynimien kokonaismäärä on 12. Validointi hylkää kaksoiskappaleet ja tuntemattomat nimet.

`aci-transmission-proxy`:n reittitietoa ei täydennetä arvaamalla. Sen kortti merkitään puutteelliseksi, eikä sen kautta tehdä uusia moduulin hakuja ennen kuin vähimmäiskortin pakolliset käyttötiedot on täytetty. Tämä ei mitätöi mahdollisia aiemmin olemassa olevia hakuja.

## 3. Syötekerros ja ensimmäinen käyttötapaus

### 3.1 Erottelu mallista

Hakutyökalu tai workflow ei kirjoita suoraan mallin parametreja. Se tuottaa:

1. hakulokimerkinnän;
2. julkaisurajan sallimassa tapauksessa datatiedoston;
3. syötemanifestin.

Mallin käyttöön ottaminen on myöhempi, erikseen katselmoitava muutos, jossa kuluttaja valitsee `aineisto_id`:n ja manifestin SHA-256-tiivisteen. Tässä kierroksessa ei lisätä automaattista kytkentää `demand`- tai `heat_balance`-moduuleihin.

### 3.2 Kuopion lämpötilan Actions-haku

[A] Ensimmäisessä vertikaalisessa viipaleessa käytetään dokumentoitua reittiä `aci-nve-proxy/era5/hourly` ja testattuja Kuopion koordinaatteja **62,89 N / 27,68 E**. Näin sopimus ei keksi suoraa Open-Meteo-reittiä, jota lähtöaineisto ei anna. Haku tehdään Actionsista manuaalisesti käynnistettävällä workflow’lla.

Workflow’n on:

- ottanut haun `alku`- ja `loppu`-parametrit muodossa `YYYY-MM-DD`; ne tarkoittavat puoliavointa dataväliä `[alku,loppu)`, jonka loppupäivä ei sisälly hakuun. Kalibrointivuotta ei saa arvata;
- muodostanut proxypyynnön niin, että `start=alku` ja `end=loppu−1 vrk`. Molemmat proxyparametrit ovat päivämääriä `YYYY-MM-DD`, ja proxyn `end` on sisältyvä;
- tarkistanut ennen verkkokutsua, että `(loppu−alku).days` on välillä 1–400. Tämä vastaa proxyn päivämääräparametreista laskettua sisältyvää päivämäärää `end−start+1`;
- estänyt saman workflow’n rinnakkaiset ajot GitHub Actions `concurrency`-ryhmällä;
- käyttänyt vain Pythonin vakiokirjastoa haussa ja normalisoinnissa;
- pitänyt API-vastauksen raakarungon poissa Actions-lokin tulosteista;
- pysähtyneet virheeseen, jos odotettu aikaleima- tai lämpötilarakenne puuttuu;
- olla täyttämättä aukkoja interpoloimalla;
- tuottanut lokin, manifestin ja datan vain samana kokonaisuutena;
- ajanut §8.1:n `actions-ehdokas`-vaiheen validoinnin ennen artefaktin muodostamista. Ehdokasvalidointi ei ole kanonisen lokin hyväksyntä;
- kirjannut ajon yhteenvetoon CSV:n, manifestin ja ehdokasrivin SHA-256-tiivisteet (valvojan ehto 1, §4.5).

Raakavastauksen kenttänimiä ei määrätä tässä sopimuksessa, koska niitä ei ole annettu. Rakentaja saa toteuttaa jäsennimen todellisen vastauksen perusteella, mutta sen on hylättävä tuntematon rakenne äänekkäästi. Synteettinen testivastaus ei ole todiste oikean rajapinnan rakenteesta.

### 3.3 Normalisoitu CSV ja manifesti

CSV:n tunnisteet ovat täsmälleen:

```csv
aika_utc,lampotila_c
```

- `aika_utc`: RFC 3339 UTC-aikaleima, jonka lopussa on `Z`.
- `lampotila_c`: äärellinen desimaaliluku, desimaalipiste; tyhjä arvo, `NaN` ja `inf` ovat kiellettyjä.
- Rivit ovat aidosti kasvavassa aikajärjestyksessä.
- Jatkuvaksi ilmoitetussa tuntisarjassa naapuririvien erotus on täsmälleen yksi tunti.
- Aikaväli on puoliavoin `[alku_utc, loppu_utc)` eli loppuaika ei ole datarivinä.
- UTC on laskennallinen aikaleima. Paikallisaikaa ei käytetä aukkojen tai kaksoistuntien täyttämiseen.

Manifestin pakolliset kentät:

| Kenttä | Tyyppi | Vaatimus |
|---|---|---|
| `skeema` | merkkijono | vakio `tn025-syote/1` |
| `aineisto_id` | merkkijono | Koko merkkijonon on täsmättävä muotoon `^[a-z0-9][a-z0-9_-]{0,63}$`; pituus on 1–64 merkkiä. Tunniste on yksikäsitteinen ja vastaa tiedostonimeä. |
| `haku_id` | merkkijono | löytyy hakulokista |
| `data` | merkkijono tai `null` | suhteellinen tiedostonimi; ei absoluuttista polkua eikä `..`:tä |
| `sha256` | 64 heksamerkkiä tai `null` | pakollinen, jos `data` ei ole `null` |
| `suure` | merkkijono | ensimmäisessä haussa `ulkolampotila` |
| `yksikko` | merkkijono | ensimmäisessä haussa `°C` |
| `aikaleima` | merkkijono | vakio `UTC` |
| `vali_sekuntia` | kokonaisluku | tuntisarjassa `3600` |
| `alku_utc`, `loppu_utc` | aikaleima | CSV:n kattama puoliavoin väli |
| `rivit` | kokonaisluku | vähintään nolla; validaattori laskee uudelleen |
| `kattavuus` | enum | `jatkuva-vali` tai `kalibrointivuosi` |
| `provenienssi` | objekti | alla määritellyt kentät |
| `rekisteri_viite` | merkkijono | viittaus olemassa olevaan rekisteriin, ei sen kopio |
| `julkaisu` | objekti | Pakolliset kentät `luokka`, `lahdeviite` ja `lisenssi` alla kuvatulla tavalla. |

Kerääjä tarkistaa tunnisteen ennen verkkopyyntöä. Jos joko `tieto/syotteet/<aineisto_id>.csv` tai `tieto/syotteet/<aineisto_id>.json` on jo olemassa, kerääjä pysähtyy tekemättä verkkopyyntöä eikä muuta kumpaakaan tiedostoa.

`julkaisu.luokka` on jokin arvoista `julkinen`, `kooste` tai `ei-julkaistu`. `lahdeviite` on ei-tyhjä lähdeviite ja `lisenssi` ei-tyhjä lisenssi-/käyttöoikeusselvitys; pelkkä välilyöntien tai muun tyhjän merkkijonon kaltainen sisältö ei kelpaa. Jos `data` ei ole `null`, `luokka` ei saa olla `ei-julkaistu`. Ei-julkaistun aineiston selvitys voi kuvata lähteen ja sen, miksi julkaisua ei tehdä. Validaattori tarkistaa vain rakenteen ja ei-tyhjiyden, ei lisenssin, lähdeviitteen tai julkaisuoikeuden oikeellisuutta.

`provenienssi` sisältää vähintään:

```text
luokka            O, P, S, A, H tai ?
aineistolaji      havainto, reanalyysi, laskettu tai ennuste
kuvaus            ei-tyhjä merkkijono
lahde_url         julkinen lähteen viite; ei rajattua kohdetta
paikannin         asema, reitti, taulukko, tiedosto tai muu tarkentava viite
epavarmuus        erillinen kuvaus; ei saa olla upotettu pelkkään luokkakirjaimeen
korvaa_paikallisen_havainnon
                  true/false
```

Tämä lisää vain kuvailevan `aineistolaji`-kentän. Se ei lisää uusia INTERFACE-CONTRACTin tilaluokkia.

Jos `kattavuus` on `kalibrointivuosi`, jakson on oltava kokonainen UTC-kalenterivuosi ja validaattorin on laskettava odotettu tuntimäärä alusta ja lopusta. Tulos on 8 760 tai 8 784 tuntia vuodesta riippuen. Itse ilmoitettu rivimäärä ei riitä todisteeksi.

## 4. Hakuloki

### 4.1 Tiedosto ja kirjoittamistapa

Kanoninen loki on UTF-8-koodattu `tieto/loki/haut.jsonl`.

- Yksi JSON-objekti riviä kohden, yksi rivi yhtä verkkopyyntöä tai yhtä rajattua hakutapahtumaa kohden.
- Tyhjä tiedosto on kelvollinen alkutila.
- Tyhjät rivit, kommentit, JSON-taulukko koko lokina ja puuttuva lopun rivinvaihto eivät ole sallittuja.
- JSON-kaksoisavaimet, `NaN` ja äärettömät luvut hylätään.
- Tuntemattomat kentät hylätään. Näin uusi sisältökenttä ei pääse vahingossa lokiin.
- Lokin normaali muutos on uuden rivin lisääminen. Jo yhdistetyn rivin oikaisu vaatii oman PR:nsä ja perustelun; virheellistä JSON:ia ei saa jättää “historian” varjolla rikkomaan validointia.
- Rivejä ei vaadita olemaan aikajärjestyksessä. Ristiintarkistukset tehdään aikaleimoista, ei tiedoston järjestyksestä.
- `haku_id` on koko lokissa yksikäsitteinen.

Lokiin ei kirjoiteta vastausriviä, vastausotosta, raaka-URL:ia salaisuuksineen, analyysitekstiä tai aineiston data-arvoja. Julkinen pyyntö voidaan kirjata, koska se tarvitaan haun toistamisen ymmärtämiseen.

### 4.2 Yhteiset kentät

| Kenttä | Tyyppi / arvo | Pakollisuus | Kone / ihminen |
|---|---|---|---|
| `skeema` | vakio `tn025-haku/1` | aina | kone |
| `haku_id` | ei-tyhjä merkkijono | aina | kone: muoto ja uniikkius; ihminen: tunnistettavuus |
| `alku_utc`, `loppu_utc` | UTC-aikaleima, `Z` | aina | kone: syntaksi ja järjestys |
| `ymparisto` | `tyotila` tai `actions` | aina | kone |
| `tekija` | rooli tai julkinen alias | aina | kone: ei-tyhjä; ihminen: oikeellisuus |
| `laji` | `julkinen-haku`, `umm-tapahtuma` tai `johdannainen` | aina | kone |
| `ihmistarkastus` | alla kuvattu objekti | aina | rakenne kone, sisältö ihminen |

`ihmistarkastus`:

| Kenttä | Julkinen haku | UMM-tapahtuma |
|---|---|---|
| `tarkistaja` | ei-tyhjä julkinen alias | pakollinen |
| `aika_utc` | aikaleima, ei ennen `loppu_utc`:ta | sama |
| `runko_ja_ansat` | totuusarvo; onnistuneessa haussa pakollisesti `true` | pakollisesti `null` |
| `julkaisu_ja_salaisuus` | pakollisesti `true` | pakollisesti `true` |

Totuusarvo `true` on ihmisen vakuutus. Validaattori ei voi todistaa, että runko todella luettiin tai että lisenssi todella tarkistettiin.

Julkisella Actions-**ehdokasrivillä** saa olla seuraava odottava ihmistarkastus:

```json
{
  "tarkistaja": null,
  "aika_utc": null,
  "runko_ja_ansat": null,
  "julkaisu_ja_salaisuus": null
}
```

Tämä ei ole ihmistarkastus eikä ihmisen vakuutus. Automaattista rungon tai parserin tulosta ei kirjoiteta näihin kenttiin. Odottava tila hyväksytään vain §8.1:n `actions-ehdokas`-vaiheessa ja vain riville, jolla `laji=julkinen-haku` ja `ymparisto=actions`. Oletusvaiheen validointi hylkää sen. Myös osittain täytetty odottava tila hylätään. UMM-tapahtumalla ei ole julkista ehdokasartefaktia eikä tämä poikkeus koske sitä.

PR:ssä tuotoksen nähnyt ihminen täyttää lopulliset kentät. `tarkistaja` on todellisen tarkastajan julkinen alias ja `aika_utc` tarkastuksen päättymisaika, ei Actions-ajon päättymisaika. Onnistuneessa haussa `runko_ja_ansat=true` ja aina `julkaisu_ja_salaisuus=true` vasta, kun ihminen on tehnyt kyseiset tarkastukset. Jos tarkastus ei mene läpi, ehdokasta ei yhdistetä kanoniseen lokiin. Tyhjä (`null`) tarkastuskenttä tarkoittaa tarkastamatonta aineistoa, ei hyväksyntää (valvojan ehto 4).

### 4.3 `julkinen-haku`-rivin lisäkentät

Kaikki seuraavat ovat pakollisia, vaikka arvo olisi `null`:

| Kenttä | Rakenne ja merkitys |
|---|---|
| `tarkoitus` | Ei-tyhjä, julkaistava selitys siitä, miksi haku tarvitaan. |
| `kohde` | `{ "lahde": string, "proxy": string\|null }`. Proxyn on oltava katalogissa. Suorassa haussa `proxy` on `null`. |
| `pyynto` | `{ "menetelma": "GET"\|"POST"\|null, "reitti": string\|null, "parametrit": object, "post_runko": JSON\|null }`. Ei HTTP-vastauksen runkoa. |
| `yritykset` | Vähintään yksi alla kuvattu yritys. Uudelleenyritykset kuuluvat samaan riviin. |
| `tila` | `ok`, `virhe` tai `tyhja`. |
| `raskas` | Totuusarvo. Luokittelu on ihmisen päätös, koska lähtöaineisto ei anna yleistä volyymikynnystä. |
| `valmis_haku` | `{ "tarkistettu": true, "viitteet": [string], "perustelu": string }`. Viitteet voivat olla tyhjä vain, jos perustelu kertoo miksi valmista tulosta ei ole. |
| `uudelleenhaku` | `null` tai `{ "edellinen_haku_id": string, "syy": string }`. |
| `tulos` | `{ "tyyppi": "repo-polku"\|"actions-ajo"\|"ei-julkaistu", "paikannin": string\|null, "sha256": string\|null, "manifesti_sha256": string\|null }`. `manifesti_sha256` on syötemanifestin tiiviste, kun tulos on manifestin osoittama syöte (valvojan ehto 1); muuten `null`. |
| `opas_viite` | Muotoa `PROXYOPAS.md#<ankkuri>@<tarkistusviite>`. Viite voi olla commit, PR tai muu tarkastettavissa oleva versio. |
| `kuivaharjoitus` | Totuusarvo. Diagnoosi kirjataan myös tällä merkinnällä. |
| `ajotodiste` | `{ "actions_run_id": string\|null, "actions_run_attempt": integer\|null, "pr": string\|null, "ehdokas_sha256": string\|null }`. `ehdokas_sha256` on Actions-rivillä pakollinen: SHA-256 rivin kanonisesta JSON-esityksestä (avaimet järjestettynä, erottimet `,` ja `:`, UTF-8) ilman kenttiä `ihmistarkastus`, `ajotodiste.pr` ja `ajotodiste.ehdokas_sha256`. Työtilarivillä `null`. |

Yritysobjekti:

```text
jarjestys       kokonaisluku, alkaen yhdestä ja kasvava yhdellä
alku_utc        aikaleima
loppu_utc       aikaleima
http_tila       kokonaisluku 100–599 tai null, jos HTTP-tilaa ei saatu
runko           ok, lahde_virhe, tyhja tai epailyttava
virhe_luokka    null, fingrid-429 tai muu
```

`virhe_luokka` ei sisällä vapaata virherunkoa. `muu` tarkoittaa vain luokittelematonta julkista virhettä.

Ristiinsäännöt:

1. Yritysten on oltava sisällä lokirivin kokonaisvälissä eivätkä ne saa mennä päällekkäin.
2. `tila=ok` edellyttää, että viimeinen yritys on HTTP 2xx ja `runko=ok`.
3. `runko=lahde_virhe` tai `runko=epailyttava` ei voi johtaa `tila=ok`-tilaan ilman myöhempää onnistunutta yritystä.
4. HTTP 200 ei yksin osoita onnistumista.
5. `tulos.tyyppi=repo-polku` tarkoittaa samaan PR:ään ja lopullisesti repoon tulevaa repasuhteista tiedostoa. Se edellyttää ei-tyhjän polun ja SHA-256-tiivisteen. Validaattori tarkistaa tiedoston ja tiivisteen sekä ehdokas- että lopullisessa vaiheessa: ehdokasvaiheessa ne löytyvät ajon työtilasta, lopullisessa vaiheessa validoidusta PR-/repopuusta. Ehdokasrivi ei ole väite, että tiedosto olisi jo yhdistetty kanoniseen repoon. Jos tulos jää vain Actions-ajoon tai sen artefaktiin eikä sitä toimiteta repo-tiedostona, tyyppi on `actions-ajo`. Tyyppiä `actions-ajo` ei saa käyttää ohittamaan manifestin osoittaman repo-tiedoston polku- tai tiivistetarkistusta.
10. Actions-rivin `ajotodiste.ehdokas_sha256` lasketaan uudelleen ja sen on täsmättävä (valvojan ehto 2). Näin PR:ssä havaitaan muutos mihin tahansa muuhun kenttään kuin ihmistarkastukseen ja PR-viitteeseen. Tiiviste kirjataan myös Actions-ajon yhteenvetoon, jotta rivin ja tiivisteen yhtäaikainen muokkaus näkyy vertailussa ajon tallenteeseen.
6. `tulos.tyyppi=ei-julkaistu` edellyttää, että sekä `paikannin` että `sha256` ovat `null`.
7. Actions-ympäristössä run ID ja attempt ovat pakollisia. Työtilassa ne ovat `null`.
8. Kuivaharjoituksella ja diagnoosilla on oltava PR-viite. Actions-kuivaharjoituksella on lisäksi ajanumero ja attempt.
9. Salaisuuden nimiset pyyntökentät, kuten `authorization`, `token`, `secret`, `password`, `api_key` ja vastaavat, hylätään rekursiivisesti. Tämä ei korvaa ihmistarkastusta.

### 4.4 Kirjoittaminen työtilasta

Työtilassa tehdyn haun tekijä:

1. tarkistaa ensin valmiit tulokset ja lokin;
2. käyttää vain työtilasta sallittua proxyä;
3. kirjaa heti haun jälkeen yhden JSONL-rivin, myös epäonnistuneesta tai tyhjästä hausta;
4. ei liitä vastausdataa lokiin;
5. lisää sallitun tuloksen ja manifestin samaan PR:ään tai merkitsee tuloksen julkaisemattomaksi;
6. ajaa validaattorin ennen PR:ää.

Työkalua ei voida pakottaa havaitsemaan sellaista työtilahakua, jota tekijä ei kirjaa. Tämä on menettelyllinen, ei teknisesti täydellinen auditointi. PR-tarkastajan on erityisesti etsittävä puuttuvan lokin merkkejä, kuten uusi datatiedosto ilman `haku_id`:tä.

### 4.5 Kirjoittaminen GitHub Actionsista

[A] Automaattista push-oikeutta ei oleteta, koska repon asetuksia ei ole annettu.

Julkinen Actions-haku:

1. muodostaa saman JSONL-skeeman mukaisen **ehdokasrivin**;
2. käyttää `haku_id`:na muotoa `actions:<run_id>:<run_attempt>`;
3. kirjoittaa ehdokaslokin ja mahdollisen syötteen ajon työtilaan;
4. merkitsee ihmistarkastuksen §4.2:n odottavaan tilaan eikä anna ihmisen puolesta vakuutuksia;
5. käyttää PR:ään tulevalle tiedostolle jo ajossa lopullista `repo-polku`-paikanninta ja SHA-256-tiivistettä, kirjaa manifestin tiivisteen kenttään `tulos.manifesti_sha256` ja rivin tiivisteen kenttään `ajotodiste.ehdokas_sha256`;
6. ajaa `--vaihe actions-ehdokas` -validoinnin ennen artefaktin muodostamista;
7. kirjaa CSV:n, manifestin ja ehdokasrivin tiivisteet ajon yhteenvetoon;
8. lataa vain julkisen haun validoidut ja turvalliset ehdokastuotokset yhdeksi artefaktiksi;
9. toimittaa artefaktin sisällön PR:ään ilman automaattista push-oikeutta tai PR-bottia.

PR:ssä CSV- ja manifestitiedostot säilytetään tavu-identtisinä. Ehdokkaaksi muodostetusta uudesta lokirivistä saa täydentää vain `ihmistarkastus`-objektin §4.2:n mukaisesti ja `ajotodiste.pr`-kentän viittaamaan tarkastus-PR:ään. Muita koneen tuottamia arvoja ei muuteta samalla perusteella. Jos dataa, manifestia, pyyntöä, tulospolkua tai tiivistettä on muutettava, ehdokasta ei esitetä muuttumattomana ajon tuotoksena; tarvitaan uusi ajo tai erikseen perusteltu korjaus-PR.

Valvojan hyväksymisehdot (3.12.2026): (1) CSV:n ja manifestin alkuperäiset SHA-256-tiivisteet kirjataan ehdokasriviin ennen PR-vientiä; (2) validaattori hyväksyy PR-vaiheessa vain sallitut ihmistarkastuskentät ja PR-viitteen muutoksen, kaikki muut ehdokasrivin muutokset hylätään (`ehdokas_sha256`); (3) CSV:n ja manifestin PR:ssä olevat tiivisteet täsmäävät ehdokaslokin tiivisteisiin; (4) ihmistarkastuksen tekijä, aika, tulos ja PR-viite täytetään vasta ihmisen tekemän tarkastuksen jälkeen, eikä tyhjä arvo tarkoita hyväksyntää.

Lopullisessa Actions-rivissä `ajotodiste.pr` on ei-tyhjä viite PR:ään, jossa ihmistarkastus tehtiin. Ennen yhdistämistä koko PR-puu on validoitava oletusvaiheessa. Vasta PR:iin yhdistetty `haut.jsonl` on kanoninen loki. Repossa oleva validaattori ei lataa artefaktia vertailua varten; vertailu ajon yhteenvedon tiivisteisiin on PR-tarkastajan menettelyllinen vastuu.

Myös epäonnistuneen haun turvallinen ehdokaslokirivi on säilytettävä ja viimeisteltävä samalla menettelyllä. Pelkkä Actions-ajonumero ei korvaa kanonista lokia.

Tämä menettely ei väitä, että GitHub-artefaktit olisivat pysyvä tai täydellinen auditointivarasto.

### 4.6 Nord Pool UMM ja off-record

**UMM**

Julkinen repo saa sisältää vain `umm-tapahtuma`-rivin. Sen sallitut kentät ovat täsmälleen:

```text
skeema
haku_id
alku_utc
loppu_utc
ymparisto             (pakollisesti actions)
tekija
laji                  (umm-tapahtuma)
ihmistarkastus
```

Tapahtuma tarkoittaa vain sitä, että haku tehtiin. Siihen ei lisätä onnistumis-, tulos- tai sisältötietoja. Erityisesti kiellettyjä ovat muun muassa:

- URL, reitti, parametrit, aikaväli ja hakutermit;
- HTTP-runko, virheviesti ja vastausotos;
- raaka tai normalisoitu data;
- aggregaatti, laskelma tai muu johdos, joka paljastaisi UMM-sisältöä;
- tiedostopolku, artefaktin nimi tai Actions-run-viite, jos se johtaisi sisältöön;
- vapaa `tarkoitus`- tai `huomautus`-kenttä.

UMM-haun ajon aikana vastausta ei tulosteta. Siitä ei tehdä Actions-artefaktia, välimuistia, commitia eikä julkista proxya. Mahdollinen sallittu analyysi jää tämän moduulin ulkopuolelle. Julkaisulupa ei oleteta.

**Off-record**

Off-record-aineistoa ei käsitellä tässä moduulissa. Siitä ei kirjoiteta edes lähteestä tai tekijästä tunnistavaa “tapahtumalokia” julkiseen repoon. Tuntematon `off-record`-laji tai vastaava loki-/manifestikenttä hylätään validoinnissa. Tämä on tiukempi rajaus kuin UMM:llä, koska lähtöaineiston §7 kieltää off-record-aineiston repoonsaattamisen missään muodossa.

Jos UMM- tai off-record-sisältöä pääsee vahingossa Actions-lokiin, sitä ei kopioida PR:ään, issueen tai uuteen virheilmoitukseen. Valvoja päättää julkisen ajo- ja lokitiedon käsittelystä. Repossa oleva validaattori ei voi puhdistaa GitHubin omia lokeja.

## 4.7 Johdannaisvaiheen tapahtuma

Johdettu aineisto ei ole uusi verkkohaku. Sitä ei saa kirjata julkisen haun riviksi eikä alkuperäistä hakuriviä saa muuttaa onnistuneeksi. Johdannainen kirjataan erillisenä laji=johdannainen-tapahtumana.

Rivillä on yhteiset kentät §4.2:n mukaisesti sekä täsmälleen seuraavat lisäkentät:

- lahde_haku_id: alkuperäisen Actions-haun tunniste muodossa actions:<run_id>:<attempt>.
- lahde_ajo: actions_run_id, actions_run_attempt, artifact_id, artifact_sha256, ehdokas_sha256, lahde_tila ja lahde_tulos_tyyppi. Alkuperäisen keruun tilan on tässä tapauksessa säilyttävä arvoina tyhja ja ei-julkaistu; artefakti ja ehdokasrivin tiiviste yksilöivät muuttumattoman lähderivin. lahde_ajo sisältää lisäksi kentät arkisto_polku, arkisto_gzip_sha256 ja alkuperainen_rivi_sha256; ne ovat null, jos erillistä arkistokopiota ei ole. Kun kentät on täytetty, validaattori purkaa gzip-arkiston, tarkistaa sekä pakatun että alkuperäisen rivin SHA-256-tiivisteen ja varmistaa lähdehaun tunnisteen, tyhjän tilan, ei-julkaistun tuloksen sekä ehdokastiivisteen.
- muunnos: menetelma, raportti_polku, raportti_sha256, raaka_polku, raaka_sha256, havaintoja ja interpoloituja. Molemmat lähdetiedostot ja niiden tiivisteet tarkistetaan; raportin rivimäärät ja raaka-aineiston tiiviste ristiintarkistetaan.
- tuonti: actions_run_id ja actions_run_attempt yksilöivät erillisen tuontiajon.
- tulos: data_polku, data_sha256, manifesti_polku ja manifesti_sha256. Molemmat tiedostot ja niiden SHA-256-tiivisteet tarkistetaan.

Syötemanifestin haku_id viittaa johdannaistapahtumaan, ei alkuperäiseen keruutapahtumaan. Alkuperäinen lahde_haku_id säilyy johdannaistapahtumassa. Validaattori tarkistaa, että johdannaistapahtuman tulospolut ja tiivisteet vastaavat manifestia. Tämä on taaksepäin yhteensopiva lisäys: aiemmat julkinen-haku- ja umm-tapahtuma-rivit säilyvät ennallaan.

ihmistarkastus täytetään vasta, kun alkuperäinen keruuartefakti, raaka-aineisto, interpolointiraportti ja johdettu CSV on tarkastettu. Tapahtuma ei väitä alkuperäistä FMI-hakua täydelliseksi. Johdannaisrivi ei korvaa eikä kirjoita uudelleen alkuperäistä hakuriviä.
## 5. Säästeliään käytön tarkistettavat säännöt

Säännöt koskevat vain lokiin kirjattuja hakuja. Validaattori ei voi todistaa, ettei samanaikaisia kirjaa mattomia hakuja ole.

| Tunnus | Sääntö | Koneellinen tarkistus |
|---|---|---|
| S-01 | Valmis haku ja olemassa oleva tulos tarkistetaan ennen uutta hakua. | `valmis_haku.tarkistettu=true` ja ei-tyhjä perustelu. Tarkistuksen aitous on ihmisen vastuulla. |
| S-02 | Täsmälleen sama julkinen kohde + kanonisoitu pyyntö on uudelleenhaku, jos aiempi rivi on jo lokissa. | Duplikaatti vaatii `uudelleenhaku.edellinen_haku_id`:n ja syyn. Kanonisointi: avaimet järjestettynä, tiivis UTF-8-JSON, ei merkkien määräävää tulostusta lokiin. |
| S-03 | [A] Samaa proxyä käyttävät verkkovälit eivät saa mennä päällekkäin moduulin haussa. | Lokirivien `[alku,loppu)`-välit lajitellaan proxyittain; päällekkäisyys on virhe. Tämä on tiukempi kuin pelkkä raskaiden hakujen rajoitus. |
| S-04 | Raskasta hakua ei tehdä kaappausikkunassa. | [A] Koska tarkkaa kaappausaikaa ei annettu, moduulin varovainen koneellinen kieltoalue on koko kuun ensimmäinen UTC-vuorokausi. Raskas väli ei saa leikata sitä. |
| S-05 | Fingrid-datasarjahauissa käytetään `start`, `end` ja `size`; vaikuttamattomia korvikkeita ei hyväksytä. | `startTime`, `endTime`, `page`, `pageSize` ja `limit` hylätään. `start`/`end` ovat ISO-aikaleimoja ja `size` on kokonaisluku. |
| S-06 | Pitkät Fingrid-haut viipaloidaan. | Moduulin uudessa datasarjahaussa `size` on välillä 1–380. Näin 400 rivin ylärajaa ei käytetä viipaleiden suunnittelurajana. |
| S-07 | Fingrid-kutsut ovat peräkkäisiä eikä niitä pommiteta. | S-03 lisäksi seuraavan Fingrid-haun alun on oltava vähintään 1,8 s edellisen lopun jälkeen. |
| S-08 | Fingrid-virheen jälkeen käytetään backoffia eikä loputonta uudelleenyritystä. | Enintään kolme yritystä. Virheyrityksen lopusta seuraavaan alkuun vähintään 6 s; ohjeistettu kohdeväli oppaaseen on 6–8 s. |
| S-09 | HTTP 200 + `Fingrid returned 429` on virhe. | `runko=lahde_virhe`, `virhe_luokka=fingrid-429`; tällainen yritys ei voi olla onnistunut. |
| S-10 | DS 105:ää ei hyväksytä spot-hinnan lähteeksi. [A] Moduuli hylkää konservatiivisesti jokaisen onnistuneen julkisen Fingrid-haun, jonka `ds=105`, riippumatta vapaasta tarkoitustekstistä. | `tila=ok` ja pyynnön `ds=105` johtavat virheeseen `E-FINGRID-DS105`. `tarkoitus`-kenttää ei tulkita koneellisesti hintasarjan tunnistamiseksi. Epäonnistuneen haun muutoin kelvollinen lokirivi sallitaan. Oppaaseen ohjataan ENTSO-E-day-ahead-hakuun. |
| S-11 | ERA5-haun data-ikkuna on enintään 400 vrk. | Reitin `/era5/hourly` `start`- ja `end`-parametrit ovat päivämääriä `YYYY-MM-DD`, ja `end` on sisältyvä. Lasketaan `D=end−start+1`; `D<1` tai `D>400` hylätään ennen hakua ja lokin validoinnissa. Tasan 400 päivää hyväksytään. ERA5-manifestin puoliavoimesta välistä lasketaan lisäksi `loppu_utc−alku_utc`, ja yli 400 vuorokauden kesto hylätään. Lokirivin verkkohaun `alku_utc` ja `loppu_utc` eivät ole tämä data-ikkuna. |
| S-12 | VTV:n haku on kevytä ja samaa tulosta uudelleenkäytetään 30 vrk. | `aci-avoimuus-proxy`-rivi ei saa olla `raskas=true`. Sama onnistunut pyyntö alle 30 vrk:n sisällä edellisestä on virhe, vaikka siihen liittyisi uudelleenhaun perustelu. |
| S-13 | VTV:n 403 tai 429 tarkoittaa lopetusta. | Kyseisen yrityksen jälkeen samassa lokirivissä ei saa olla uutta yritystä. Jälkikäteen ei voida todistaa, ettei tekijä aloittanut erillistä kirjaa matonta hakua. |
| S-14 | Yksi hakija tekee raskaan haun, muut käyttävät tulosta. | S-03 havaitsee lokitettujen hakujen päällekkäisyyden. Actions `concurrency` estää vain saman workflow’n omat rinnakkaisuudet. |
| S-15 | Kuivaharjoitukset ja diagnoosit ovat jäljitettäviä eivätkä näy normaalina onnistumisena. | `kuivaharjoitus=true`, PR-viite sekä Actionsissa run ID ja attempt ovat pakollisia. |

Valmiiden aineistojen tarkistuksessa TN-025:n Fingrid- ja ENTSO-E-tarpeissa on erikseen tarkastettava SM-020:n kattavuus. Sitä ei saa ohittaa pelkällä väitteellä “ei ehditty katsoa”.

Reaaliaikaista lukkoa työtilan ja Actions-ajojen välille ei rakenneta. Sellainen vaatisi erillisen palvelun tai repon ulkopuolisen koordinointikanavan, jotka ovat tämän kierroksen ulkopuolella.

## 6. Käyttöehdot ja julkaisurajat

| Lähde tai aineisto | Moduulin pakollinen käsittely |
|---|---|
| Nord Pool UMM | Vain §4.6:n minimitapahtuma. Ei dataa, johdoksia, lokeja sisällöstä, artefakteja tai julkista proxya. |
| Off-record | Ei moduulin käsittelyyn eikä repoon. |
| Digitraffic talvimerenkulku | Lokin pyyntö voi olla julkinen, mutta julkaistava tulos on vain kooste merialue × kuukausi. Manifestissa on ilmoitettava tämä aggregaatti; sen semanttinen oikeellisuus on ihmistarkastus. |
| VTV Avoimuusrekisteri | Kevyt käyttö, S-12 ja S-13. Moduuli ei väitä rakentavansa Workers Cache -välimuistia. |
| `budjetti.vm.fi` | Automaattinen haku ja proxy kielletty. Moduuli ei tarjoa sille hakureittiä. Mahdollinen manuaalinen lähdekäsittely ei ole moduulin automaattihaku. |
| Hankeikkuna ja Valtiokonttori | CC BY 4.0 -lähdeviite säilytetään manifestissa ja jatkojalostetussa julkaistussa aineistossa. |
| Fingrid | Rekisterissä mainittu lähde- ja CC BY -lisenssitieto säilytetään jatkojalostetussa aineistossa. |
| Muut julkiset lähteet | Lisenssiä tai julkaisuoikeutta ei arvata. Ennen datan commitia `julkaisu`-kenttä on täytettävä ja ihminen on tarkistanut sen. |

Validaattori voi tarkistaa kenttien olemassaolon, tiedostopolun ja aggregaatin **ilmoitetun muodon**. Se ei voi päätellä lisenssin oikeellisuutta tai sitä, sisältääkö näennäinen kooste edelleen kiellettyä yksityiskohtaista aineistoa.

## 7. Proxyoppaan rakenne ja ajantasaisuus

### 7.1 Korttimuoto

`PROXYOPAS.md`:ssa on yksi `## <proxynimi>`-osio jokaista `proxyt.json`:n alkiota kohden. Jokaisessa kortissa on seuraavat kentät tässä järjestyksessä:

1. **Tila ja todennettu ajankohta**  
   Mitä on todettu, milloin ja millä todisteella. “Todennettu 29.8.” ei saa muuttua väitteeksi “toimii aina”.
2. **Lähteet ja käyttöympäristö**  
   Työtila, Actions tai ei käytössä. Suoria työtilahakuja ei lisätä oppaaseen lähtöaineiston §4:n vastaisesti.
3. **Omat lähdemateriaalit**  
   Proxyrepon ja sen README:n viitteet. README on toteutuksen ensisijainen lähde reiteille; tämä opas on ACI:n käyttömenettelyn lähde.
4. **Reitit, parametrit ja metodit**  
   Vain todetut tiedot. Puuttuva tieto merkitään `ei dokumentoitu lähtöaineistossa`.
5. **Vastauksen tarkistus ja hiljaiset ansat**  
   Mitä rungosta tai paluutunnisteesta on vertailtava ennen kuin haku voidaan merkitä onnistuneeksi.
6. **Säästeliäs käyttö**  
   Peräkkäisyys, viipaleet, yritykset, tunnetut rajat, kaappausikkuna ja tulosten uudelleenkäyttö.
7. **Käyttöehdot ja julkaisu**  
   Lähdeviite, sallittu julkaisumuoto ja kielletyt lokikentät.
8. **Olemassa olevat työkalut ja valmiit tulokset**  
   Viittaukset tiedostoihin tai tuloshakemistoihin, ei niiden sisällön kopioiminen.
9. **Provenienssi ja syötekerros**  
   Havainto, reanalyysi, laskettu aineisto tai ennuste sekä tarvittava ihmissijoituspäätös.
10. **Tuntemattomat ja muutoshistoria**  
    Avoimet kohdat ja viimeisin käyttäytymisen muutos tai uusintatesti.

Uusia reittejä, parametreja, aikaleikkoja tai lukemia ei kirjoitata oppaaseen “todennäköisinä”. Puuttuva tieto jää avoimeksi.

### 7.2 Päivitysmekanismi

- Jos haun aikana havaitaan, että opas ja käyttäytyminen eroavat, tulosta ei merkitä luotettavaksi pelkän HTTP-statuksen perusteella.
- Reitin, parametrin tai ansa­käyttäytymisen muutos päivitetään oppaaseen **samassa PR:ssä** kuin uusi hakukoodi tai uusi havainto, tai PR:ään kirjataan erikseen miksi opasta ei vielä voida päivittää.
- Jokainen lokirivi sitoo haun `opas_viite`-kentällä käytettyyn oppaan tarkistusversioon.
- Oppaan muutoshistoria erottaa vanhat havaintopäivät uusimmasta tarkistuksesta.
- Validointi tarkistaa korttien ja katalogin rakenteen, mutta **ei** hae proxyn README:ta verkosta eikä voi todistaa oppaan ajantasaisuutta.
- Kiinteää “vanhenemispäivää” ei keksitä. Uusi havainto ja ennen uutta reittiä tehtävä ihmistarkastus ovat päivityslaukaisijat.

## 8. Validointityökalu

### 8.1 Nimi ja rajapinta

Työkalu on `tieto/tools/validoi_tieto.py`, vain Pythonin vakiokirjasto.

```bash
python3 tieto/tools/validoi_tieto.py --repo-juuri .
```

Valinnaiset testaukseen tarkoitetut argumentit:

```bash
python3 tieto/tools/validoi_tieto.py \
  --repo-juuri <polku> \
  --loki <haut.jsonl> \
  --syotteet <syotehakemisto>
```

Jos `--loki` tai `--syotteet` jätetään pois, käytetään §2:n kanonisia polkuja.

```bash
python3 tieto/tools/validoi_tieto.py \
  --repo-juuri <polku> \
  --vaihe actions-ehdokas
```

`--vaihe` saa arvot `lopullinen` ja `actions-ehdokas`; oletus on `lopullinen`. Oletusvaihetta käytetään työtilan, PR:n ja kanonisen repon validointiin. `actions-ehdokas` hyväksyy ainoastaan §4.2:n kuvaaman julkisen Actions-rivin odottavan ihmistarkastuksen ja sallii `ajotodiste.pr`:n olla vielä `null`. Kaikki muut tarkistukset, mukaan lukien `repo-polku`-tiedoston olemassaolo, polun rajaus, SHA-256, manifestilinkit ja `ehdokas_sha256`, suoritetaan myös ehdokasvaiheessa. Ehdokasvaiheen paluuarvo 0 ei oikeuta yhdistämään riviä kanoniseen lokiin.

Jos manifestin `data` ei ole `null`, sen `haku_id`:n osoittaman lokirivin `tulos.tyyppi` on `repo-polku`, `tulos.paikannin` vastaa tiedostoa `tieto/syotteet/<data>`, `tulos.sha256` on sama kuin manifestin `sha256` ja `tulos.manifesti_sha256` on manifestitiedoston tiiviste.

Paluuarvot:

- **0**: kaikki tarkistukset hyväksytty;
- **1**: yksi tai useampi validointivirhe;
- **2**: käynnistys-, argumentti- tai I/O-virhe, esimerkiksi lukupyynnön kohdetiedostoa ei voi avata.

Rikkinäinen JSON on validointivirhe eli paluuarvo 1, ei käyttövirhe.

Virherivi:

```text
ERROR <virhekoodi> <tiedosto>:<rivi> <lyhyt viesti ilman syotearvoa>
```

Manifestin tai muun ei-JSONL-tiedoston rivi voi olla `0`, jos tarkkaa lähderiviä ei ole saatavilla. Virheessä ei tulosteta lokirivin sisältöä, parametrien arvoja, UMM-rivin kenttää tai epäillyn salaisuuden arvoa.

Työkalu:

- ei tee verkkopyyntöjä;
- ei muuta tiedostoja;
- ei lataa GitHub Actions -lokeja;
- ei tulosta validoitavaa dataa;
- käyttää determinististä järjestystä virheissä ja ristiintarkistuksissa.

### 8.2 Mitä työkalu tarkistaa

1. JSONL:n syntaksin, kaksoisavaimet, skeeman, tyypit, pakollisuudet, enumit ja tuntemattomat kentät.
2. Aikaleimat, välien järjestyksen, yritysjärjestyksen ja uniikit `haku_id`:t.
3. Proxykatalogin ja oppaan vähimmäiskorttien vastaavuuden.
4. Työtilan suoran haun kiellon. Työtilassa `kohde.proxy=null` ei ole sallittu moduulin automaattisessa haussa.
5. UMM-rivin tarkan sallittujen kenttien joukon ja off-record-merkintöjen kiellon.
6. HTTP-statuksen ja rungon ristiriidat.
7. §5:n koneellisiksi merkityt säästeliäässäännöt.
8. Julkisen repo-tuloksen olemassaolon ja SHA-256-tiivisteen.
9. Syötemanifestin skeeman, CSV-linkin, tiivisteen, rivimäärän, tuntivälin, aukottomuuden ja aikavälin.
10. Kalibrointivuoden lasketun tuntimäärän.
11. Manifestin ja hakulokin `haku_id`-linkin.
12. ERA5:n ja FMI:n provenienssisäännöt §9.5:n mukaisesti.
13. Ettei virhetuloste toista syötteen arvoja.

### 8.3 Mitä työkalu ei tarkista

- lokin täydellisyyttä eli kirjaa mattomia hakuja;
- reaaliaikaista lukkoa eri istuntojen välillä;
- pyynnön todellista lähettämistä tai palvelimen vastausta;
- `valmis_haku`- ja `ihmistarkastus`-vakuutusten totuutta;
- `raskas`-luokituksen oikeellisuutta;
- lisenssin oikeellisuutta tai julkaisuluvan olemassaoloa;
- vapaassa tekstissä olevan salaisuuden tai UMM-sisällön semanttista tunnistamista kaikissa tapauksissa;
- oppaan tai proxy-README:n ajantasaisuutta verkosta;
- fysikaalisen lämpötilan oikeellisuutta tai mallinnumeerisia tuloksia;
- aikaisemmin julkiseen Actions-lokiin päässyneen sisällön poistamista.

## 9. Hyväksymistestit

### 9.1 Testiajuri

Testit käyttävät vain `unittest`:a, väliaikaishakemistoja ja synteettisiä tietoja:

```bash
python3 -m unittest discover -s tieto/tests -v
```

Jokainen testi rakentaa oman repojuuren, vähimmäiskatalogin, oppaan ja syötehakemiston. Testit eivät käytä verkkoa eivätkä vaadi oikeaa Kuopion aineistoa.

Seuraava `B` on testien kelvollinen perusrivi. Muutokset tehdään syväkopioon.

```json
{
  "skeema": "tn025-haku/1",
  "haku_id": "actions:100:1",
  "alku_utc": "2026-12-03T10:00:00Z",
  "loppu_utc": "2026-12-03T10:00:01Z",
  "ymparisto": "actions",
  "tekija": "synteettinen-testi",
  "laji": "julkinen-haku",
  "tarkoitus": "Validaattorin synteettinen testi",
  "kohde": {
    "lahde": "ERA5",
    "proxy": "aci-nve-proxy"
  },
  "pyynto": {
    "menetelma": "GET",
    "reitti": "/era5/hourly",
    "parametrit": {
      "lat": 62.89,
      "lng": 27.68,
      "start": "2026-01-01T00:00:00Z",
      "end": "2026-01-02T00:00:00Z"
    },
    "post_runko": null
  },
  "yritykset": [
    {
      "jarjestys": 1,
      "alku_utc": "2026-12-03T10:00:00Z",
      "loppu_utc": "2026-12-03T10:00:01Z",
      "http_tila": 200,
      "runko": "ok",
      "virhe_luokka": null
    }
  ],
  "tila": "ok",
  "raskas": false,
  "valmis_haku": {
    "tarkistettu": true,
    "viitteet": [],
    "perustelu": "Synteettinen testi, ei todellista aineistotarvetta"
  },
  "uudelleenhaku": null,
  "tulos": {
    "tyyppi": "actions-ajo",
    "paikannin": "100/1",
    "sha256": null
  },
  "opas_viite": "PROXYOPAS.md#aci-nve-proxy@SYNTEETTINEN",
  "kuivaharjoitus": false,
  "ajotodiste": {
    "actions_run_id": "100",
    "actions_run_attempt": 1,
    "pr": "PR-SYNTEETTINEN"
  },
  "ihmistarkastus": {
    "tarkistaja": "synteettinen-tarkastaja",
    "aika_utc": "2026-12-03T10:00:02Z",
    "runko_ja_ansat": true,
    "julkaisu_ja_salaisuus": true
  }
}
```

`B` ei väitä, että kyseinen ajo on todella tapahtunut.

Kelvollinen UMM-perusrivi `U` on:

```json
{
  "skeema": "tn025-haku/1",
  "haku_id": "umm:synteettinen:1",
  "alku_utc": "2026-12-03T11:00:00Z",
  "loppu_utc": "2026-12-03T11:00:01Z",
  "ymparisto": "actions",
  "tekija": "synteettinen-testi",
  "laji": "umm-tapahtuma",
  "ihmistarkastus": {
    "tarkistaja": "synteettinen-tarkastaja",
    "aika_utc": "2026-12-03T11:00:02Z",
    "runko_ja_ansat": null,
    "julkaisu_ja_salaisuus": true
  }
}
```

### 9.2 Testitaulukko

| Tunnus | Synteettinen syöte tai muutos | Odotettu tulos |
|---|---|---|
| T-01 | Pelkkä `B`. | Paluuarvo 0; ei virheitä. |
| T-02 | Tyhjä `haut.jsonl` ja tyhjä syötehakemisto. | Paluuarvo 0. |
| T-03 | Ensimmäinen rivi on `B`; toinen rivi on `{"skeema":`. | Paluuarvo 1; `E-JSON`, viittaus `haut.jsonl:2`; rikkinäistä sisältöä ei tulosteta. |
| T-04 | `B`:stä poistetaan `haku_id`. | Paluuarvo 1; `E-PAKOLLINEN`, rivi 1 ja kenttäviittaus. |
| T-05 | `B`:hen lisätään tuntematon kenttä `vastaus_otos`. | Paluuarvo 1; `E-LISAKENTTA`. |
| T-06 | JSON sisältää saman avaimen kahdesti samassa objektissa. | Paluuarvo 1; `E-KAKSOISAVAIN`. |
| T-07 | Pelkkä `U`. | Paluuarvo 0. Lokissa ei ole UMM-pyyntöä tai tulosta. |
| T-08 | `U`:hun lisätään `pyynto`, jonka arvo sisältää merkkijonon `UMM-SALAINEN-SISALTO`. | Paluuarvo 1; `E-RAJOITUS`. Virhetuloste ei sisällä merkkijonoa `UMM-SALAINEN-SISALTO`. |
| T-09 | `U`:hun lisätään `tulos.paikannin = "tieto/umm.csv"` tai muu tuloskenttä. | Paluuarvo 1; `E-RAJOITUS`, eikä validaattori avaa kyseistä polkua. |
| T-10 | `U`:n `ymparisto` muutetaan arvoon `tyotila`. | Paluuarvo 1; `E-RAJOITUS-YMPARISTO`. |
| T-11 | Rivin `laji` on `off-record-tapahtuma` tai vastaava itse keksitty rajattu loki. | Paluuarvo 1; `E-OFFRECORD`. |
| T-12 | `B` muutetaan työtilan `aci-nve-proxy`-hauksi; Actions-kentät nollataan ja PR-viite säilytetään. | Paluuarvo 0. |
| T-13 | Työtilarivi, jossa `kohde.lahde="FMI"` ja `proxy=null`. | Paluuarvo 1; `E-YMPARISTO`. |
| T-14 | Fingridin kelvollinen rivi: parametrit `ds`, `start`, `end`, `size=2`; yksi yritys; runko `ok`. | Paluuarvo 0. |
| T-15 | Fingrid-rivissä `startTime` korvaa `start`:n, `size` puuttuu tai `size=381`. Kolme alitapausta. | Jokainen paluuarvo 1; `E-FINGRID-PARAMETRI`. |
| T-16 | Fingrid-rivissä `http_tila=200`, `runko=lahde_virhe`, `virhe_luokka=fingrid-429`, mutta kokonaisrivin `tila=ok`. | Paluuarvo 1; `E-RUNKO-200`. |
| T-17 | Fingridissä kaksi yritystä, joista ensimmäinen on virhe ja toinen alkaa 2 s myöhemmin. | Paluuarvo 1; `E-FINGRID-BACKOFF`. Kun väli on vähintään 6 s ja kokonaisloppu korjataan, rivi hyväksytään muilta osin. |
| T-18 | Fingrid-rivissä neljä yritystä. | Paluuarvo 1; `E-FINGRID-YRITYKSET`. |
| T-19 | Kaksi Fingrid-riviä niin, että toinen alkaa alle 1,8 s edellisen lopusta eikä päällekkäisyyttä ole. | Paluuarvo 1; `E-FINGRID-VALI`. |
| T-20 | `B`:n ERA5-jakso muutetaan yli 400 vuorokauden pituiseksi. | Paluuarvo 1; `E-ERA5-IKKUNA`. Tasan 400 vuorokauden synteettinen jakso hyväksytään tämän säännön osalta. |
| T-21 | Kaksi eri `haku_id`:tä, sama proxy ja leikkaavat verkkovälit; pyynnöt muutetaan erilaisiksi, jotta duplikaattisääntö ei peitä virhettä. | Paluuarvo 1; `E-PARALLELLI`. |
| T-22 | `B`:n `raskas=true` ja verkkoväli osuu kuun ensimmäiselle UTC-vuorokaudelle. | Paluuarvo 1; `E-KAAPPAUSIKKUNA`. |
| T-23 | Kaksi täsmälleen samaa julkista pyyntöä eri `haku_id`:llä ilman `uudelleenhaku`-viitettä. | Paluuarvo 1; `E-UUDELLEENHAKU`. Viite ja ei-tyhjä syy täyttävät yleisen säännön. |
| T-24 | Kaksi onnistunutta identtistä `aci-avoimuus-proxy`-pyyntöä alle 30 vrk:n sisällä; jälkimmäisessä on kyllä uudelleenhaun viite. | Paluuarvo 1; `E-VTV-30VRK`. |
| T-25 | VTV-rivissä HTTP 403 tai 429 ja sen jälkeen toinen yritys. Kaksi alitapausta. | Paluuarvo 1; `E-VTV-LOPETA`. |
| T-26 | `aci-avoimuus-proxy`-rivissä `raskas=true`, mutta ei kaappausikkunaa. | Paluuarvo 1; `E-VTV-RASKAS`. |
| T-27 | `B`:ssä `kuivaharjoitus=true` mutta `ajotodiste.pr=null`. | Paluuarvo 1; `E-TODISTE`. |
| T-28 | `B`:n proxy muutetaan arvoon `aci-olematon-proxy`. | Paluuarvo 1; `E-PROXY`. |
| T-29 | Katalogissa on sama proxy kahdesti tai oppaasta puuttuu katalogin vaatima kortti. Kaksi alitapausta. | Paluuarvo 1; `E-KATALOGI` tai `E-OPAS-KORTTI`. |
| T-30 | Kelvollinen kolmen peräkkäisen tunnin CSV ja manifesti; tiiviste lasketaan testissä; lokin `tulos` osoittaa CSV:hen. | Paluuarvo 0; kolme riviä, ei aukkoja. |
| T-31 | T-30:n CSV:stä poistetaan keskimmäinen tunti ja manifestin `rivit` muutetaan vastaamaan tiedostoa. | Paluuarvo 1; `E-SYOTE-AUKKO`. Rivimäärän korjaaminen ei hyväksy aukkoa. |
| T-32 | T-30:n manifestin SHA-256 muutetaan vääräksi. | Paluuarvo 1; `E-SYOTE-SHA256`. |
| T-33 | CSV:hen lisätään tyhjä lämpötila, `NaN` tai kaksoisaikaleima. Kolme alitapausta. | Paluuarvo 1; `E-SYOTE-ARVO` tai `E-SYOTE-AIKA`. |
| T-34 | `kattavuus=kalibrointivuosi`, mutta UTC-alku ja -loppu eivät muodosta täyttä kalenterivuotta tai tuntimäärä on väärä. | Paluuarvo 1; `E-SYOTE-VUOSI`. |
| T-35 | ERA5-manifesti, jossa `aineistolaji=reanalyysi`, `korvaa_paikallisen_havainnon=true` ja `luokka=O`. | Paluuarvo 1; `E-PROVENIENSSI`. Luokka `A` hyväksytään, kun kuvaus ja epävarmuus kertovat sijoituksen. |
| T-36 | FMI-asemahavainnon manifesti: `aineistolaji=havainto`, `luokka=O`, `korvaa_paikallisen_havainnon=false`, aseman paikannin mukana. | Paluuarvo 0 provenienssin osalta. |
| T-37 | Manifestin `haku_id`:tä ei löydy lokista. | Paluuarvo 1; `E-SYOTE-HAKULINKKI`. |
| T-38 | Julkinen `repo-polku` osoittaa puuttuvaan tiedostoon tai hakemiston ulkopuolelle `..`:lla. | Paluuarvo 1; `E-TULOS-POLKU`; tiedoston avaamista ulkopuolelle ei tehdä. |
| T-39 | T-08:n ja T-03:n virhetulosteet sekä onnistuneen ajan standardituloste tutkitaan merkkijonoina. | Missään ei toisteta syötteen parametriarvoja, UMM-kanaria tai rikkinäisen rivin sisältöä. |
| T-40 | Testiajuri estää verkkokutsut korvaamalla `socket.socket`:n poikkeusta heittävällä testikaksoisella ja ajaa kaikki edelliset testit. | Verkkokutsuja ei tapahdu; tulokset ovat samat kuin ilman tätä suojausta. |
| T-41 | Väliaikaishakemistoon rakennetaan ACI-Geno-juuri ja sen alihakemisto `tn-025-scenario-lab`; kelvollinen moduulifixture on ACI-Genon juuressa ja alihakemistossa on harhauttava erilainen rakenne. Ajo tehdään juuren `--repo-juuri`:lla. | Paluuarvo 0; käytetään ACI-Genon juuren `tieto/...`-polkuja eikä alihakemiston polkuja. |
| T-42 | Kelvollisesta manifestista poistetaan vuorollaan `julkaisu.luokka`, `lahdeviite` tai `lisenssi`; testataan myös tyhjät/pelkän whitespacen sisältävät arvot, tuntematon luokka ja `data != null` yhdessä `luokka=ei-julkaistu` kanssa. | Jokainen alitapaus palauttaa 1 ja sisältää `E-SYOTE-JULKAISU`. Kelvolliset `julkinen`-, `kooste`- ja johdonmukainen `ei-julkaistu`-fixture hyväksytään rakenteen osalta. |
| T-43 | Kerääjä ajetaan verkkokutsu korvattuna testikaksoisella: `alku=2024-12-31`, `loppu=2025-01-02`. Testikaksoiselta saadaan synteettinen 48 tunnin vastaus. | Pyynnössä `start=2024-12-31` ja `end=2025-01-01`; CSV:ssä on 48 tuntia ja manifestin väli on `[2024-12-31T00:00:00Z, 2025-01-02T00:00:00Z)`. Verkkoa ei käytetä. |
| T-44 | ERA5-pyynnön päivämääräparametreilla testataan 400 ja 401 sisältyvää päivää sekä käänteinen väli. Manifestin aikaleimoilla testataan erikseen tasan 400 vuorokautta ja yli 400 vuorokautta. | Molemmat 400 vuorokauden rajatapaukset hyväksytään S-11:n osalta; 401 päivää, käänteinen parametriväli ja yli 400 vuorokauden manifestiväli tuottavat `E-ERA5-IKKUNA`. |
| T-45 | Kaksi muutoin kelvollista onnistunutta `ds=105`-Fingrid-riviä, joissa `tarkoitus` on erilainen. | Molemmat palauttavat 1 ja `E-FINGRID-DS105`. Tulos ei muutu tarkoitustekstin mukaan. |
| T-46 | Tunnisteet: tyhjä, iso kirjain, alkava `-`/`_`, `/`, `.`, 65 merkkiä ja `abc\n`; lisäksi kelvolliset yhden ja 64 merkin tunnisteet. | Kelvottomat hylätään kerääjässä ennen verkkokutsua ja validaattorissa `E-SYOTE-ID`-virheellä; myös lopun rivinvaihto hylätään. Kelvolliset hyväksytään tunnisteen osalta. |
| T-47 | Ennen kerääjän ajoa on olemassa joko `<id>.csv` tai `<id>.json`. Verkkokutsu on testikaksoisella instrumentoitu. Kaksi alitapausta. | Paluuarvo 2; verkkokutsua ei tehdä, olemassa olevien tiedostojen tavut eivät muutu eikä uutta lokiriviä kirjoiteta. |
| T-48 | Julkinen Actions-ehdokas, jonka kaikki neljä ihmistarkastuskenttää ovat `null`. Ajetaan molemmat validointivaiheet. Lisäksi osittain täytetty odottava tila sekä odottava UMM-/työtilarivi. | Julkinen Actions-ehdokas hyväksytään vain `actions-ehdokas`-vaiheessa. Oletusvaiheessa tulee `E-IHMISTARKASTUS-ODOTTAA`. Osittainen tila sekä UMM-/työtilapoikkeus hylätään molemmissa vaiheissa. |
| T-49 | T-48:n ehdokas viimeistellään todellisen tarkastajan tiedoilla ja PR-viitteellä. Alitapauksina puuttuva tarkastaja/PR, tarkastusaika ennen `loppu_utc`:ta sekä onnistuneella haulla `runko_ja_ansat=false` tai `julkaisu_ja_salaisuus=false`. | Oikein viimeistelty rivi läpäisee oletusvaiheen. Virheet tuottavat `E-IHMISTARKASTUS`, `E-IHMISTARKASTUS-AIKA` tai `E-TODISTE`. |
| T-50 | Ehdokas sisältää `repo-polku`-tuloksen, staged CSV:n ja manifestin. Testataan puuttuva CSV, väärä tiiviste, oikea ehdokas, ihmistarkastuksen jälkeinen lopullinen PR-puu sekä yritys korvata tyyppi `actions-ajo`:lla manifestin repo-datan säilyessä. | Oikea ehdokas hyväksytään ehdokasvaiheessa, mutta puuttuva tiedosto tai väärä tiiviste hylätään myös siinä. Lopullinen PR hyväksytään samalla polulla ja tiivisteellä. Manifestin repo-datan ja `actions-ajo`-tyypin yhdistelmä tuottaa `E-TULOS-TYYPPI`. |
| T-51 | Valvojan ehto 2: T-49:n viimeistellystä rivistä muutetaan vuorollaan jokin muu kuin sallittu kenttä (pyyntöparametri, `tila`, `tulos.sha256`, `alku_utc`). | Paluuarvo 1 ja `E-EHDOKAS-TIIVISTE`. Pelkkä `ihmistarkastus`- ja `ajotodiste.pr`-täydennys ei muuta tiivistettä. |
| T-52 | Valvojan ehdot 1 ja 3: manifestitiedostoa muutetaan yhdellä tavulla `tulos.manifesti_sha256`:n kirjaamisen jälkeen; erikseen `manifesti_sha256` puuttuu manifestin osoittamalta riviltä. | Paluuarvo 1 ja `E-TULOS-SHA256` tai `E-SYOTE-HAKULINKKI`. |

Testi saa tuottaa useamman virheen samasta syötteestä, mutta taulukossa mainitun virhekoodin on oltava mukana. Hyväksymistesti ei saa vaatia virheiden epädeterminististä järjestystä.

### 9.3 Toteutuksen hyväksymisportti

Automaattisen hyväksynnän edellytykset:

1. T-01–T-40 läpäisevät.
2. `python3 tieto/tools/validoi_tieto.py --repo-juuri .` palauttaa 0.
3. Kaikki 12 proxykorttia ovat olemassa, mutta puutteelliset tiedot on merkitty puutteellisiksi.
4. Oppaassa ei ole uusia lähtöaineistossa tai rakentajan myöhemmin todistamattomasti esittämissä tiedoissa olevia reittejä tai rajoja.
5. Lokissa ei ole testiaineistoa kanonisena tuotantolokina.

Ensimmäinen oikea Actions-haku hyväksytään lisäksi vain, kun:

- valvoja on ratkaissut lopun [?]-kysymykset;
- loki, manifesti ja julkaistava CSV tulevat samaan PR:ään;
- täysi kalibrointivuosi on validaattorin laskemana 8 760 tai 8 784 tuntia;
- CSV:n tiiviste ja `haku_id` täsmäävät;
- Actions-tulosteessa ei ole raakavastausdataa;
- ihminen on tarkistanut lähdeviitteen, julkaisuoikeuden, provenienssin ja sen, ettei ERA5:ta esitetä FMI-asemahavaintona.

## 10. Vastaukset lähtöaineiston §9:n avoimiin kysymyksiin

### 9.1 Kattaako moduuli kaikki proxyt vai vain TN-025:n käyttämät?

**Päätös:** katalogi ja oppaan rakenne kattavat kaikki lähtöaineiston 12 proxya; toteutetut koneelliset erikoissäännöt ja ensimmäinen testattu haku kohdistetaan TN-025:n tarpeisiin.

Perustelu: pelkkä TN-025:n proxyjen opas jättäisi muut haut ilman yhteistä kirjaustapaa ja aiheuttaisi myöhemmin toisen lokin. Kaikkien reittien yksityiskohtainen dokumentointi yhdellä kierroksella sen sijaan johtaisi arvailuun. `aci-transmission-proxy`:n tapainen puutteellinen kortti on siksi parempi kuin keksitty täydellinen kortti.

### 9.2 Mihin hakuloki kirjoitetaan, kun haku tehdään työtilasta?

**Päätös:** samaan `tieto/loki/haut.jsonl`-tiedostoon kuin Actions-haut. Tekijä lisää yhden rivin ja tuo sen PR:ään; myös epäonnistunut haku kirjataan.

Perustelu: kaksi erillistä lokia rikkoisi duplikaatti-, rinnakkaisuus- ja uudelleenkäyttötarkistukset. Työtilan kirjauksen täydellisyyttä ei voida teknisesti taata ilman välityspalvelinta, joten rajoitus on nimenomaisesti tunnustettu.

### 9.3 Miten UMM-haku kirjataan ilman vuotoa?

**Päätös:** UMM:stä kirjataan vain hakutapahtuman olemassaolo, aika, ympäristö, julkinen tekijäalias ja ihmisen salaisuustarkastus. Off-record-aineistosta ei kirjata julkista tapahtumalokiakaan.

Perustelu: UMM-tapauksessa pelkkä tapahtuma täyttää jäljitettävyystarpeen ilman hakuehtoja tai johdoksia. Off-record-kielto on laajempi, joten UMM:n minimilokia ei automaattisesti sovelleta siihen.

### 9.4 Miten opas pysyy ajan tasalla?

**Päätös:** proxyjen README:t ovat toteutuksen lähteitä, `PROXYOPAS.md` on ACI:n käyttömenettelyn ja havaittujen ansojen lähde. Kortit sisältävät havaintopäivän, todisteen, tuntemattomat kohdat ja muutoshistorian. Lokirivi sitoutuu `opas_viite`-versioon, ja havaittu käyttäytymismuutos vaatii opaspäivityksen tai eksplisiittisen poikkeaman samassa PR:ssä.

Perustelu: kaikkien README:iden kopiointi vanhenisi heti. Staattinen CI ei voi todistaa ulkoisen proxyn ajantasaisuutta, joten siitä ei tehdä näennäistä “opas on tuore” -tarkistusta.

### 9.5 Lasketaanko ERA5 ja FMI samaksi suureeksi?

**Päätös:** ne voivat edustaa samaa fyysikalista suuretta ja yksikköä, mutta ne eivät ole samaa provenienssia.

- FMI:n aseman havainto voi olla `luokka=O`, `aineistolaji=havainto`, kun asema, aikaleima, kattavuus ja paikannin on kirjattu.
- ERA5 on `aineistolaji=reanalyysi`. Kun ERA5-ruutua käytetään Kuopion paikallisen lämpötilan sijaisena, mallin syötteen `luokka=A`, `korvaa_paikallisen_havainnon=true`, eikä sitä merkitä asemahavainnoksi.
- Jos FMI-asemaakin käytetään jonkin muun paikan sijaisena, itse havainto voi olla O, mutta sijoituspäätös ja sen epävarmuus on merkittävä erikseen.
- Sarjoja ei saa nimetä yhteiseksi “mitatuksi Kuopion lämpötilaksi” tai silottaa yhteen ilman erillistä johdettua aineistoa ja uutta provenienssia.

Perustelu: yhteinen suure helpottaa syötekerrosta, mutta luokkarajapinnan säilyttäminen ja `aineistolaji`-tarkenne estävät reanalyysin muuttumisen näennäisesti havaituksi paikallisarvoksi.

## 11. Arkkitehdin [A]-oletukset yhteenvetona

- [A] Kaikki kuun ensimmäisen UTC-vuorokauden raskaat haut estetään, koska tarkkaa kaappauksen kestoa ei annettu.
- [A] Kaikki saman proxyn lokitellut verkkovälit pidetään erillisinä, ei vain raskaat haut.
- [A] Actions-tuotokset viedään artefaktina PR:ään; automaattista push-oikeutta ei oleteta.
- [A] Ensimmäisessä täyden vuoden haussa käytetään dokumentoitua ERA5-proxyreittiä ja testattuja Kuopion koordinaatteja.
- [A] Kalibrointivuosi tarkoittaa syötemanifestissa täyttä UTC-kalenterivuotta; paikallisen vuoden rajojen käyttö vaatisi erillisen aikavyöhykepäätöksen.
- [A] ERA5:n käyttö Kuopion paikallisena sijaisarvona on mallinnusoletus A, vaikka ERA5 olisi julkaistu historiallinen reanalyysiaineisto.

## [?]-kysymykset valvojalle

1. **[?] Kalibrointivuosi:** Mikä on ensimmäisen Kuopion Actions-haun tarkka kalibrointivuosi ja hyväksyykö valvoja sen toteuttamisen täytenä UTC-kalenterivuotena? Lähtöaineisto ei anna yksikäsitteistä vuotta eikä aloitus- ja lopetusaikaa.
2. **[?] ERA5:n julkaisu:** Vahvistatko ennen CSV:n commitia ERA5/Open-Meteo-aineiston julkaisu-, lisenssi- ja lähdeviitevaatimukset? Niitä ei ole annettu lähtöaineistossa, eikä sopimus oleta julkaisuoikeutta pelkän teknisen saatavuuden perusteella.
3. **[?] Koordinointi ja PR-menettely:** Hyväksyykö valvoja, että tällä kierroksella rinnakkaisuus estetään vain lokitarkistuksin, ihmismenettelyllä ja saman workflow’n `concurrency`-asetuksella, ja että Actions-tuotokset viedään artefaktin kautta PR:ään ilman automaattista push-oikeutta? Samalla hyväksyttäisiin konservatiivinen koko kuun ensimmäisen UTC-vuorokauden raskaiden hakujen kielto.
4. **[?] UMM-minimitiedot:** Hyväksyykö valvoja julkiseen repoon tasan §4.6:n UMM-tapahtumatiedot eli sen, että UMM-haku tehtiin, sen alku- ja loppuajan, Actions-ympäristön, julkisen tekijäaliaksen ja salaisuustarkastuksen? Jos jopa nämä ovat liikaa, UMM-loki on jätettävä kokonaan pois eikä sitä saa korvata vapaamuotoisella merkinnällä.

## Muutokset v0.1.1 (3.12.2026)

- Arkkitehdin ratkaisut P1–P7 (Kimi, ogas3 katselmointi-ajo 46976016792, ogas3 PR #129) viety sellaisinaan: §2, §3.2, §3.3, §4.2, §4.3 sääntö 5, §4.5, §5 S-10 ja S-11, §8.1, testit T-41…T-50.
- Valvojan P6-päätös ehtoineen (ACI-Geno PR #26, kommentti 2.12.2026 23:02 UTC): kentät `tulos.manifesti_sha256` ja `ajotodiste.ehdokas_sha256`, §4.3 sääntö 10, §4.5:n ehdot 1–4, testit T-51 ja T-52. Kenttien nimet ja tiivisteen laskutapa ovat rakentajan toteutusehdotus valvojan ehtoihin; arkkitehti voi muuttaa.
- Valvojan [?] 2 (kalibrointivuosi) on työpäätös 2024 (PR #25:n kommentti). [?] 3 (ERA5:n lähdeviite ja lisenssi) tarkistetaan ihmistarkastuksessa ennen CSV:n yhdistämistä.
