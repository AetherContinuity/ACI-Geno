# ACI:n Worker-proxyjen yhteinen käytäntö

Hyväksytty: (odottaa Markon yhdistämistä). Koskee kaikkia `tieto/proxyt.json`-proxyja ja WEM-välimuistia.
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

## Toteutusjärjestys (niukin avain ensin)

| Proxy | Ylävirran rajoite | Tila |
|---|---|---|
| WEM-välimuisti (`aci-fingrid-acquisition/wem-cache`) | Fingrid-avain | säännöt 1–3, 6–7 PR:ssä aci-fingrid-acquisition#1; 5 puuttuu |
| aci-fingrid-proxy | Fingrid-avain (2 kpl, toinen vara) | tarkistamatta |
| aci-transmission-proxy | Fingrid-avain [?] | tarkistamatta |
| aci-entsoe-proxy | ENTSO-E-token (1 kpl) | tarkistamatta |
| aci-corine-proxy, aci-metsa-proxy | Sentinel Hub -kiintiö [?] | tarkistamatta |
| aci-nve-proxy, aci-baltic-proxy | avoin data | tarkistamatta |
| aci-pxweb-proxy, aci-policy-proxy, aci-ecb-proxy, aci-yva-proxy, aci-avoimuus-proxy | avoin data, kohteen ehdot | tarkistamatta |

Muutos kuhunkin proxyyn tehdään omana PR:nä sen repoon. Työtilan haut käyttävät omaa User-Agentia
(PROXYOPAS) ja noudattavat rajaa 2; raskaat haut Actionsiin.
