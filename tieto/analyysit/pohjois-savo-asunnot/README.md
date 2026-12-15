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

## Aukot (jatko 15:n pyynnöstä puuttuu)

1. **Asuntokanta ja vakinaisesti asumattomat asunnot aikasarjana 1990–2024 alueittain:** ei StatFinin rajapinnassa
   15.12.2026. Rakennuskannan taulukoista on tarjolla vain vuosi 2025 (`15f6`); rakennukset maakunnittain 2005–2025 (`15f7`)
   on rakennuksia, ei asuntoja. Jatko 15:n vuosien 1989–2018 luvut on siis tarkistettava julkaisuista (asuntokantatilaston
   katsaukset), ei rajapinnasta. Vuoden 2025 aineistomuutos (pitkään asumattomien poisto aktiivisesta kannasta) koskee juuri tätä.
2. **Asuntokunnat ennen vuotta 2005:** ei rajapinnassa.
3. **Poistuma (purku):** ei omaa taulua; jatko 15:n mukaan nettomuutoksen ja uudistuotannon erotus on jäännös, ei purku.
4. **Hinnat maakuntatasolla ja ennen 2006:** ei haettu (13mx on kuntataso 2006–2025). Indeksisarjat (`13mz`, `15it`) ovat koko maan.
5. **Pohjois-Savon kunnat:** `15f6` haettiin kaikista kunnista; maakuntasumma vaatii kunta–maakunta-avaimen (2026), jota ei
   haettu. Ei arvattu.

Lähde: Tilastokeskus, StatFin, CC BY 4.0.
