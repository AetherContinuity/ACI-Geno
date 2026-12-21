# Tutkimuksen jatkosuunta — Markon linjaus 15.12.2026

**Päättäjä:** Marko Ruotsalainen. **Kirjannut:** Claude Markon tekstistä. **Tila:** voimassa.
Koskee TN-025-, WEM- ja RAJASIIRROT-työtä sekä yhteistyötä ChatGPT:n kanssa (`YHTEISTYO-MARKO-CHATGPT-CLAUDE.md`).

## Tutkimuskysymys

Suomen sähköjärjestelmän pitkäkestoinen energiakestävyys pohjoiseurooppalaisen energiajärjestelmän muuttuessa.
Tarkastelutilanne: kuuden vuorokauden kylmä ja vähätuulinen jakso Itämeren alueella vuonna 2029.

**Kohteena on kestävyys, ei pelkästään riittävyys.**

## Painopisteet

- MARI-markkinaintegraation vaikutukset ja fyysiset rajoitteet.
- Naapurimaiden samanaikainen sähkön tarve ja Suomen tuontivarmuus.
- Kotimaisen säädettävän tuotantokapasiteetin kehitys.
- Uuden sähkönkulutuksen määrä, ajoittuminen ja todellinen joustokyky.
- Korjaavien investointien ja institutionaalisten päätösten aikataulut (t₀ tunnistaminen, t₁ julkinen tunnustaminen,
  t₂ sitova korjaava päätös, t₃ fyysinen käyttöönotto).

## Rajaukset

- WEM on ensisijainen havaintoväline. Käytetään olemassa olevia mittauksia, RAJASIIRROT-aineistoa ja tutkimusasetelmia.
- Satama säilyy paikallisena sovelluskohteena. **K-TALVI v0.5:tä ei käynnistetä** (avoin idea, README § 19).
- **Asuntokantatutkimusta ei jatketa** (valmis tausta-aineisto `tieto/analyysit/pohjois-savo-asunnot/`).
- Erotetaan mitattu historiallinen käyttäytyminen, tulevaisuuden skenaariot ja tekniset kapasiteettirajat toisistaan.
- Ei uusia instrumentteja eikä rinnakkaisia tutkimusprojekteja ilman perusteltua tarvetta.

## Täydennys 15.12.2026 (Marko): aktiivinen vaihe

Seurantatila koskee sivupolkuja, ei tutkimusta. Seuraava työvaihe on **WEMin ulkoinen arviointi kirjallisuutta vasten**:
löydetyt tutkimukset alkuperäislähteistä; kysymysten, menetelmien ja mittareiden vertailu WEMiin; mitä on osoitettu
empiirisesti ja mitä vain mallinnettu; WEMin puutteet ja mahdollisesti omaperäiset havainnot; ACI:n oletuksia haastavat
tutkimukset. Painopiste: pitkäkestoinen varastointi, alueellisesti samanaikainen sähköpula, pohjoismainen riittävyys.
Työ: `tn-025-scenario-lab/WEM-EXTERNAL-LITERATURE-REVIEW-2026-12-15-TARKASTUS-CLAUDE.md`.

## Seurantatila

Kartoitus on tehty, eikä sitä aloiteta uudelleen. Tutkimus jätetään seurantatilaan, ja siihen palataan, kun jokin seuraavista
tuottaa aidosti uutta näyttöä:

| Käynnistin | Missä seurataan |
|---|---|
| Talvienergiatuen asetusluonnos lausunnolle (TEM072:00/2026) ja tarjouskilpailun ehdot: kesto, ympärivuotisuus, aktivointi, MW | Hankeikkuna (aci-policy-proxy); yhteistyötehtävät 1–2 |
| Uudet säävarman kapasiteetin investointipäätökset | `tieto/INVESTOINNIT.md` § 2 ja § 5.3 |
| Fingridin aluejako (kuukauden kuluessa HE 354/2026:n voimaantulosta) | `tieto/analyysit/datakeskukset-2026/` |
| WEM:n mittaukset talvella 2026–2027, erityisesti pitkä kylmä ja vähätuulinen jakso | WEM (aci-wem-cache) |
| MARIn käyttöönotto 9–10/2027 | RAJASIIRROT § 4 ja § 6.2–6.3 (MARIa edeltävä vertailutaso) |
| OGAS3:n kalenterimittaukset: Q-015 2/2027, Q-001 H3 3/2027, Q-011 ja Q-012 4/2027 | ogas3 `ennakkorekisteroinnit/TULOSTAULU.md` |
| mFRR-tuonti tiukoilla varteilla (DS 381; lisätty 21.12.2026) | WEM §14; `tieto/analyysit/wem-seuranta/README.md` |
| Ruotsin vientirajoitukset tai tarjousaluejaon muutos (lisätty 21.12.2026) | `tieto/analyysit/wem-seuranta/README.md` (rakenneriskit) |

Kokoava tilannekuva: `RESEARCH-SYNTHESIS-MARI-WEM-KUOPIO-2026-12-15-CHATGPT.md` ja sen tarkastus
`RESEARCH-SYNTHESIS-MARI-WEM-KUOPIO-2026-12-15-TARKASTUS-CLAUDE.md`.
