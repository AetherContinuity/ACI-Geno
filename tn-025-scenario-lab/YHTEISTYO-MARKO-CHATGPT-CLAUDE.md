# Yhteistyö: Marko, ChatGPT ja Claude

**Päätetty:** 15.12.2026 (Marko). **Laatija:** Claude. **Tila:** käytössä.
Koskee TN-025/WEM-tutkimusta ja OGAS3:n rajausta "kenelle energiamurroksen riski siirtyy, ja näkyykö se maksajalle".
Tutkiva sarja, ei Q-kysymys eikä tulostaulun rivi.

## Työnjako

| Osapuoli | Vastuu |
|---|---|
| Marko + ChatGPT | Institutionaalinen puoli: aikajana t0–t3, viestintä, kuka tiesi mitä ja milloin, miksi tieto ei muutu päätöksiksi |
| Claude | Data ja mittaus: tuonti, säätösähkö, WEM, Kuopion mallit, kaikki aineistosta laskettava |
| Molemmat | Tarkastavat toistensa työn |

Aikajanan merkinnät (jatko 01): t0 riskin tekninen tunnistus, t1 julkinen viestintä, t2 sitova korjauspäätös,
t3 fyysisen kapasiteetin käyttöönotto.

## Säännöt

1. **Viestit kulkevat repon kautta.** Jokaisessa tiedostossa tekijä ja tila (alustava / lähteestä tarkistettu / laskettu).
2. **Toisen tekstiä ei muokata.** Korjaukset ja huomiot erillisenä `…-TARKASTUS-<pvm>.md`-tiedostona, jossa jokaisesta
   kohdasta: pitää / ei pidä / tarkistamatta, ja lähde.
3. **Jokainen luku tarkistetaan lähteestä ennen käyttöä,** tekijästä riippumatta (OGAS3 CLAUDE.md, ulkoiset mallit).
4. **Mallien yksimielisyys ei ole näyttöä.** Kolme mallia tai ihmistä, jotka päätyvät samaan tulkintaan samoista lähteistä,
   ovat yksi havainto. Riippumatonta näyttöä ovat vain lähdedata ja mittaukset. Yhteinen hypoteesi pidetään erillään
   riippumattomasta näytöstä.
5. **Vastanäyttö kirjataan.** Institutionaalisen viiveen hypoteesi on helppo vahvistaa ja vaikea kumota. Jokaisen tulkinnan
   viereen kirjataan, mikä sen kumoaisi ja onko sellaista löytynyt (esim. jatko 02: korjausprosessi on käynnissä).
6. **Uusi aihe vain rajauksen kautta (15.12.2026).** Aihe otetaan työn alle vain, jos se vastaa OGAS3-rajauksen kysymykseen
   ("kenelle energiamurroksen riski siirtyy, ja näkyykö se maksajalle") ja liittyy johonkin kolmesta: WEM (fyysinen kestävyys),
   Satama/K-PÄÄTÖS (Kuopion paikallinen ratkaisu), OGAS3:n kalenterin mittaukset. Muuten se kirjataan ideana yhdelle riville
   (`tn-025-scenario-lab/README.md` § 19 tai vastaava), ei muistiinpanosarjaksi. Peruste: 17 jatkomuistiota 15.12.2026.
7. **Lukittuja ennakkokirjauksia ei muuteta** (K-TALVI, K-PÄÄTÖS, S2, OGAS3 Q:t). Muutos = poikkeama.

## Kolme yhteistä tehtävää

| # | Tehtävä | Data (Claude) | Tulkinta (Marko + ChatGPT) | Käynnistyy |
|---|---|---|---|---|
| 1 | **Fingridin ehdot vs säädösteksti.** Fingridin toistuvat ehdot: pitkäkestoisuus, ympärivuotisuus, nopea aktivointi (2.12.2024, eriävä mielipide 28.5.2025). Mitkä ovat TEM072:n asetusluonnoksessa? | Hankeikkunan seuranta (aci-policy-proxy), luonnoksen teksti, mekaaninen ehto-ehdolta vertailu | Erojen merkitys ja perustelut | Kun TEM072:n asetusluonnos on lausunnolla (suunniteltu joulukuun alku 2026; 15.12. ei vielä asiakirjoja) |
| 2 | **Tarvearvio vs tuettava kapasiteetti.** Fingridin noin 1 000 MW säävarmaa kapasiteettia vuosikymmenen vaihteeseen vs tarjouskilpailun MW, kestovaatimus, valmistumisajat. Aikajanan t2 numeroina. | Asetuksen ja tarjouskilpailun luvut, Fingridin arvion lähde | Miksi ero syntyi, kuka sen hyväksyi | Kun tarjouskilpailun ehdot julkaistaan |
| 3 | **Toteutunut tuonti vs oletettu tuonti.** RAJASIIRROT § 6.2: talvella 2025–2026 Viro ei tuonut Suomeen tiukkoina tunteina (FI vei Viroon 90 % ≥ 150 €/MWh -tunneista). Miten tuonti esitetään talviarvioissa ja päätösasiakirjoissa? Näkyykö Viron siirtokapasiteetti saatavana tuontina? | § 6.2 ja jatkosarjat (säätösähkö samoille tunneille) | Testaa jatko 01:n hypoteesin: teknisen arvion ehdollisuudet katoavat viestinnässä | Nyt |

Ensimmäinen tarkastustehtävä ChatGPT:lle: etsi RAJASIIRROT § 6.2:n laskelman heikot kohdat
(`tieto/analyysit/tuontivarmuus-2026/`, menetelmä `analysoi.py`:n docstringissä).

## Tiedostot

- Marko + ChatGPT: `RESEARCH-NOTE-MARI-WEM-KUOPIO-2026-12-15-CHATGPT.md` + `-ADDENDUM-01.md`, `-ADDENDUM-02.md`
- Claude: `tieto/RAJASIIRROT.md` (§ 6, 6.1, 6.2, 9), `tieto/analyysit/dsr-2026/`, `tieto/analyysit/tuontivarmuus-2026/`
- Tarkastukset: `RESEARCH-NOTE-MARI-WEM-KUOPIO-2026-12-15-TARKASTUS-CLAUDE.md`
