# Pohjois-Savon asunto- ja väestöaineisto (StatFin)

**Noudettu 15.12.2026** Marko + ChatGPT:n pyynnöstä (`tn-025-scenario-lab/…-CHATGPT-ADDENDUM-15.md`, "Ensimmäinen alueellinen
koe"). Työnjako: Claude noutaa ja kuvaa aineiston; laskenta ja tulkinta Marko + ChatGPT. Ei laskentaa eikä tulkintaa tässä.

- `hae.py syote.json hakuloki-raaka.json`: aci-pxweb-proxy, GET-metatiedot + rajattu POST (json-stat2), 12 pyyntöä, 0 virhettä.
- `syote.json`: jokaiselle taululle metatiedot, kysely ja vastaus sellaisenaan; sha256 kentässä.
- Aluejako: taulukoiden oma `alue_23_20260101` (vuoden 2026 aluejako koko sarjalle), ei omaa vakiointia. Kuntaliitokset on siis
  vakioitu Tilastokeskuksen toimesta 2026 jakoon. `13mx` käyttää eri luokitusta (`kunta_1_20150101`).
- Lukuohje: json-stat2:n `dimension[k].category.index` on sanakirja koodi → sijainti (ei lista); arvot ovat `value`-listassa
  ulottuvuuksien `id`-järjestyksessä, viimeinen nopeimmin vaihtuva.

## Taulut ja kattavuus

| Taulu | Sisältö | Alue | Jakso | Huom. |
|---|---|---|---|---|
| vaerak/11ra | väkiluku | koko maa, MK11 Pohjois-Savo, Kuopio | 1990–2025 | |
| asku/15gq | asuntokunnat, asuntoväestö | koko maa, MK11 | 2005–2025 | |
| asku/15fh | asuntokunnat asuntokunnan koon mukaan | koko maa, Kuopio | 2005–2025 | kuntataso; maakuntaa ei taulussa |
| raku/156f | uudet asunnot (kpl): luvat, aloitetut, valmistuneet | koko maa, MK11 | 1995M01–2026M10 | kuukausittain |
| raku/15f6 | asunnot käytössäolon mukaan (vakinaisesti asuttu / ei vakinaisesti asuttu) | koko maa ja kaikki kunnat | **vain 2025** | maakuntaa ei taulussa; kuntien summaus vaatii kunta–maakunta-avaimen |
| ashi/13mx | vanhojen osakeasuntojen neliöhinnat ja kauppamäärät | Kuopio | 2006–2025 | talotyypit |

Tarkistusluvut (ei tulkintaa): MK11 väkiluku 265 040 (1990) ja 248 512 (2025); MK11 valmistuneita uusia asuntoja 1995–2024
yhteensä 37 365; Kuopio 2025: 73 783 asuntoa, joista 66 928 vakinaisesti asuttuja ja 6 855 ei vakinaisesti asuttuja.

## Täydennys passiivitietokannasta (Markon pyyntö 15.12.2026)

- `hae_passiivi.py syote-passiivi.json hakuloki-passiivi-raaka.json`: 10 pyyntöä, 0 virhettä. Raakavastaukset sisältävät
  json-stat2-alaviitteet (`note`, ulottuvuuksien `note`) kokonaisina; metatiedot erikseen.
- `luokitusavain-kunta-maakunta-2026.csv`: Tilastokeskuksen "Kuntien ja maakuntien 2026 välinen luokitusavain"
  (`kunta_1_20260101#maakunta_1_20260101`), luettu stat.fi-sivulta (data.stat.fi-rajapinta estetty työtilasta), 308 kuntaa.
  **Tarkistettu:** kuntien väkiluvut summautuvat täsmälleen maakuntalukuihin kaikissa 19 maakunnassa vuosina 2024 ja 2025
  (11ra), ja kuntajoukko on sama kuin 11ra:n. Pohjois-Savo 19 kuntaa.
- `tarkistus-passiivi.txt`: tarkistusten tuloste (aluejaot, luokkien nimet, päällekkäiset vuodet, alaviitteet).

| Pyyntö | Taulu | Sisältö | Alue | Jakso | Aluejako (alaviite) |
|---|---|---|---|---|---|
| 1 | asas 115a | asuntokunnat, asuntoväestö, asumisväljyys (10 tietoa) | koko maa, MK11, 19 PS-kuntaa | 1990–2024 | 1.1.2025, osakuntaliitokset poikkeuksia |
| 2 | asas 116a | asuntokunnat koon ja talotyypin mukaan | koko maa, 19 PS-kuntaa | 1985–2024 | 1.1.2025 |
| 3 | asas 116f | asunnot talotyypin ja käytössäolon mukaan | kaikki 308 kuntaa | 2024 | 1.1.2025 |
| 4 | asas 006 | asunnot talotyypin ja käytössäolon mukaan | kaikki 311 kuntaa | 2017 | **1.1.2018** |
| 5 | — | asuntokanta 2005 | — | — | **ei löytynyt** (asas, rak, rakke, ras läpikäyty; vanhin käytössäolotaulu on 006/2017) |
| 6 | luokitusavain | kunta → maakunta | 308 kuntaa | 2026 | 1.1.2026 |

Tarkistushavainnot (kuvailevat):
- **Aluejako vaihtelee tauluittain:** 11ra 1.1.2026; 115a, 116a, 116f 1.1.2025; 006 1.1.2018 (311 kuntaa: Honkajoki, Pertunmaa
  ja Valtimo eivät ole vuoden 2026 jaossa). Pohjois-Savon 19 kuntaa ovat samat kaikissa; 006:n vertailu muihin vaatii
  liitosten käsittelyn muissa maakunnissa.
- **Talotyypin määritelmä muuttui:** 006 (2017) "Erillinen pientalo / Rivi- tai ketjutalo / Asuinkerrostalo / Muu rakennus";
  116f (2024) Rakennusluokitus 2018 "Omakoti- ja paritalot / Rivitalot / Kerrostalot / Muut rakennukset". 116f:n alaviite:
  talotyyppi on vuodesta 2005 muodostettu Rakennusluokitus 2018:n pohjalta. Talotyypeittäisiä lukuja 2017 ja 2024 ei pidä
  verrata suoraan; käytössäolon luokat ovat samat.
- **116f korjattu 14.1.2026** (rakennusvuosiluokka 2020 → 2020–) alaviitteen mukaan.
- **Passiivi 115a ja nykyinen 15gq ovat identtiset** päällekkäisinä vuosina (asuntokuntia, koko maa ja MK11, 2005–2024
  tarkistetut vuodet). Sarjat voi ketjuttaa ilman tasoeroa näiltä osin.

## Aukot (jatko 15:n pyynnöstä puuttuu)

1. **Asuntokanta ja vakinaisesti asumattomat asunnot aikasarjana 1990–2024 alueittain:** ei StatFinin rajapinnassa
   15.12.2026; käytössäolon mukaan vain poikkileikkaukset 2017 (006), 2024 (116f) ja 2025 (15f6). Rakennuskannan taulukoista on tarjolla vain vuosi 2025 (`15f6`); rakennukset maakunnittain 2005–2025 (`15f7`)
   on rakennuksia, ei asuntoja. Jatko 15:n vuosien 1989–2018 luvut on siis tarkistettava julkaisuista (asuntokantatilaston
   katsaukset), ei rajapinnasta. Vuoden 2025 aineistomuutos (pitkään asumattomien poisto aktiivisesta kannasta) koskee juuri tätä.
2. **Asuntokunnat ennen vuotta 2005:** täydennetty (115a 1990–, 116a 1985–).
3. **Poistuma (purku):** ei omaa taulua; jatko 15:n mukaan nettomuutoksen ja uudistuotannon erotus on jäännös, ei purku.
4. **Hinnat maakuntatasolla ja ennen 2006:** ei haettu (13mx on kuntataso 2006–2025). Indeksisarjat (`13mz`, `15it`) ovat koko maan.
5. **Pohjois-Savon kunnat:** täydennetty luokitusavaimella (tarkistettu väkiluvuista).

Lähde: Tilastokeskus, StatFin, CC BY 4.0.
