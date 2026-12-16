# Tarkastus: Mittarista markkinarakenteeksi v0.4

15.12.2026 · Claude · tutkielman lopussa olevan pyynnön mukaisesti (Marko välitti 15.12.2026). Tarkastettava tiedosto jää ennalleen.
Luokat: **pitää** (tarkistettu alkuperäisestä), **ei pidä**, **tarkistamatta**. Alkuperäislähteet, jotka Claude on lukenut kokonaan tai
kohdennetusti tänään, on merkitty; ACI:n omat muistiinpanot [9–15] eivät ole alkuperäislähteitä.

## 1. Yhteenveto

Tutkielman rajaus ja varovaisuus ovat kunnossa: se ei väitä ERAA:ta virheelliseksi ja nimeää vastanäytön. Kolme asiaa vaatii korjausta
ennen v0.5:tä:

1. **Viimeisin ERAA puuttuu.** Tutkielma nojaa ERAA 2024:ään [8]. ACER hyväksyi ERAA 2025:n (Decision 06/2026), ja CISAF-pikamenettely
   nojaa viimeisimpään hyväksyttyyn ERAA:han. ERAA 2025:ssä Suomen LOLE 2030 on 2–3 h/a ja standardi 2,1 h/a on "riskivälin sisällä"
   2028 ja 2030; ylittyy 2033 ja 2035 (Executive Report kuva 3 s. 8, kuva 7 s. 15). ERAA 2024:n 6,5 h/a (2030) on peräisin
   Malmipuro ym. 2026:sta, joka viittaa ERAA 2024:ään. Tämä heikentää Suomen 2030 tarvetta ERAA:n perusteella ja on keskeinen vastanäyttö.
2. **ERAA:n täydellisen ennakoinnin oletus puuttuu §4:stä ja §8:sta.** ERAA 2025 Executive Report s. 24: tuotanto, jousto, verkko ja viat
   tunnetaan etukäteen; vain energiamarkkina. Ennuste- ja vikapoikkeamien korjaus on siis mallin ulkopuolella. Tämä on H4:n vahvin
   peruste ja tarkempi kuin "aggregaatti ei näytä kestoa".
3. **RP_margin on sidottavissa viralliseen kynnykseen.** Energiaviraston Risk Preparedness Plan (16.1.2023, s. 16 ja 21): Fingridin
   "suuri sähköpulan riski" = kaikki ylössäätötarjoukset käytössä eikä tuontia saada lisää. RP_margin mittaa etäisyyttä kynnyksen
   ensimmäiseen ehtoon. §8 voi nojata tähän; "Clauden esittämä" on korjattava: RP_margin on WEMin mittari (lukittu kalibrointitiedosto
   sivuston repossa).

## 2. Kohdittain

| Kohta | Väite | Tila | Peruste |
|---|---|---|---|
| §3 | Art. 24: kansallinen arvio, poikkeava ongelma perustellaan ACERille, lausunto kahdessa kuukaudessa | **pitää** | EUR-Lex 2019/943 konsolidoitu 16.7.2024, art. 24(3) |
| §3 | Art. 25: standardin asettaa jäsenvaltio tai sen nimeämä viranomainen sääntelijän ehdotuksesta, yhteisen menetelmän (23(6)) pohjalta | **pitää** (tarkennus: sääntelijän ehdotus mainittava) | art. 25(2) |
| §3 | ACER hyväksyi uudistetun menetelmän 17.3.2026 | tarkistamatta | ERAA 2025 Exec. s. 28: ENTSO-E jätti ehdotuksen 6.11.2025; hyväksyntäpäivää ei luettu |
| §3 | CISAF:n ehdot | tarkistamatta | ERAA 2025 Exec. s. 27: pikamenettely edellyttää viimeisintä ACER-hyväksyttyä ERAA:ta (toisen käden kuvaus) |
| §4 | LOLE/EENS-esimerkki | **pitää** (laskenta) | |
| §5 | ACER s. 24: 75 %, 70 %, noin 3 % ≥ 10 h, alaviite harvenevista ja pitenevistä | **pitää** | ACER SoS 2026 s. 24 |
| §5 | "Ei näyttöä, että kertoimet laskettu yksinomaan lyhyistä tapahtumista" | **pitää** | ACER SoS 2026 liitteen huomautus 10: kertoimet ERAA 2025:n ENS-tapahtumista, pidemmät tapahtumat painotettuina, lataus huomioitu. Claude esitti keskustelussa liian jyrkän version; tutkielman muotoilu on oikea |
| §5 | puuttuu | — | ACER s. 47: 4 h akun kerroin EE 21 %, LT 27 % (EU:n alhaisimmat) → pitkät tapahtumat Baltiassa. FI ei taulukossa (alle 3 h LOLE) |
| §6 | EVA ja poistumisriski | **pitää** | ERAA 2025 Exec. s. 7–12; lisäksi EVA:n tulokatto 1 000 €/MWh (s. 25) suoraan relevantti H2:lle: harvinaisten äärihintojen tulot rajataan investointipäätöksestä |
| §7 | FI standardi 2,1 h/a | **pitää** | ERAA 2025 kuva 3; ACER SoS 2026 s. 46 |
| §7 | 2030 LOLE 6,5 h/a | **pitää, mutta vanhentunut** | ERAA 2024 Malmipuron mukaan; ERAA 2025: 2–3 h/a |
| §7 | komissio hylkäsi kestovaatimuksen | **osin** | TEM:n tiedote (valtioneuvosto.fi): komission näkemykset ristiriidassa erityisesti pitkäkestoiseen joustoon kohdistamisen kanssa; valmistelu siirtyi ryhmäpoikkeusasetukseen. Komission oma teksti tarkistamatta |
| §7 | puuttuu | — | TEM-työryhmä 27.5.2025: tarjousvelvoite 18 h + 4 × 15 h (klo 05–23), 5 + 2 lepopäivää (SFW:n ja WWF:n lausunnot); tehovajeen odotusarvo 2030 9 h/a, tarve 800 MW. Talvienergiatuki 8 + 8 M€ (2027–2028). ACER s. 46: Suomen CONE-marginaaliteknologia "renewal & prolongation" 17 000 €/MW, linjassa käyttöiän pidennyksen tuen kanssa |
| §7.1 | aikajana [9–15] | tarkistamatta | ACI:n omat muistiinpanot; ei tarkastettu tällä kierroksella |
| §7.1 | Fingridin talviarvio 15,2 / 12 / 3,2 GW | tarkistamatta suoraan | yhdenmukainen TN-024:n (28.9.2026) kanssa |
| §7.2 | Svk NRAA 2024 taulukko 24: 1,36; 1,85; 3,40; 3,70; 2,95 h/a; standardi 1 h/a | **pitää** | Svk2023/2960 s. 51 |
| §7.2 | Ruotsin CONE-referenssi kotitalouksien jousto | **osin** | ACER SoS 2026 s. 46: Ruotsin CONE-teknologia "demand response", 9 124 €/MW, VOLL 7 065. Svk:n keskeytystiedote tarkistamatta |
| §7.2 | Sydkraft 330 MW, Ei 3 h -ehdotus | tarkistamatta | |
| §7.2 | puuttuu | — | Svk NRAA taulukko 30: niukkuustunneista 100 % 15.11.–15.3.; tuontirajoite 93 % (2024); ydinvoima poissa 43–71 %; tuuli alle 3 000 MW vain 31–46 %. Ruotsin niukkuus ei ole pääosin tuulikuivuutta. Kuivat vuodet: LOLE 2025 1,85 → 4,67. CHP:n talvikäytettävyys yliarvioitu 390–470 MW (LOLE aliarvioituu). Kraftbalansen 2023: huipputunnilla 682 MW ylössäätöä + tehoreservi Etelä-Ruotsissa; Svk mittaa siis havaittua marginaalia |
| §7.2 | Norja | tarkistamatta | |
| §7.3 | KMA 2025 taulukon luvut | **pitää** | KMA 2025 s. 10, 15, 17; summat 416 ja 517 TWh, +24,3 %, FI +31,8 %, −45,3 % laskettu oikein |
| §7.3 | 35 säävuotta, ulkoiset hintasarjat, osassa säävuosia alijäämä | **pitää** | s. 4, 5, 15 |
| §7.3 | FI-kulutuksen alennus 6, 9, 11, 9 TWh | **pitää** | s. 10 |
| §7.3 | SE1 yli 100 €/MWh tunnit 1 % → 10 % | **pitää (oikaisu 16.12.2026)** | Alkuperäinen arvioni "ei vahvistu" oli väärä: luin viereistä taulukkoa (alle 1 €/MWh: 5, 6, 6, 7, 7 %). KMA 2025 -esitys (Planeringsråd 6/2026, s. 14): yli 100 €/MWh SE1 1, 1, 3, 6, 10 % (2026–2030). |
| §8 | 2.2.2026 RP_margin 6,4 % | **pitää** | RAJASIIRROT § 6.3 ja `tieto/analyysit/tuontivarmuus-2026/tulos-saato.json`: tarjottu 529 MW, aktivoitu 495 MW, (529 − 495) / 529 = 6,4 %; lähde lukittu WEM-tiedosto (hash 11b0dc5b68a2) |
| §9 | HP2 65 vs 70 MW | **tunnettu ristiriita** | S0-baseline: noin 65 MW; S1 s. 252: vuoden 2016 tietokortti 70 MW vastapaineturbiinille. Energiaviraston rekisteri (22.5.2026): Haapaniemi koko laitos 118,1 MW |

## 3. Kausaalipäättelyn aukot

- **H1/H2:** ketjussa "arviointioletukset → arvotus → investointi" puuttuu välikohta, jonka voi havaita: todelliset hankintaehdot ja
  niiden kertoimet. Ainoa havaittu kohta tähän asti on TEM:n kestovaatimuksen putoaminen, ja senkin syy on TEM:n kuvaus komission
  näkemyksistä, ei komission perustelu.
- **H3:** Suomen kansallisen reitin käyttämättömyys on edelleen avoin; NRAA-lausuntoluettelosta ei voi päätellä mitään (tutkielma
  toteaa tämän oikein). Riskeihinvarautumissuunnitelma (2023) on Suomen ainoa löydetty kansallinen arvio pitkästä jaksosta, ja se on
  sanallinen (skenaario 2: "possible", "major"), ilman lukuja.
- **H4:** täydellinen ennakointi (yllä) on peruste; testi vaatii vertailujaksoja, ja Svk:n vuosittainen huipputunnin marginaali on
  valmis vertailukohta menetelmälle.

## 4. Vastanäyttö, joka puuttuu tai on alimitoitettu

1. ERAA 2025: FI 2030 LOLE 2–3 h/a, standardi riskivälissä.
2. ACER SoS 2026: vuonna 2025 yksikään keskeytys EU:ssa ei johtunut riittävyydestä; kapasiteettimekanismit naapureissa pienentävät
   mekanismittomien maiden LOLE:a jopa 66 % (testitapaus).
3. Svk taulukko 30: niukkuus kytkeytyy tuontirajoitteisiin ja ydinvoimaan enemmän kuin tuuleen.
4. Li ym. 2021: tuuli- ja aurinkokuivuus kaikissa 11 maassa yhtä aikaa harvinainen (naapurikorrelaatio noin 0,3–0,4).

## 5. Olennaiset puuttuvat lähteet

ERAA 2025 Executive Report (ACER Decision 06/2026, liite Ia); ACER SoS Monitoring Report 2026 s. 23–28 ja 46–47; Svk NRAA 2024 taulukko 30
ja luku 2.1.3; Energiavirasto, Risk Preparedness Plan 2023; Energiaviraston voimalaitosrekisteri 22.5.2026 ja TN-024; TEM-työryhmän
loppuraportti 27.5.2025 (alkuperäinen, ei lausuntojen kautta). Kaikki paitsi viimeinen luettu tänään; kirjattu
`WEM-EXTERNAL-LITERATURE-REVIEW-2026-12-15-TARKASTUS-CLAUDE.md`:hen.

## 6. Prosessi

v0.4 meni suoraan mainiin (commit a0be591e) kuten v0.1–v0.3 ja kirjallisuuskatselmus. Sisältöä ei tarvitse perua; yhteistyöprotokollan
mukaan muutokset tulevat PR:nä.

## Oikaisu 16.12.2026: KMA 2025 -esitys (Markon toimittama PDF)

Lähde: Svenska kraftnät, Kortsiktig marknadsanalys 2026–2030, Planeringsråd juni 2026 (19 s., sha256 e135917b…; ei kopiota repossa).

- s. 14: SE1:n tunnit yli 100 €/MWh 1 → 10 % (2026–2030). Vahvistaa ChatGPT:n luvun; yllä oleva rivi oikaistu.
- s. 16: nettosiirto SE1→FI 10, 8, 4, 1, −1 TWh/v (2026–2030) **pitää**. Samassa kuvassa SE3→FI −5, −4, −3, −4, −4 TWh/v,
  eli Suomi on nettoviejä SE3:een. Ruotsin ja Suomen välinen kokonaissiirto kääntyy siis 2026 noin +5 TWh tuonnista
  2030 noin −5 TWh vientiin (laskettu kuvan luvuista).
- s. 16: nettoenergia rajojen yli pienenee, mutta tuonti- ja vientivirtojen tehotasot kasvavat (esim. SE1←SE2 tuonti
  P5 1 267 → 2 364 MW). Vuosienergia peittää kasvavan tuntivaihtelun.
- s. 17: SE1–FI on rajoittavien ulkomaanyhteyksien joukossa koko analyysijaksolla.
- s. 2 ja 7: KMA ei ole ennuste vaan suunnittelun haastava (korkean kysynnän) skenaario.
- Liite B:n tuntiosuudet (87 → 43 %, "s. 60") eivät ole tässä esityksessä; ne vaativat koko raportin.

### Täydennys: koko KMA 2025 -raportti (Aktuella tendenser i kraftsystemet, mars 2026, 62 s., sha256 e03ed2554475…)

- **s. 60, pysyvyyskäyrä SE1→FI:** tuontituntien osuus (käyrä nollan yläpuolella) noin 87 / 77 / 61 / 53 / 43 % vuosina
  2026–2030 (luettu kuvasta, ±3 %-yks.). **Liite B:n kuvan 2b luvut pitävät.** Lisäksi: täyttä tuontia (~1 900 MW) on vielä
  2030 noin 1 000 h/v (2026 noin 3 000 h). Tuonti ei katoa, vaan polarisoituu.
- **s. 62, rajoittavat verkkoelementit:** SE1–FI-elementti rajoittaa 2030 19,6 % ajasta (2026: ei listalla); RAM < 70 % Fmax
  25 % ajasta 2030. SE1–FI muuttuu pullonkaulaksi.
- **s. 35, Suomen asennettu kapasiteetti (lähde Fingrid):** "Övr. termisk" 6 305 → 5 699 MW (2026–2030), eli KMA:n syöttö
  sisältää noin 600 MW lämpövoiman vähenemän.
- **s. 17 (vastanäyttö):** Suomen hinta laskee jakson lopulla suhteessa SE1:een, koska Suomen energiatase vahvistuu.
- **s. 25:** SE1 tuo nettona Pohjois-Suomesta 2030; raportin mukaan vienti- ja tuontimäärät lähenevät, eikä SE1 vain tuo.
- **s. 35, Suomen tuulivoimaoletus (lähde Fingrid), MW:** 7 095 / 7 688 / 10 307 / 14 263 / 18 827 (2026–2030); aurinko
  2 804 → 10 578. Toteutunut: 9 433 MW 31.12.2025 ja 1–6/2026 +106 MW, vuoden 2026 arvio noin 180 MW (Suomen uusiutuvat;
  Yle). KMA:n lähtötaso on toteutunutta pienempi (määritelmä tai syötteen ikä selvittämättä), joten verrataan kasvua:
  2027–2030 noin +11,1 GW eli noin 3,7 GW/v, kun 2025 rakennettiin 1 023 MW ja 2026 noin 180 MW. **KMA:n jakson lopun
  Suomen energiataseen vahvistuminen (s. 17) nojaa tuulivoiman rakentamiseen, joka on noin 3,5-kertainen vuoden 2025 ja
  noin 20-kertainen vuoden 2026 tahtiin nähden.**
