# Kapasiteettirekisteri: Suomen tuotantokapasiteetin seuranta

Päätetty 15.12.2026 (Marko: "Päätä itse"). Ei uusi mittari: tilannekuvat INVESTOINNIT.md:n aikasarjoja varten.

**Ensisijainen lähde: Energiaviraston voimalaitosrekisteri** (xlsx, Markon toimittama, päivitetty 22.5.2026, sha256 c7f281baa4f3…).
Kattaa kaikki koot ja sisältää sarakkeen "käyttövalmiudesta poistettu". Ote: `ev-voimalaitosrekisteri-2026-05-22-saavarma.csv`
(säävarmat laitokset), kooste `…-kooste.json`. Haltijoiden ilmoitukset; Energiavirasto ei varmenna. Automaattista latausosoitetta ei
löydetty 15.12.2026; uusi versio pyydetään Markolta tai haetaan selaimella, kun rekisteri päivittyy.

- Säävarma kapasiteetti (muut kuin tuuli ja aurinko): maksimi 15 634 MW, tuntiteho 15 037 MW; käyttövalmiudesta poistettu 1 027 MW.
- Hanasaari ja Salmisaari puuttuvat rekisteristä (poistettu); Martinlaakso 157 MW poistettu, 37 MW jäljellä; Vaskiluoto 3 164 MW ja
  Naistenlahti 1 129 MW poistettu; Kymijärvi 1 125 MW poistettu (45 MW jäljellä); Röyttä, Tornio 43 MW (maakaasu) mukana.
- Vaskiluoto 2 (kivihiili, 230 MW) ja Meri-Pori (565 MW, reservissä) yhä rekisterissä.

**Toissijainen lähde: ENTSO-E A71** (alla). **Menetelmä.** Neljännesvuosittain (tammi, huhti, heinä, loka; ei kuukausikaappauksen ikkunassa) haetaan ENTSO-E A71
(asennettu kapasiteetti yksiköittäin, artikla 14.1.B) kuluvalle ja edelliselle vuodelle `hae.py`:llä ja verrataan `vertaa.py`:llä.
Muutokset kirjataan INVESTOINNIT.md:n §2–3:een lähteineen. Säävarma = B01, B04, B05, B06, B08, B11, B12, B14, B20 [A].

**Kattavuus.** Vain ≥ 100 MW yksiköt. Lappeenrannan ja Tornion kaasumoottorit (noin 40 MW) eivät näy; ne seurataan INVESTOINNIT.md:n
§2:ssa hanketasolla.

## Tilannekuva 15.12.2026

- FI 2025: 51 yksikköä, 13 738 MW; 2026: 52 yksikköä, 14 168 MW.
- Ainoa muutos: Kosolankankaan tuulivoimapuisto +430 MW (B19). Säävarma kapasiteetti ei muuttunut.

**Havainto: rekisteri ei näytä sulkemisia.** A71 2026 listaa yhä yksiköitä, jotka on suljettu:

| Yksikkö | Tyyppi | MW A71:ssä | Suljettu | Lähde |
|---|---|---|---|---|
| Hanasaari | kivihiili (B05) | 210 | 2023 | Malmipuro ym. 2026, viite [10] (Helen) |
| Salmisaari | kivihiili (B05) | 155 | 2025 | Malmipuro ym. 2026, viite [11] (Helen) |
| Martinlaakso | muu fossiilinen (B20) | 167 | 5/2025 | Malmipuro ym. 2026, viite [13] (Yle) |

Vähintään 532 MW rekisterin säävarmasta kapasiteetista on poistunut. Muiden B05-yksiköiden (Kristiina, Vaskiluoto, Tahkoluoto,
Kymijärvi) tila tarkistamatta [?]. Meri-Pori on reservissä ja palaa markkinoille 2027 (INVESTOINNIT.md §3).
Energiaviraston rekisteri on näissä ajan tasalla. Seuraus: A71 kelpaa lisäysten seurantaan, ei poistumien. Poistumat kirjataan erikseen lähteistä, ja rekisterin viive on itse
seurattava luku (rekisterissä oleva mutta toteutuneesti suljettu MW).

Lisenssi: ENTSO-E Transparency Platform -data, käyttöehtojen mukaan; vain koosteet ja yksikköluettelo.
