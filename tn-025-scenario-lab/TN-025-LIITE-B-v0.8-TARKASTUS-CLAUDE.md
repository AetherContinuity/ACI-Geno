# TN-025 · Liite B v0.8 — riippumaton julkaisukatselmointi (Claude)

**Kohde:** `aethercontinuity.github.io:supplements/tn-025-liite-b-pohjoinen-toimintakyky.html`, PR #132,
commit `9120f3efe9d8355f564b047f049fce634d6d585f`. Versio on kiinteä vertailuversio; käsikirjoitusta ei muokattu.
**Tehty:** 16.12.2026. Koko teksti luettu, kaikki laskut laskettu uudelleen, valitut väitteet tarkistettu alkuperäis- tai
ensisijaisista lähteistä. Lähteitä, joita en avannut, ei ole merkitty pitäviksi. Mallien yksimielisyys ei ole näyttöä.

## Arvio julkaisuvalmiudesta

**Ei vielä julkaisuvalmis. Yksi estävä puute, seitsemän tarpeellista korjausta.** Aritmetiikka on virheetön ja rajaukset
ovat huolellisia. Estävä puute on näytön tasapaino: liite jättää pois ACI:n oman mittauksen ja ACER:n havainnon, jotka
puoltavat sopeutumishypoteesia, mutta esittää viikon akkulaskelman (2,18 mrd €). Korjattavissa yhdellä kierroksella
laajentamatta aihepiiriä.

## A. Julkaisun estävä

**A1. Sopeutumishypoteesia tukeva havaittu näyttö puuttuu, vaikka liite lupaa arvioida molemmat hypoteesit samalla näytöllä (§ 09).**
- WEM, talvi 2025–26 (lukittu RP_margin, 17 470 varttia): korjauskyvyn niukkuus kesti enintään 2,25 h (raja 40 %),
  96 % tapahtumista ≤ 2 h, ei peräkkäisinä päivinä. ACI-Geno `tieto/analyysit/tiukat-jaksot/` (PR #127).
- ACER SoS Monitoring Report 19.11.2026: noin 3 % niukkuustapahtumista ≥ 10 h; 4 h akku kattaa 75 %.
- Svk vuosikertomus 2025 (20.2.2026): kylmästä alkuvuodesta huolimatta strateginen reservi ei ollut tarvittu.
- Liitteen § 05 viikon akkuesimerkki on rajattu oikein mittakaavaesimerkiksi, mutta ilman yllä olevaa se johdattaa
  kunnallista lukijaa päätelmään, jota liite itse ei tee.

**Korjaus:** lisätään § 05:een tai § 08:aan 2–3 lausetta havaitusta tapahtumarakenteesta ja ACER:n luvusta. Rajaus:
talvi oli keskilämpöinen, eikä RP_margin näe tuonnilla katettua energiavajetta. Aihepiiri ei laajene.

## B. Tarpeelliset korjaukset

| # | Kohta | Havainto | Luokka |
|---|---|---|---|
| B1 | Tiivistelmä, § 09 | Aukko- ja sopeutumishypoteesia ei määritellä liitteessä. Kunnallinen lukija ei tiedä, mitä ne väittävät. Yksi lause kummastakin. | luettavuus |
| B2 | § 08, viite [13] | "ERAA 2025 -ehdotus … ei hyväksytyn lopputuloksen väite" on harhaanjohtava. ACER hyväksyi ERAA 2025:n päätöksellä 06/2026; Suomen maahuomio on päätöksen liite Ig (s. 11 ACER:n PDF:ssä). Se on Fingridin maakommentti hyväksytyssä arviossa, ei ACER:n johtopäätös. Sisältö pitää: CHP-poistumat voivat ylittää 2,1 h/v jo 2028; tapahtumat 1–4 GW, enintään 56 h. | ei pidä (asema) |
| B3 | § 08 taulukko, tammikuu 2026 | "CHP:n sähköteho nousi noin 0,3 GW:sta 2,4 GW:iin." 2,4 GW pitää: Fingrid DS 201 30.1.2026 klo 10 (Suomen aikaa) 2 450 MW. 0,3 GW ei näy pistokokeissa: 1.1. 794, 7.1. 1 397, 14.1. 1 081, 21.1. 2 164 MW (aamu). Tarkistettava Energiateollisuuden kuvasta 4, mihin hetkeen 0,3 GW viittaa. Muuten muotoilu "huippu noin 2,4 GW 30.1." | tarkistamatta / epäuskottava |
| B4 | § 06 | "Keväällä 2026 vapaita tuotantoaikoja oli vielä vuosille 2027–2028." Wärtsilän Q1/2026 Q&A: neuvottelut koskevat toimituksia 2027–2029; osa 2027:n ajoista on teknisesti vapaana, mutta moni on varattu tarjousten ajaksi. 2028:sta ei sanota vapaata. | ei pidä (liian vahva) |
| B5 | § 06 | "Laajennusten valmistuttua vuoden 2029 ensimmäisellä neljänneksellä." Lähde: noin 2,2-kertainen vuoden 2025 toteutuneeseen tasoon vuoteen 2029 mennessä, vaiheittain 2028–2029. Q1 ei vahvistu. | ei pidä (tarkkuus) |
| B6 | § 03 Suomi | "8 M€ kummallekin vuodelle 2027 ja 2028" ja "momentin 32.40.41 16 M€" on esitettävä samana rahana (kaksivuotinen valtuus) tai erotettava. Nykyinen teksti antaa lukea ne kahdeksi summaksi. | tarkistamatta |
| B7 | § 03 | Pieni alkukirjain: "lyhentämisestä. lopullisen asetuksen". | kieli |

## C. Valinnaiset parannukset

- **C1 § 03 Ruotsi:** muutoksen virallinen perustelu löytyy hallituksen remissiyhteenvedosta (27.8.2025, s. 10):
  akkujen osallistuminen ja kilpailu; alle 12 h tarjousten arvo Svk:n yhteiskuntataloudellisesta analyysista;
  maksut SE3/SE4:n tasevastaaville kilpailupääosaston kanssa käydyn vuoropuhelun jälkeen. Tämä täsmentää kohtaa
  "komission täsmällinen kanta … ei käy ilmi". Energiföretagen pyysi lausunnossaan toistettavuusvaatimusta
  peräkkäisten päivien varalta; asetuksessa sitä ei ole.
- **C2 § 02:** Svk:n 750–1 100 MW riippuu yhden tunnin normista. Toissijaisen tiivistelmän mukaan Ei arvioi normia
  uudelleen, ja noin 3 tunnin normilla ero kapenisi olennaisesti. Jos tämä vahvistuu alkuperäisestä (Svk 2026/3159
  § 3.2), lause "ero normin ja hankittavan välillä" kaipaa maininnan normin tarkistuksesta.
- **C3 § 04 AdBlue:** vertaus on rajattu niin tiukasti, ettei se kanna mitään. Päättäjälle lyhennetään yhteen lauseeseen tai poistetaan.
- **C4 § 06:** Wärtsilän datakeskusosuus: CMD 12.11.2026 "noin puolet", Q3-puhelu "alle puolet". Ristiriitaa ei
  tarvitse ratkaista, mutta "noin puolet" kannattaa pehmentää muotoon "enintään noin puolet".
- **C5 Lopetus:** yksi lause siitä, mitä kunnallinen päättäjä voi tästä käyttää (esim. hankinnan määrittelyssä energia,
  omakulutus ja kylmätoiminta, § 05 tulkinta). Ei uutta sisältöä.

**Ei lisätä nyt:** ERAA 2025:n syöteoletuksissa Suomelle on 688 MW kivihiiltä markkinoilla 2030, vaikka laki 416/2019
kieltää hiilen energiakäytön 1.5.2029 alkaen (ACI-Geno `tieto/analyysit/eraa-2025/`). Syy on selvittämättä, eikä se
kuulu liitteeseen ennen selvitystä.

## D. Väitekohtainen tarkastus

| Väite | Tila | Peruste |
|---|---|---|
| 100 MW × 2/12/168 h = 200 / 1 200 / 16 800 MWh | pitää | laskettu |
| 65 MW × 168 h = 10 920 MWh; × 200 €/kWh = 2,184 mrd € | pitää | laskettu |
| 65 MW / 260 MWh = 52 M€; 3 × 52 = 156; 4 % = 2,08 M€/v; 45 v 93,6; yht. 249,6 M€; 260 / 0,85 = 306 MWh | pitää | laskettu |
| 55 MW / 0,5 = 110 MW polttoaine; 15 GWh / 110 MW = 136 h; 168 h = 18,5 GWh | pitää | laskettu |
| Akkuasetus 2023/1542 liite XII: litium 65/70 % (2025/2030), Li 50/80 % (2027/2031), Co/Cu/Pb/Ni 90/95 % | pitää | asetusteksti |
| AdBlue jäätyy noin −11 °C | pitää | yleinen tekninen tieto |
| Svk keskeytti hankinnan lokakuussa 2025; 8.1.2026 Karlshamn 330 + Aros G4 20 MW, 15.1.–15.3. | pitää | Svk tiedote 8.1.2026 |
| Komission hyväksyntä 29.7.2025 (SA.112968), CEEAG 4.8 | pitää | C(2025) 5336 final (aiempi tarkastus) |
| KN2025/00292 s. 4: 12 h aamu- ja iltahuipun välillä; ≤ 7 h yhtäjaksoinen; 10–15 h yhteensä vuorokaudessa; palautuminen | pitää | promemoria s. 4 |
| SFS 2025:835 § 6 vähimmäiskesto 2 h | pitää | asetusteksti |
| Svk 6/2026: tarve 750–1 100 MW, hankittavissa noin 350 MW, LOLE noin 6 → 3 h | tarkistamatta | nähty vain toissijaisesta tiivistelmästä; alkuperäinen Svk 2026/3159 olemassa |
| ERAA 2025, Suomi: CHP-poistumat voivat ylittää normin 2028; 1–4 GW; enintään 56 h | pitää (asema väärin, B2) | ACER päätös 06/2026 liite Ig s. 11 |
| Meri-Pori paluu alkuvuonna 2027 | pitää | Fingrid talvikausi 2026–27 (ACI-Geno INVESTOINNIT § 3) |
| HP2 poistuma noin 2035 | pitää (arvio) | TN-025 S0 |
| CHP 2,4 GW tammikuussa 2026 | pitää | Fingrid DS 201, 30.1.2026 |
| CHP 0,3 GW lähtötaso | tarkistamatta | B3 |
| Fingrid: 15,2 GW kulutus, 12 GW kotimainen, 3,2 GW tuonti | tarkistamatta (aritmetiikka pitää) | lähdettä ei avattu |
| Wärtsilä: datakeskukset noin puolet Energy-tilauskannasta | pitää, ks. C4 | CMD 12.11.2026 |
| Wärtsilä: 2,2-kertainen kapasiteetti 2029 | pitää; Q1/2029 ei | B5 |
| Wärtsilä: uusille asiakkaille 2030 ja myöhemmin (2.12.2026) | tarkistamatta | roadshow-esitystä ei avattu; suunta yhdenmukainen (kapasiteetti 2028 loppuunmyyty, myynti 2029–2030) |
| Ren-Gas: FID 20.11.2026, yli 300 M€, 2029, EIP 60 M€ InvestEU, Saksan raskas liikenne, TEM:n tuki | pitää | Ren-Gas, EIP, alan uutiset |
| Ren-Gas 190 GWh / 200 GWh; TOWII 74,4 MW | tarkistamatta | |
| Pitkälahti 31.5.2026; sähkökattila 60 MW, 5,3 M€, takaisinmaksu < 2 v | tarkistamatta | vain TN-025:n sisäinen viite |
| Multalan vastaus, VaVM 39/2026, TEM072, ilmastovuosikertomus | tarkistamatta | ks. B6 |
| ATB 2025: 15 v, 85 %, 4 % ylläpito | tarkistamatta | |
| COM(2026)470, HVK tuotantovaraus | tarkistamatta | |

## E. Syy-seuraussuhteet

- **Pitää:** liite välttää syy-väitteet johdonmukaisesti (§ 01 "ei väitetä syy-yhteyttä"; § 03 "ei näyttöä komission
  määräyksestä"; § 08 "ei todettu kansallinen kapasiteettivaje"). Tämä on liitteen vahvuus.
- **Heikko kohta:** § 03 Suomi siteeraa ministerin vastausta siitä, että valtiontukisäännöt ohjasivat valmistelun
  ryhmäpoikkeusasetukseen. Se on toimijan oma selitys, ei todennettu syy. Muotoilu "Ministerin mukaan" riittää; nyt
  havaintokappale kuulostaa todetulta.

## F. Yhteensopivuus

- **WEM:** 168 h on merkitty Sataman stressi-ikkunaksi eikä hankintavaatimukseksi, ja ERAA:n 56 h:ta varotaan
  yhdistämästä viikon vajeeksi. Oikein. Ristiriita syntyy vain A1:n puutteesta.
- **TN-025:** viittaukset v0.6:een (§ 01–04) ovat sisäisiä. HP2 2035 ja moottorivoimalan energiatase vastaavat TN-025:tä.
- **Liite A:** ei luettu tässä katselmoinnissa (tarkistamatta). § 09:n työnjako on selkeä.

## G. Luettavuus kunnalliselle päättäjälle

Rakenne on selkeä ja kappaleet ovat lyhyitä. Kolme estettä: hypoteesit määrittelemättä (B1); taulukot kertovat mitä,
mutta eivät miksi päättäjän pitäisi välittää; lähdeluettelon varmennustilamerkinnät sekoittuvat viitteisiin. Kolmas on
luonnosvaiheessa hyväksyttävä, mutta poistetaan julkaistusta versiosta tai siirretään loppuun.

---
*Fingrid DS 201 -pistokokeet (5 × 15 min, 16.12.2026) kirjattu `tieto/loki/haut.jsonl`.*
