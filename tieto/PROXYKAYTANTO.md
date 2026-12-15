# ACI:n Worker-proxyjen yhteinen käytäntö

Hyväksytty: yhdistetty 14.12.2026 (ACI-Geno #96). Koskee kaikkia `tieto/proxyt.json`-proxyja ja WEM-välimuistia.
Tavoite: satunnainen kävijä tai skripti ei voi kuluttaa rajallisia avaimia eikä Cloudflare-tilin kiintiötä.

## Säännöt

1. **Kävijä ei aiheuta ylävirran kutsua.** Julkiset sivut lukevat valmiin tiedoston (R2 tai repo), jonka
   ajastettu Worker tai Actions päivittää. Poikkeus kirjataan proxyn README:hen perusteluineen.
2. **IP-kohtainen raja kaikilla julkisilla reiteillä:** 30 pyyntöä / 60 s (Workers Rate Limiting -sidonta).
   Ylitys → 429 ja `retry-after`.
3. **Selaimen Origin rajattu:** `aethercontinuity.org`, `www.aethercontinuity.org`, `aethercontinuity.github.io`.
   Muu Origin → 403. Pyynnöt ilman Originia (työtila, Actions) sallitaan rajan 2 puitteissa.
4. **Parametrikatto:** vain nimetyt reitit ja datasetit; aikaikkuna enintään 31 vrk ja rivimäärä rajattu per kutsu.
5. **Yksi tahdistin per ylävirran avain.** Kaikki saman avaimen kutsut kulkevat yhden Durable Objectin kautta
   (Fingrid vähintään 2 s väli), myös eri Workereista.
6. **Varavaimia ei käytetä tuotannossa.** Ne otetaan käyttöön vain avaimen vaihdossa.
7. **`preview_urls = false`** kaikissa `wrangler.toml`-tiedostoissa. `/health` kertoo, onko rajoitin käytössä.

## Tila ja toteutusjärjestys (kartoitettu 15.12.2026)

Kartoitus: lähdekoodi (`env.*`-salaisuudet, Origin-tarkistus, ratelimit-sidonta, `/health`) ja kutsujat
(sivuston `tools/`, `papers/` = selain; ogas3 ja ACI-Geno Python/Actions). Lukuvaihe, ei muutoksia.

| Proxy | Ylävirran avain | Käytäntö | Kutsujat (selain / Python) | Järjestys |
|---|---|---|---|---|
| WEM-välimuisti (`aci-fingrid-acquisition/wem-cache`) | ei omaa (palvelusidonta Fingrid-proxyyn) | 1–3, 7 | WEM | tehty |
| aci-fingrid-proxy | `FINGRID_KEY` | 2–5, 7 (tahdistin 6 s) | WEM-varahaku, työtila | tehty 14.–15.12. |
| aci-transmission-proxy | `FINGRID_NEW_API_KEY` [?] kumpi avain | 2–4, 7 | WEM-varahaku | tehty 14.–15.12.; tahdistin puuttuu |
| aci-entsoe-proxy | `ENTSOE_SECURITY_TOKEN` | 2–4, 7 (v0.3.0) | WEM, HEM, Itämeri, Q-012 | tehty 15.12. |
| aci-corine-proxy | `COPERNICUS_CLIENT_ID/SECRET` (Sentinel Hub, kiintiö) | 2–4, 7 + 6 h välimuisti (1.0.0) | BEM, HEM | tehty 15.12. (#5) |
| aci-nve-proxy | `NVE_API_KEY` | 2–4, 7; välimuisti ennallaan (v13.0) | HEM, BEM, era5_tuntisarja.py | tehty 15.12. (#4) |
| aci-bem-proxy | `FINBIF_TOKEN` | 2–4, 7 + 6 h välimuisti (0.2.0) | BEM | tehty 15.12. (#3, #4) |
| aci-policy-proxy | ei (Hankeikkuna, Eduskunta, Finlex) | ei mitään; CORS * | 4 / 4 | 5. |
| aci-pxweb-proxy | ei (Tilastokeskus, Verohallinto) | ei mitään; CORS * | 1 / 5 | 6. |
| aci-ecb-proxy | ei | ei mitään; CORS * | 2 / 2 | 7. |
| aci-baltic-proxy | ei (Elering, ENTSOG) | ei mitään; CORS * | 1 / 3 | 8. |
| aci-amoc-proxy | ei | ei mitään; CORS * | 4 / 0 | 9. |
| aci-yva-proxy | ei (ymparisto.fi, HTML) | ei mitään; CORS * | 0 / 6 | 10. (kohde estänyt 406 kuormasta 2.12.) |
| aci-metsa-proxy | ei (Metsäkeskus WFS, AWS Open Data) | ei mitään; CORS * | 0 / 2 | 11. |
| aci-avoimuus-proxy | ei (VTV) | ei mitään; CORS * | 0 / 2 | 12. |
| aci-lausunto-proxy | ei | ei mitään; CORS * | 0 / 0 | poistettava: tarpeeton (`asiakirjat` Hankeikkunasta, 5.9.2026) |
| aci-haka-proxy (yksityinen; MCP-yhdyskäytävä, myös Corvus/Tikka-alusta) | ei suoraan; palvelusidonnat entsoe, nve, pxweb, ecb, policy ja **aci-fingrid-acquisition** (oma Fingrid-avain `FINGRID_API_KEY` [?] kumpi avain) | Bearer-tunniste (`MCP_TOKEN`, `INGEST_TOKEN`), Origin hylätään ingest-reitillä; IP-raja ja tahdistin puuttuvat (README) | MCP-asiakkaat, Actions (4 workflowta) | 4. (tunniste suojaa; lisätään raja) |

Palvelusidonnan kautta tulevissa pyynnöissä ei ole `cf-connecting-ip`-otsaketta, joten IP-raja laskee ne
yhteen avaimeen ("tuntematon"). Haka ja WEM-välimuisti jakavat siis kumpikin oman kohteensa rajan muiden
palvelusidontakutsujien kanssa; nykyiset määrät (välimuisti ≤ 10 / min, Haka yksittäisiä vuorokausihakuja) mahtuvat.

**Ansat, jotka löytyivät 15.12.2026:**
- **Haara tuotantoon ennen yhdistämistä:** corine- ja NVE-proxyn Cloudflare-käännös vie jokaisen haaran tuotantoon (sama kuin
  corinessa 22.9.2026). Korjaus vain hallintapaneelista: Settings → Build → Branch control, tuotantohaara `main`, muiden
  haarojen käännökset pois. Kunnes korjattu: testaa haara ennen pushia, koska push = julkaisu.
- **wrangler 3 ohittaa `[cache]`- ja `[[ratelimits]]`-asetukset hiljaa** (bem-proxy: `/health` näytti rajoitin=false).
  Jos repossa on `package.json`, wranglerin oltava ^4. Tarkista `/health`:n `rajoitin` jokaisen julkaisun jälkeen.

Järjestys: ensin avaimelliset (kiintiö voi kulua), sitten selaimesta kutsutut avoimet, lopuksi vain Pythonista
kutsutut. Avoimissa riski on kohteen esto (vrt. ymparisto.fi 406), ei avaimen menetys.

Muutos kuhunkin proxyyn tehdään omana PR:nä sen repoon. Työtilan haut käyttävät omaa User-Agentia
(PROXYOPAS) ja noudattavat rajaa 2; raskaat haut Actionsiin.
