# TN-025 parametrirekisteri

`rekisteri-v0.1.json` on K-PÄÄTÖKSEN ([ennakkokirjaus](../K-PAATOS-ennakkokirjaus-v0.1.md)) lukujen ainoa lähde. `resolveri.py` lukee sen.

- Jokaisella luvulla on yksikkö, luokka (O/P/S/A/H/?) ja lähde. Luokan `?` luvulla ei ole arvoa eikä lähdettä.
- `get(id, variant)` on pakollinen luku: rekisteröimätön tunnus, luokka `?` tai puuttuva variantti on virhe.
- `optional(id)` palauttaa luokan `?` luvulle `None`; kutsuja raportoi tuloksen osasummana eikä korvaa puutetta nollalla.
- Vaihteluvälin parametrilta (esim. `smr_foak_capex_eur`) on pyydettävä `low` tai `high`. Keskikohta ei ole odotusarvo.
- `snapshot()` palauttaa ajossa käytetyt luvut ja niiden SHA256:n; tallennetaan ajon tuloksen mukana.

Vanhoja S1/S2-moduuleja ei ole vielä siirretty rekisteriin; niiden kovakoodatut luvut on lueteltu [S2:n parametrikatselmuksessa](../s2/PARAMETER-INTEGRATION-AUDIT-2026-12-07.md). Uudet K-PÄÄTÖS-ajot käyttävät vain rekisteriä.

Avoimet (`?`): HP2:n modernisoinnin CAPEX ja läpimenoaika, SMR:n rakentamislupavuosi, HaaS-lämmön hinta. Ne on täytettävä tai kirjattava vaihteluväleinä ennen K-PÄÄTÖKSEN ajoa.

## Säädösrekisteri (22.12.2026)

`saantely-v0.1.json` kirjaa mallin kustannuksiin vaikuttavat säädökset, joita WEM-seuranta ei kata: sähkövero (luokat I ja II), Fingridin kulutusmaksu ja sen rakenneuudistus, biomassan nollaluokitus ja 95 %:n sääntö päästökaupassa, COM(2026) 616, ETS2 ja RFNBO-säännön CO2-määräajat. Sähkömarkkinan säännöistä (MARI) rekisterissä on vain viite WEM-seurannan README:hen.

- Jokaisella säädöksellä on tila (voimassa / päätetty / ehdotus / neuvottelussa), lähde ja tarkistuspäivä. Arvot ovat päivättyjä jaksoja; päivä, jolle jaksoa ei ole, on virhe eikä nolla.
- Säädös ilman mallivaikutusta vaatii perusteen (`mallivaikutus_peruste`).
- `saantely.py`: `sahkokattila_lisa()` antaa sähkökattilan sähkölle veron ja jakeluverkon energiamaksun tunneittain, `chp_polttoaine()` CHP:n polttoaineen nollaluokituksen kanssa tai ilman, `tila()` ajon säädöstilan ja rekisterin SHA256:n tuloksiin.
- Herkkyyskytkimet: `sahkokattila_luokka_i`, `nollaluokitus_pois`.
- Havainto: `rekisteri-v0.1.json` `electricity_tax_class2_eur_mwh` = 0,63 pätee vain 31.3.2026 asti (1.4.2026 alkaen 1,35, huoltovarmuusmaksu nousi). K-PÄÄTÖKSEN rekisteriä ei muutettu; korjaus poikkeamana, jos K-PÄÄTÖS ajetaan myöhemmälle jaksolle.
- Avoimet: tehoreservilaki; jakeluverkon talviarkipäivän aikaraja on oletettu Fingridin mukaiseksi [H].
- Päivitys: säädöksen muutos kirjataan uutena arvojaksona tai tilamuutoksena, ei vanhaa korvaten.

### Finlex-tarkistus (22.12.2026)

`finlex_tarkistus.py` hakee rekisterin Finlex-säädökset (tunniste `finlex:VVVV/N`; nyt vain sähköverolaki 1260/1996) ajantasaistettuina aci-policy-proxyn kautta ja vertaa muutossäädösten luetteloa (`finlex:amendedBy`) tiedostoon `finlex-tila.json`. Lähtötila 22.12.2026: 35 muutossäädöstä, viimeisin 186/2026, ajantasaistettu 20.3.2026.

- Workflow `saantely-finlex` ajaa tarkistuksen kuun 12. päivä. Muutos kirjataan haaraan `saantely-finlex` ja siitä avataan issue; rekisterin arvot päivitetään käsin PR:nä.
- Finlex-ansa: `statute-consolidated/VVVV/N/fin@` palauttaa 404; ilman `/fin@` tulee versioluettelo, jonka jokaisessa versiossa on sama `amendedBy`.
- EU-säädökset ja Fingridin hinnasto eivät ole tarkistuksessa. Ne tarkistetaan käsin.
- `finlex-tila.json` on elävä tila, jota `--paivita` ja workflow muuttavat. Työtilan haut kirjataan hakulokiin muuttumattomina kopioina hakemistoon `finlex-tilat/<aika>.json`, jotta lokin tiiviste pysyy oikeana.
