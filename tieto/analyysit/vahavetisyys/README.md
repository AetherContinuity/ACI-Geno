# Kesän vähävetisyys: Iisvesi (luonnontila) ja Päijänne (säännöstelty)

Menetelmä lukittu ennen laskentaa: `ENNAKKOKIRJAUS-2026-12-21.md` (commit 1b2fe00, 16:02). Ei poikkeamia. Data: `../paijanne-iisvesi-saannostely/data/` (haettu 21.12.2026).
Skripti `analyysi.py`, tulokset `tulokset/`. Q30min = kesä–syyskuun pienin 30 vrk keskivirtaama osuutena oman jakson 1929–1963 keskivirtaamasta; W30min vastaava vedenkorkeus anomaliana (cm).

## 1. Onko luonnontilaisen Iisveden alivirtaama jo laskenut?

| Mittari | Jakso | Sen / 10 v (95 % LV) | p (HR) | |
|---|---|---|---|---|
| Iisvesi Q30min | 1929–2025 | 0,00 (−0,02 … +0,02) | 0,74 | **päätös** |
| Iisvesi Q30min | 1964–2025 | −0,03 (−0,06 … 0,00) | 0,054 | kuvaileva |
| Iisvesi W30min | 1964–2025 | −1,9 cm (−3,2 … −0,7) | 0,002 | kuvaileva |

**Päätössäännön mukaan: ei vielä havaittavissa** koko jaksolla. 1940-luvun kuivuus oli sarjan pahin, mikä tasaa pitkän jakson trendin.
Vuodesta 1964 alivirtaama ja kesän minimitaso laskevat (taso merkitsevästi), mutta tätä ei lukittu päätössäännöksi.

## 2. Tasaako Päijänteen säännöstely kuivien kesien alivirtaamaa?

| Kuivat kesät (Iisveden Q30min) | Päijänne Q30min A → B+C | Iisvesi Q30min A → B+C | p |
|---|---|---|---|
| alin viidennes | 0,56 → 0,64 | 0,45 → 0,53 | 0,11 |
| alin kolmannes (herkkyys) | 0,62 → 0,71 | 0,52 → 0,63 | 0,056 |

**Päätössäännön mukaan: ratkaisematon.** Lisäksi testi ei erottele: B+C-jakson kuivat kesät olivat Iisvedelläkin lievempiä kuin jakson A, joten Päijänteen suurempi alivirtaama selittyy jo sillä.

Erotussarja Päijänne − Iisvesi, kaikki vuodet (Holm kahden mittarin yli):

| Mittari | A → B → C (mediaani) | B vs A p (Holm) | C vs B p (Holm) | Pettitt |
|---|---|---|---|---|
| Q30min | +0,10 → +0,03 → +0,10 | 0,023 | 0,089 | 1974, p 0,43 |
| W30min | −2,4 → +11,2 → +21,1 cm | 0,008 | < 0,001 | 1982, p < 0,001 |

Säännöstelyjakson aikana Päijänteen kesän minimitaso on pysynyt 11–21 cm korkeammalla suhteessa Iisveteen, ja jaksolla B kesän alivirtaama oli suhteessa pienempi.
Säännöstely on pitänyt järven kesätasoa yllä ja jaksolla B pidättänyt vettä alivirtaamien kustannuksella; jaksolla C alivirtaamaero palasi lähelle jakson A tasoa (ei merkitsevä).

## 3. Monivuotinen kuivuus (kuvaileva)

| Vuosi | Iisvesi W30min | Päijänne W30min | Iisvesi Q30min | Päijänne Q30min |
|---|---|---|---|---|
| 1940 | −33 cm | −56 cm | 0,34 | 0,35 |
| 1941 | −38 cm | −63 cm | 0,28 | 0,32 |
| 1942 | −34 cm | −49 cm | 0,32 | 0,39 |
| 2025 | −21 cm | +6 cm | 0,45 | 0,56 |
| 2026 | −19 cm | −3 cm | 0,47 | 0,56 |

Ennen säännöstelyä Päijänne laski kuivuudessa enemmän kuin Iisvesi (−50…−63 cm). Kuivuudessa 2025–2026 Päijänteen kesätaso pysyi normaalina (+6 ja −3 cm), kun Iisvesi oli 19–21 cm alle oman tasonsa.
Kuivuus 2025–2026 oli kuitenkin alivirtaamaltaan lievempi kuin 1940–1942, joten säännöstelyn varaa ei ole koeteltu 1940-luvun mittakaavassa.

## Rajoitteet

- Päijänteen hitaus (iso valuma-alue) vaikuttaa alivirtaamaan säännöstelystä riippumatta.
- Päijännetunnelin vedenotto sisältyy Kalkkisten virtaamaan jaksoilla B ja C.
- Kaksi järveä; Iisveden kesätason lasku 1964–2025 on yhden aseman tulos.

## Onko 1939–1942-kuivuutta simuloitu Kymijoelle nykysäännöstelyllä? (tarkistettu 21.12.2026)

- **Valtakunnallinen simulointi** (Veijalainen ym. 2019, Sustainability 11(8):2450, doi:10.3390/su11082450): 1939–1942 sää nykyolosuhteissa.
  Kymijoelta vain Anjala, taulukko 2: havaittu keskivirtaama 1939–1942 136 m³/s, simuloitu nykyolosuhteissa 150 m³/s (+10 %).
  Säännöstelyoletusta ei kerrota; Päijänteen vedenkorkeuksia ei taulukoida (vain karttakuvat).
- **Päijänteen tulva- ja kuivuusriskiselvitys** on Kymijoen tulvariskien hallintasuunnitelman 2022–2027 toimenpide (ELY + SYKE; loppuraportti aikataulutettu 2024–2025).
  Tulvakartoitus alkoi 2023. Julkaistua kuivuusosaa ei löytynyt.
- **Saimaalle** vastaava simulointi on julkaistu (Veijalainen 2019, Saimaan ja Vuoksen kuivuussimuloinnit), mikä osoittaa menetelmän olevan SYKE:llä käytössä.

Johtopäätös: Kymijoelle ja Päijänteelle ei ole julkisesti saatavilla 1939–1942-tyyppisen kuivuuden simulointia nykysäännöstelyllä. Kysymys säännöstelyvaran riittävyydestä 1940-luvun mittakaavassa jää avoimeksi.
