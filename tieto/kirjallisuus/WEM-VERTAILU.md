# WEM ja kirjallisuus: ulkoinen vertailu (kierros 1)

**Aloitettu 15.12.2026** Markon linjauksen täydennyksestä: hyödynnetään muiden tutkijoiden samansuuntaisia tutkimuksia WEMin ja
ACI:n tutkimusajattelun ulkoiseen arviointiin. Laatija: Claude. Tila: kierros 1, alustava.
Periaate: luetaan alkuperäislähteestä; jokaisesta tutkimuksesta merkitään, mitä luettiin (koko teksti / tiivistelmä / toisen käden).
Erotetaan **havaittu** (empiirinen) ja **mallinnettu**. Tekstit omin sanoin, ei kopioita.

## 1. Tutkimukset ja varmennuksen taso

| # | Tutkimus | Luettu | Alue | Menetelmä | Havaittu vs mallinnettu |
|---|---|---|---|---|---|
| K1 | Koivunen & Syri 2024, *Analysis of Severe Scarcity Situations in Finland's Low Carbon Electricity System Until 2030*, Energies 17(23) 5928, doi:10.3390/en17235928 | **koko teksti** (Aalto ACRIS, avoin) | FI, EE, LV, LT, SE1–4, NO1–5, DK1–2 | PLEXOS 9.2, 2024 ja 2030, 35 säävuotta 1982–2016 (ERAA 2022 PECD), ei investointioptimointia | mallinnettu; havaitut tapahtumat (tammikuu 2024, 15 100 MW 2016) vain kontekstina, ei validointia |
| K2 | Malmipuro, Syri, Koivunen & Heenatigala Kankanamge 2026, *Capacity adequacy in the electrifying Nordic and Baltic region*, Energy 360, 141681, doi:10.1016/j.energy.2026.141681 (CC BY) | **koko teksti lukematta** (ScienceDirect ja Aaltodoc estävät automaattiluennan); luettu Aallon tiedote 22.6.2026 ja Zenodo-aineiston kuvaus | Pohjoismaat ja Baltia, tulokset FI 2030 | PLEXOS (K1:n malli), FI 2030, 10 säävuotta 2007–2016 (aineisto) | mallinnettu |
| K3 | Li, Basu, Watson & Russchenberg 2021, *A Brief Climatology of Dunkelflaute Events over and Surrounding the North and Baltic Sea Areas*, Energies 14(20) 6508, doi:10.3390/en14206508 | **koko teksti** (MDPI, avoin) | 11 maata, mm. FI, SE, NO, LT (EE, LV pois) | Renewables.ninja (MERRA-2) 1985–2016, ERA5; tapahtuma = tuuli ja aurinko molemmat < 20 % yli 24 h | simuloitu tuotanto (kapasiteetti 2016 tasolla), lyhyt validointi TSO-dataa vasten |
| K4 | Kittel, Roth & Schill 2026, *Long-duration electricity storage needs for coping with Dunkelflaute events in Europe*, Nature Communications (doi-sivu ei aukea) | **arXiv 2411.17683 koko teksti**; lehtiversio lukematta | 33 maata (EU27 ym.), Pohjoismaita ei käsitellä erikseen | VREDA/VMBT + DIETER, 35 säävuotta 1982–2016, monikynnys | mallinnettu (2050-tyyppinen täysin uusiutuva järjestelmä) |
| K5 | Kittel & Schill, *Quantifying the Dunkelflaute* / *Multi-threshold time series analysis…*, arXiv 2410.00244 (v1–v4) | tiivistelmä | Eurooppa | 38 säävuotta, monikynnys | säädata (havaittu historiallinen sää) |
| K6–K9 | Grams ym. 2017 (Nature Climate Change); Bloomfield, Brayshaw & Charlton-Perez 2020 (Meteorol. Appl.); Olauson, Bergkvist & Widén 2017; Staffell & Pfenninger 2018 (Energy) | **ei uudelleenluettu tällä kierroksella**; siteerattu WP-001:ssä ja SP-001:ssä | — | — | — |
| K10 | Jääskeläinen ym. 2018 (kuivuus, Suomen vesivoima) | ei uudelleenluettu; siteerattu ACI-korpuksessa | — | — | — |

## 2. Mitä muut ovat osoittaneet (alkuperäisestä, kierros 1)

- **K1 (s. 9–17):** Suomen 2030 perustapauksessa niukkuustunteja (hinta 3 999 €/MWh) keskimäärin 2,09 h/a; OL3 poissa tammikuussa
  9,17 h/a. Niukkuutta 10 säävuodessa 35:stä, yli 10 tuntia vain kahdessa. Jäännöskuorman huippu 17,2 GW (säävuosi 2007).
  Kahden viikon jäännöskuorman heilahtelu noin 14 GW. Äärimmäiset tilanteet pahenevat, vaikka keskimääräinen jäännöskuorma
  laskee. Kysyntäjousto oletettu 10 %:ksi vuoden huippukuormasta (FI 1 689 MW 2030), portaittain 200–1 000 €/MWh; kirjoittajat
  pitävät sitä suurena epävarmuutena. LOLE/EENS ei laskettu ERAA-menetelmällä. Rajasiirtojen samanaikaisuus vain osin:
  73 kalliista tunnista 4 johtui muista alueista. Kirjoittajat: monisolmumalli tarvitaan.
- **K2 (tiedotteen tasolla):** ensimmäiset puutteet 2030-luvun alussa; suurin riski alkutalven kylmissä vähätuulisissa jaksoissa;
  sähköautojen latauksen ajoitus ratkaisee paljon; CHP:n säilyttäminen tärkeää; Ruotsi ja Norja vakaampia vesivoiman vuoksi.
  Kestoja ja lukuja ei tiedotteessa. **Tarkistettava koko tekstistä.**
- **K3 (luvut 3–5):** yli vuorokauden tapahtumat lähes kaikki loka–helmikuussa, noin 50–100 h/kk/v marras–tammikuussa (Ruotsi yli
  150 h). Saksassa pisin 4–5 vrk. Naapurimaiden tapahtumien korrelaatio noin 0,3–0,4 (DK–SE 0,5–0,6); kaikissa 11 maassa
  yhtä aikaa harvoin. Yhdistetyn järjestelmän tapahtumataajuus putoaa yksittäisten maiden 3–9 %:sta noin 3,5 %:iin. Ajureina
  paikallaan pysyvät korkeapaineet ja laaja matala pilvi. Kirjoittajat kutsuvat verkkoanalyysiä alustavaksi.
- **K4:** äärimmäiset kuivuudet määräävät pitkäkestoisen varastoinnin mitoituksen. Maantieteellinen tasaus pienentää mediaanitarvetta,
  mutta **maksimi muuttuu vähän** ilman vetykauppaa tai täyttä kuparilevyä (232/378 TWh saarekkeina vs 206/385 TWh TYNDP-
  siirroilla). Pahin tapahtuma talvi 1996/97, monessa maassa yhtä aikaa, kuukausien mittainen ja vuodenvaihteen yli; sen sisällä
  päivistä kahteen–kolmeen viikkoon kestäviä hyvin heikkoja jaksoja. Rajaukset: ei vesivoimakuivuutta, täydellinen ennakointi.
- **K5:** tulokset riippuvat voimakkaasti kynnyksestä; yksittäiset kalenterivuodet eivät sovellu sääkestävyyden mallintamiseen,
  koska pahimmat kuivuudet ylittävät vuodenvaihteen.

## 3. Vertailu WEMiin (alustava)

| WEMin osa | Lähin kirjallisuus | Havainto |
|---|---|---|
| DURATION, FREQUENCY, DEPTH (tuontivaje, W168) | K1 (niukkuustunnit, jäännöskuorma, alijäämämarginaali), K3/K5 (kuivuuden kesto ja taajuus) | Kirjallisuus mittaa saman ilmiön malleilla ja 35 säävuodella; WEM havaitsee toteutuneen 168 h ikkunassa. WEM ei anna toistuvuutta eikä LOLEa. |
| CORRECTION / RP_margin (mFRR tarjottu vs aktivoitu) | K1 mallintaa reservin 3 999 €/MWh:n hintana | **Ei löytynyt tutkimusta, joka mittaisi havaittua korjauskykyä pitkien jaksojen aikana.** Mahdollisesti omaperäinen; tarkistettava laajemmalla haulla. |
| Kestotuonti 24–168 h ja naapurien samanaikaisuus (RAJASIIRROT § 6.2) | K1 (monisolmumalli tarvitaan; 4/73 h muista alueista), K3 (korrelaatio 0,3–0,4) | WEM/RAJASIIRROT mittaa toteutuneet virrat: talvi 2025–2026 kalliina tunteina Baltian ja SE3:n kulutushuippu samaan aikaan noin 40 % (odotus 10 %), Viro vei Suomesta. K3:n alhainen korrelaatio koskee tuuli- ja aurinkokuivuutta, ei kylmän ajamaa kysyntää: **eri samanaikaisuudet, ei ristiriita, mutta erotettava.** |
| Kulutusjousto (dsr-2026, kuvaileva: kulutus lämpötilamallin alapuolella keskimäärin −445 MW hinnoilla 150–250 ja −595 MW 250–500 €/MWh, talvi 2025–2026) | K1 olettaa 1 240–1 689 MW portaittain 200–1 000 €/MWh | Havaittu jousto vastaa suuruusluokaltaan K1:n alempia portaita; yli 500 €/MWh:n joustoa ei voitu testata. Havainto voi kalibroida mallien oletusta. |
| Pitkäkestoinen varastointi | K4 | WEMissä ei varastointikomponenttia (akut §17 vain teho). K4:n mukaan maksimitapahtuma, ei keskimääräinen, ratkaisee. |

## 4. WEMin puutteet, jotka kirjallisuus tuo esiin

1. **Säävuosien kirjo puuttuu.** WEM näkee 1–2 talvea; K1, K4 ja K5 käyttävät 35–38 säävuotta. Ilman sitä WEM ei voi sanoa,
   kuinka harvinainen havaittu jakso on.
2. **Ikkuna on liian lyhyt pahimpiin tapahtumiin.** K4/K5: pahimmat kuivuudet ovat viikkojen–kuukausien sarjoja lyhyistä
   jaksoista, vuodenvaihteen yli. W168 näkee yhden viikon.
3. **Ei kynnysherkkyyttä.** K5: tulokset riippuvat kynnyksestä; WEMin rajat ovat asetettuja [A].
4. **Vesivoiman kuivuus** puuttuu WEMistä (SOURCE ei dataa) kuten K4:stäkin; K10 on ainoa suomalainen lähde.

## 5. Lähtöoletuksia haastava näyttö

- **K3:** kaikkien maiden samanaikainen Dunkelflaute on harvinaista ja yhdistäminen vähentää taajuutta selvästi. Haastaa oletuksen
  laajasta samanaikaisesta niukkuudesta, jos se perustuu tuulikuivuuteen.
- **K1:** Suomen niukkuus on mallissa enimmäkseen Suomen omaa (69/73 h), ei tuotua. Haastaa kehyksen "naapurit vievät apua".
- **K1:** niukkuustunteja 2030 keskimäärin noin 2 h/a; niukkuus on harvinaista ja lyhyttä useimpina säävuosina.
- Vastapaino: K4:n mukaan tasaus ei juuri pienennä pahinta tarvetta; K2:n mukaan riski kasvaa 2030-luvulla.

## 6. Seuraava kierros

1. K2:n koko teksti (vaatii selaimen tai Markon toimittaman PDF:n): kestot, samanaikaisuus, jousto-oletukset, LOLE.
2. K6–K10 uudelleen alkuperäisistä.
3. Laajempi haku: havaittu korjauskyky / säätösähkömarkkina niukkuudessa; pohjoismainen riittävyys (Nordic TSOs, Svk, Statnett);
   pitkäkestoinen varastointi Pohjolassa (vesivoima); ACI:n oletuksia haastavat tutkimukset.
4. Vertailumatriisin viimeistely ja WEMin mahdollisesti omaperäisten havaintojen rajaus.
