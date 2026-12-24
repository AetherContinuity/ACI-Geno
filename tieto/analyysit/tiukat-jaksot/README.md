# Tiukat jaksot: kesto, palautuminen, toistettavuus

**Tila:** kuvaileva perustaso. Menetelmä lukittu 16.12.2026 ennen talven 2026–27 dataa (`kuvaa.py`).
**Peruste:** Ruotsin strategisen reservin valmistelussa erotettiin aktivointiaika, kesto, palautuminen ja
toistettavuus (12 h → 2 h; PR #125). Tämä mittaa, mitä Suomen havaitut tiukat tilanteet ovat vaatineet samoilla käsitteillä.

## Aineisto ja määritelmä

- Syöte: WEM:n lukittu kalibrointi `aethercontinuity.github.io:tools/data/rp-margin-talvi-2025-2026.json`
  (hash 11b0dc5b68a2), 1.10.2025–31.3.2026, 17 470 varttia. Fingrid DS 373/374/342, CC BY 4.0.
- RP_margin = (tarjottu ylössäätö − max(0, aktivoitu)) / tarjottu ylössäätö.
- Tapahtuma = yhtäjaksoiset vartit, joilla RP_margin < raja. Rajat ovat kalibroinnin vyöhykerajat
  (0,6 / 0,4 / 0,2 / 0,05). Niitä ei valittu tätä analyysia varten.

## Tulos, talvi 2025–26

| Raja | Tapahtumia | Tunteja yht. | Pisin yhtäjaksoinen | ≤ 2 h | Eniten tunteja / vrk | Pisin peräkkäisten päivien putki |
|---|---|---|---|---|---|---|
| < 0,6 | 116 | 70,8 | 2,75 h | 96 % | 7,25 h (14.1.) | 3 |
| < 0,4 | 25 | 14,0 | 2,25 h | 96 % | 2,75 h | 1 |
| < 0,2 | 9 | 4,0 | 1,25 h | 100 % | 1,75 h | 1 |
| < 0,05 | 4 | 1,5 | 0,75 h | 100 % | 0,75 h | 1 |

Palautuminen: saman vuorokauden tapahtumien väli 0,25–10,25 h (raja 0,6), 0,25–7,5 h (raja 0,4).
Pisimmät tapahtumat olivat 13.10. ja 17.10.2025 sekä 30.1.2026. Lokakuun syy on selvittämättä [?].

## Mitä tämä tarkoittaa

1. **Keskitalvena korjauskyvyn niukkuus oli lyhytkestoista.** Kaikki tapahtumat kestivät alle 3 h, ja
   tiukemmilla rajoilla ne eivät toistuneet peräkkäisinä päivinä. Tämä on linjassa ACER:n (4 h akku kattaa
   75 % Baltian tapahtumista) ja Ruotsin 2 h vähimmäiskeston kanssa. **Se ei tue ACI:n monipäiväistä kehystä
   tämän talven osalta.**
2. **Talvi oli lämpötilaltaan keskitasoa** (ka −4,9 °C, alle −10 °C 20 % otostunneista; kalibrointitiedoston
   `_temperature_context`). Kuuden vuorokauden kylmää ja vähätuulista jaksoa ei havaittu, joten se ei ole
   mitattu eikä kumottu.
3. **Mittari ei näe kaikkea.** RP_margin mittaa säätöreservin jäljellä olevaa korjauskykyä, ei energiavajetta.
   Tuonnilla katettu monipäiväinen niukkuus näkyy hinnoissa ja tuonnissa, ei välttämättä tässä sarjassa.
   Tuloksesta ei siksi voi päätellä, että monipäiväistä riskiä ei ole. Siitä voi päätellä, että se ei ole
   näkynyt korjauskyvyn katoamisena.
4. **Yksi talvi.** DS 373 alkaa 3/2025, joten aiempia talvia ei voi mitata RP_marginilla.

## Täydennys 16.12.2026 (tulokseen ei kosketa)

- **Talvi ei ollut pelkkää keskitasoa.** Lämpötilan keskiarvo oli keskitasoa, mutta 8.1.2026 Suomen kulutus nousi
  kaikkien aikojen ennätykseen (15 279 MW aamupäivällä, 15 553 MW illalla; varttiarvoja). Lähtötaso sisältää siis
  yhden ennätyshuipun, jonka aikana säätöreservin niukkuus jäi lyhyeksi.
- **Syvin niukkuus ei ole pakkasilmiö.** 9.9.2026 RP_margin kävi 0 %:ssa (tarjottu 592 MW, aktivoitu 593 MW klo 17.15),
  syvemmällä kuin kertaakaan talvella 2025–26 (0/17 470 varttia miinuksella). Kalibrointitiedoston `_september_comparison`
  mukaan syy oli ydinvoiman huoltojen päällekkäisyys ja se, että kaukolämpö-CHP ei aja kesällä (CHP:n osuus
  kulutuksesta talvella 17–20 %, syyskuussa 9,5 %). Myös tämän talven syvimmät tapahtumat olivat lokakuussa.
- **Tulkinta (hypoteesi, ei mittaus):** käynnissä oleva CHP on talven korjauskyvyn puskuri. Kun CHP-kapasiteetti
  vähenee, talven tarjouskirja voi alkaa muistuttaa syksyn ohutta kirjaa. 9.9. ei ole talven ennakkokoe, mutta se
  näyttää, miltä korjauskyky näyttää ilman käynnissä olevaa CHP:tä. Talven 2026–27 mittaus samalla menetelmällä on testi.
- **Vastanäyttö (kirjattu 21.12.2026):** WEM §14:n K5-mittauksen (11.9.2026) mukaan suomalaisten osapuolten tarjouskirjan
  mediaani oli kesällä 1 010 MW ja talvella 1 059 MW (suhde 0,95), vaikka CHP ajoi kesällä 6–78 MW, ja RP_margin ei
  kesällä alittanut 40 %:a. Jos käynnissä oleva CHP olisi tarjonnan päälähde, kesän kirjan pitäisi ohentua selvästi.
  9.9.2026:n nollamarginaalin pääselitys voi siksi olla ydinvoiman huoltojen päällekkäisyys, ei CHP:n puuttuminen.
  Hypoteesia ei hylätä eikä vahvisteta ennen talven 2026–27 tulosta; tulos luetaan tätä vastanäyttöä vasten.

## Ajurit: mihin muutoksen pitäisi näkyä

Teho-ajurit tekevät tapahtumista tiheämpiä ja syvempiä. Pituutta tapahtumat saavat vasta, kun rajoitteena on energia
(tuonnin lähde ehtyy päiviksi). Tammikuun mittaus erottaa nämä kaksi.

| Ajuri | Odotettu jälki | Data |
|---|---|---|
| SE1:n marginaali kapenee | tuonti SE1:stä kylmällä jaksolla, NO/SE-altaat (SOURCE) → pidemmät tapahtumat | Fingrid DS 24/31, ENTSO-E A72 |
| CHP-kapasiteetti vähenee | tarjottu ylössäätö pienenee → tiheämmät tapahtumat | DS 373, `kapasiteettirekisteri/` |
| Joustamaton kulutus kasvaa | huippukulutus kasvaa ilman lämpötilan selitystä → syvemmät tapahtumat | DS 124, DS 178 |

## Aikajana 2026–2031 (koottu olemassa olevista lähteistä 16.12.2026)

| Vuosi | Tapahtuma | Lähde |
|---|---|---|
| 2026 | Säävarma kapasiteetti 15 634 MW (maksimi), 1 027 MW käyttövalmiudesta poistettu | `kapasiteettirekisteri/`, EV 22.5.2026 |
| 2026 | Liittymissopimukset yli 5 GW (nimellis, sis. jakeluverkko); **verkkoon tuloa ei tiedetä vuosittain** | `INVESTOINNIT.md` § 4 |
| 2026→2027 | Meri-Pori HVK:n kriisireservissä 2026 loppuun, paluu markkinoille alkuvuonna 2027 ilman päättymispäivää | `INVESTOINNIT.md` § 3 |
| 2027 | Talvienergiatuen asetus (TEM072:00/2026); investointituki 8 M€, mahdollisesti 8 + 8 M€ 2027–2028 | `INVESTOINNIT.md` § 5 |
| 2027 | Asetusluonnos 22.12.2026: 16 M€ 2027–2028, ≥ 5 MW, 10 v markkinoilla, ei aktivointiehtoa; TEM:n arvio 30–160 MW; voimaan 8.3.2027 | `INVESTOINNIT.md` § 5.5 |
| 2028 | Fingridin ERAA-kommentin mukaan CHP-poistumat voivat nostaa riskin yli standardin (2,1 h/a) jo 2028 | ERAA 2025 Annex Ig, s. 11 |
| 2028–2030 | ERAA 2025:n perustulos: FI LOLE 2–3 h/a, standardin riskivälin sisällä | ERAA 2025 Executive, kuvat 3 ja 7 |
| 2030 | Uutta säävarmaa kapasiteettia tarvitaan noin 1 000 MW; toteutuvaksi ennustetaan muutamia satoja MW; FID tai käytössä 83–88 MW | `INVESTOINNIT.md` § 2, § 4 |
| 2030 | KMA 2025: SE1:n keskimääräinen vuositase 14 → −1 TWh; Suomen kulutus 88 → 116 TWh | KMA 2025 s. 10, 15–16 (v0.4 § 7.3) |
| 2031 | Horisontin loppu | – |
| 2033 | Standardi ylittyy: LOLE 8–13 h/a; niukkuustapahtumat 1–4 GW, kesto tunneista 56 tuntiin ja **pitenee 2030-luvulla** | ERAA 2025 Annex Ig, s. 11; Executive |

**Puuttuu:** (1) kulutuksen verkkoon tulo vuosittain; (2) CHP-sulkemiset 2027–2031 laitoksittain; (3) ERAA 2025:n EVA:n jälkeiset
kapasiteetit. ERAA 2025:n Suomen kulutusoletus 2030 on 106,3 TWh (`../eraa-2025/`), noin 10 TWh alle KMA 2025:n 116 TWh:n.

**Havainto:** ERAA 2025 itse toteaa niukkuustapahtumien pitenevän 2030-luvulla (enintään 56 h). WEM:n kuuden vuorokauden
(144 h) jakso on siis ERAA:n pisintä mallinnettua tapahtumaa yli kaksi kertaa pidempi. Ero on perusteltava tai kirjattava
ACI:n oletukseksi.

## Seuraavaksi

- Talvi 2026–27 mitataan samalla skriptillä muuttamatta rajoja. Jos kylmä jakso toteutuu, sen tulos
  verrataan tähän perustasoon.
- Ennen sitä ei muuteta tulkintaa eikä lisätä uusia rajoja tähän tiedostoon.
