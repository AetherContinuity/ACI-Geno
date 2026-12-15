# Rajasiirrot ja reservimarkkinat — sisäinen viite

Tila 14.12.2026. Koottu verkkohakujen otteista (loki: `tieto/loki/verkkoluennat.jsonl`, rivit 14.12.2026
"rajasiirrot"). Merkinnät: **[T]** = tarkistettu lähteestä, **[P]** = oma päättely, **[?]** = tarkistamatta.
Tämä ei ole mittaus. Kun jokin kohta päätyy Q-testiin, luku haetaan lähteestä uudelleen.

## 1. Logiikka yhdellä sivulla

1. **Markkina päättää virran, sopimus ei.** Vuorokausi- ja päivänsisäisen markkinan kytkentä (SDAC/SIDC)
   jakaa rajakapasiteetin implisiittisesti: virta kulkee halvemmalta alueelta kalliimmalle, kunnes kapasiteetti
   loppuu. Hintaero syntyy vasta, kun raja on täynnä; vapaalla rajalla hinnat ovat samat. [P, vakiintunut]
2. **Kahdenväliset sopimukset ja PPA:t ovat rahaa, eivät reittejä.** Ne eivät määrää fyysistä virtaa. [P]
3. **Siirtokapasiteetin lasketaan kantaverkkoyhtiöt** CCR-menetelmällä. Kaksi aluetta:
   - Nordic CCR (FI–SE1, FI–SE3, FI–NO): flow-based, Advanced Hybrid Coupling. [T: ACER, Nordic CCM]
   - Baltic CCR (FI–EE): koordinoitu NTC; flow-based todettiin toistaiseksi sopimattomaksi. [T: Baltic CCM]
4. **Osa kapasiteetista voidaan varata reserveille** markkinaperusteisella allokoinnilla (EBGL art. 41)
   ennen energiamarkkinaa. Pohjoismaissa aFRR- ja mFRR-kapasiteettimarkkinoilla, Baltiassa BBCM:ssä. [T]
5. **Markkinan ohi** virtaa liikkuu vain kantaverkkoyhtiöiden toimilla: tasesähkö ja reservit (MARI/PICASSO,
   Nordic mFRR EAM), vastakauppa, hätäapu. [P]
6. **Suunta on pääsääntöisesti etelään** (SE1 → FI → EE), koska Baltiassa ja SE3/SE4:ssä rajahinnan asettaa
   useammin kaasu tai tuonti. Suunta kääntyy niukkuustunneilla. [P]
7. **Ratkaiseva kysymys on samanaikaisuus.** Kylmä, tyyni korkeapaine kattaa yleensä koko Itämeren alueen;
   silloin naapureilla ei ole ylijäämää. Tuonti-oletus niukkuustilanteessa on yhtä hyvä kuin naapurin ylijäämä
   samalla tunnilla. [P — testattavissa Q-012:ssa hintojen ja EstLink-suunnan rinnakkaisaineistolla]

## 2. Sääntelykerrokset

| Kerros | Mitä määrää | Huom |
|---|---|---|
| CACM (EU) 2015/1222 | kapasiteetin laskenta ja jako DA/ID | CCR-menetelmät art. 20–21 [T] |
| FCA (EU) 2016/1719 | pitkän aikavälin siirto-oikeudet (LTTR/FTR) | art. 30: poikkeus, jos suojaus muuten riittää [T] |
| EBGL (EU) 2017/2195 | tasehallinta, reservien vaihto, kapasiteetin varaus reserveille | art. 33, 38, 41 [T] |
| SO GL (EU) 2017/1485 | käyttövarmuus, LFC-lohkot, FCR-mitoitus | [T: viitattu Nordic aFRR -säännöissä] |
| Nordic SOA (2019) + liitteet | pohjoismainen yhteiskäyttö; rajakohtaiset liitteet; LFCR-liite reserveistä | allekirjoittajat Energinet, Fingrid, Statnett, Svenska kraftnät, Kraftnät Åland [T] |
| Kahdenväliset sopimukset | omistus, käyttö, kunnossapito linjoittain | ks. § 3 |

## 3. Rajat

| Raja | Linjat | Menetelmä | Omistus/sopimus | Suojaus | Lähde |
|---|---|---|---|---|---|
| FI–SE1 | 2 vanhaa 400 kV AC + Aurora Line (Viitajärvi–Messaure) | Nordic FB | SOA liite FI/SE v3 10.12.2025 lisäsi Aurora Linen | ei LTTR:iä | [T] |
| FI–SE1 kapasiteetti | noin 1 900 MW yhteensä | raja-arvo, ei NTC | — | — | [T: Yle/Fingrid] |
| FI–SE3 | Fenno-Skan 1 (400 MW, ajetaan 80 % jännitteellä) ja 2 | Nordic FB; QPRE 16.10.2026 → tehon suunta tunneittain | Fingrid + SvK yhteisesti; FS1 puitesopimus käytöstä ≥ 2040 | ei LTTR:iä | [T] |
| FI–SE (suojaus) | — | — | ACER 12/2022: ei LTTR:iä, muut tuotteet; Fingrid valitti; EV:n päätös 1.12.2025 → Fingridin ehdotus 29.5.2026: markkinatakaus | — | [T] |
| FI–EE | EstLink 1 ja 2 (noin 1 000 MW) | Baltic CNTC | Elering–Fingrid käyttö- ja kunnossapitosopimus 11/2013 | FTR JAO:ssa vuodesta 2023, vuosi+kk yhteensä 650 MW (= EstLink 2); nettotulos TSO:ille −177 M€ | [T] |
| FI–NO | Ivalo–Varangerbotn | Nordic FB | SOA | — | [?] kapasiteetti noin 100 MW tarkistamatta |
| FI–RU | Viipuri (4 × 350 MW DC) | — | Fingridin rajasiirtopalvelun ehdot; kauppa keskeytyi 14.5.2022 (RAO Nordic) | — | [T] |
| FI–Ahvenanmaa | Naantali–Åland 100 MW HVDC | — | Kraftnät Åland omistaa | — | [T] |

Eteenpäin Baltiasta (EE–LV, LV–LT, LT–PL, LT–SE4 NordBalt) jokainen raja kytketään markkinassa erikseen. [P]
Elering on ajoittain lyhytaikaisesti rajoittanut EstLink 1:n kapasiteettia. [T: ERR, ote]

## 4. Reservimarkkinat

### 4.1 Pohjoismaat (yksi LFC-lohko: FI, SE, NO, DK2)

| Tuote | Järjestely | Rajan käyttö | Lähde |
|---|---|---|---|
| FCR-N | 600 MW yhteensä, jaetaan vuosittain kulutuksen ja tuotannon suhteessa | normaalisti enintään 1/3 velvoitteesta saa ostaa muista Pohjoismaista; Fingridin hankintakanavissa myös "Estonia" [?] mitä tämä tarkoittaa nyt | [T] |
| FCR-D | mitoitus: yksittäinen vika ei saa pudottaa taajuutta yli 0,5 Hz | jaetaan kuten FCR-N; staattisen FCR-D:n määrää rajoitetaan 9/2026 alkaen | [T] |
| FFR | noin 300 MW, jaetaan vuosittain | — | [T] |
| aFRR kapasiteetti | Nordic aFRR CM, TSO–TSO-malli; osuudet 2026: SvK 39, Statnett 31, Fingrid 20, Energinet 10 % | rajakapasiteetti markkinaperusteisesti (EBGL 41); SE1→FI-allokoinnista Fingridin arviointiraportti 6/2024 | [T] |
| aFRR energia | PICASSO, Fingrid mukana 29.5.2024 alkaen | — | [T] |
| mFRR kapasiteetti | FI+SE+DK yhdistetty pohjoismainen markkina 2024 | aFRR-markkinalle allokoitu rajakapasiteetti käytetään ensin aFRR:ään, jäännös mFRR:ään | [T] |
| mFRR energia | Nordic mFRR EAM 4.3.2025 (15 min, automaattinen) → MARI, todennäköisin syys–lokakuu 2027 | — | [T] |
| FCR 2027 | Fingrid ei hanki vuosimarkkinalta 2027, vain tuntimarkkina | — | [T] |
| aFRR Q1/2027 | alassäätöä −20…−35 MW, ylössäätöä +20…+40 MW kaikilla tunneilla | — | [T: STT 11.12.2026] |
| aFRR-ehdot 1.2.2027 | EV vahvisti 30.10.2026; itsenäisen aggregoinnin kompensaatiomalli, aggregaattorin vakuudet, Datahub-valtuutus pakolliseksi | ei rajavaikutusta | [T: STT 14.12.2026] |
| mFRR-ehdot | Fingrid veti vahvistettavat mFRR-sopimusehdot pois ehtopaketista kesällä 2026; uusi aikataulu auki | — | [T: STT 14.12.2026] |

**MARI ja Mimosa (tarkistettu Fingridin sivuilta 15.12.2026):** [T]
- MARI-liittymisen todennäköisin ajankohta syys–lokakuu 2027; syy: kriittisen muutospyynnön aikataulu ei sovi aiempaan
  pohjoismaiseen liittymisaikatauluun.
- mFRR täysin aktivoitunut 12,5 minuutissa, pienin tarjous 1 MW (1 MW askelin); aFRR 5 min.
- Yhteiseurooppalaisia markkinapaikkoja säätökapasiteetin (mFRR, aFRR) kaupalle ei ole suunnitteilla: MARI jakaa
  energiaa, ei kapasiteettia.
- Mimosa korvaa VAKSI-järjestelmän; energiamarkkinat (mFRR, aFRR) syys–lokakuu 2027 MARI-liittymisen kanssa,
  kapasiteettimarkkinat 2028.
- Fingridin sähkömarkkinaseminaari 17.11.2026 (Markon toimittama PDF, 133 s., sha256 `138dd429f9912c43…`, ei repossa):
  s. 116: "mFRR-energian vaihto Pohjoismaiden välisillä yhteyksillä jatkuu ja käynnistyy Suomen ja Viron välisellä
  yhteydellä"; aikajana 11/2026 ehdot vahvistettu → 3–4/2027 Mimosa testattavaksi → 8/2027 ehdot julkaistaan →
  9–10/2027 MARI. s. 115: vaihto Estlinkillä markkinapaikan kautta, "alkuun vain ajastettu aktivointi"; erilliset hinnat
  ajastetulle ja suoralle aktivoinnille; tarjousten jättöaika qh−25 min. Suunnitelma, ei vahvistettu päivä. [T]
- Sama aineisto s. 22: Fingrid ja Elering ovat ehdottaneet FI–EE-rajan FTR-kapasiteetin pienentämistä kaapelirikkoihin
  liittyvän riskin hallitsemiseksi; FI–SE-markkinatakausjärjestelyn toteutuminen ja aikataulu avoinna. [T]
- Baltian TSO:t liittyivät MARIin 10.10.2024 (Eesti Energia tarjosi 9.10. alkaen); Fingrid PICASSOon 3/2025 (26.3.);
  Elering PICASSOon 9.4.2025. FI–EE aFRR-energiavaihdon odotettiin alkavan 16.4.2025 (AST); toteutunutta
  alkamispäivää ei varmistettu. [T]
- Tuontivarmuuden kannalta: MARI käyttää vain sitä rajakapasiteettia, joka jää vuorokausi- ja päivänsisäisen
  markkinan jälkeen. Samanaikaisessa niukkuudessa rajat ovat jo täynnä ja naapureilla vajetta, joten MARI ei tuo
  lisää tehoa; se optimoi olemassa olevaa. [P]

**Yhteistyösopimus päättyy 5/2027.** Svenska kraftnät ja Statnett ovat ilmoittaneet reservimarkkinoita
koskevan pohjoismaisen yhteistyösopimuksen päättymisestä toukokuussa 2027; Fingridin tiedotteen (6.11.2026)
otsikon mukaan ne haluavat neuvotella palveluista, joilla yhteisiä reservimarkkinoita ylläpidetään, ja
kantaverkkoyhtiöt aloittavat neuvottelut kustannusjaosta. [T: otsikko ja tiivistelmä; koko tiedote lukematta]
Kyse on kustannusjaosta, ei rajasiirtojen rajoittamisesta. Jos yhteinen markkina hajoaisi, reservit
hankittaisiin kansallisemmin: rajalta varattaisiin todennäköisesti vähemmän, ja Suomen reservikustannus
nousisi. [P]

### 4.2 Baltia (oma LFC-lohko, Manner-Euroopan tahdistus 9.2.2025)

- Baltic Balancing Capacity Market (BBCM), aFRR ja mFRR, ensimmäinen toimitus 5.2.2025; rajakapasiteetti
  markkinaperusteisesti (EBGL 41). [T]
- MARI ja PICASSO; aFRR-energia PICASSOssa 10.4.2025 alkaen. [T]
- Kantaverkkoyhtiön omat resurssit (esim. Kiisa) poistuvat käytöstä siirtymäajan jälkeen. [T]
- **Avoin:** varataanko EstLinkiltä kapasiteettia Baltian reserveille? [?] Ei löytynyt.

## 5. Avoimet kysymykset

1. EstLinkin reservikäyttö Baltian tahdistuksen jälkeen: varataanko rajalta kapasiteettia BBCM:lle tai FCR:lle?
2. Fingridin FCR-N-hankinnan "Estonia"-kanava: onko se edelleen käytössä 2026?
3. Mitä 6.11.2026 tiedote tarkalleen sanoo (koko teksti lukematta)?
4. FI–NO-rajan kapasiteetti ja sopimus.
5. Fingridin oletus niukkuustilanteen tuonnista Virosta (noin 1 000 MW): päätelty kalvon luvuista 4 100/3 100/1 000 MW,
   ei vahvistettu riittävyysraportista. Haetaan riittävyysselvitys 2025 Markon Chromen kautta. ERAA 2025 (§ 6) antaa
   Virolle LOLE 13–44 h/a, mikä on ristiriidassa oletuksen kanssa.
6. Meri-Porin kriisireservi päättyy 2026 lopussa: jatkuuko 2027?

## 6. ERAA 2025: alueellinen niukkuus luvuin

Lähde: ACER Decision 06/2026 (Annex II + Corrigendum 1.7.2026 + Annex Ig), ote `tieto/todisteet/eraa/eraa2025-ote.json`.
PDF:t tallennettu samaan kansioon; luvut tarkistettu PDF:stä 14.12.2026. [T]

LOLE h/a (out-of-market measures mukana), kohdevuodet 2028 / 2030 / 2033 / 2035:

| Alue | 2028 | 2030 | 2033 | 2035 | Standardi |
|---|---|---|---|---|---|
| FI | 1,27 | 1,56 | 8,82 | 2,76 | 2,1 |
| EE | 24,11 | 13,12 | 43,68 | 14,68 | — |
| LT | 14,54 | 15,93 | 38,58 | 19,54 | — |
| SE3 | 1,40 | 3,12 | 8,54 | 4,40 | 1,0 |
| SE4 | 6,50 | 7,81 | 10,03 | 6,61 | 1,0 |
| SE1 | 0,02 | 0,19 | 0,35 | 0,26 | 1,0 |

Havainnot:
1. **Viro on alueen niukin.** LOLE 13–44 h/a. Oletus, että Viro vie Suomeen noin 1 000 MW niukkuustilanteessa,
   on ERAA:n valossa heikko. [P]
2. **Niukkuus jaetaan.** Curtailment sharing nostaa LOLE:a alueilla, joilla oma vaje on pieni: FI 2028 0,2 → 1,3,
   SE4 0,4 → 6,5, SE3 0,3 → 1,4 h/a. Tämä on § 8:n "vuodon" mitattu muoto: naapurin vaje siirtyy osin muille. [T + P]
3. **SE1 on ainoa naapuri, jolla on pelivaraa** (LOLE ≤ 0,35). Suomen niukkuusajan apu tulee käytännössä pohjoisesta. [P]
4. **ERAA olettaa Suomeen +2 000 MW kulutusjoustoa** jo 2028 (EVA, DSR Expansion). Sama oletustyyppi kuin Fingridillä. [T]
   - Lähde: Annex 1 Table 19, FI00 "National VoLL/CONE study" 2,00 GW kaikille kohdevuosille; Table 9: Energiavirasto 2023. [T]
   - Mallinnus (Annex 2 § 2.x, Table 7): explicit DSR = teollisuusjousto, mallinnetaan kuten tuotantolaitos
     (aktivointihinta, tuntikohtainen saatavuus, enimmäistunnit/vrk, **oletus 24 h**). Rajoitusta peräkkäisille
     vuorokausille ei mainita. Jos Fingrid ei ole ilmoittanut pienempää tuntirajaa, malli voi ajaa 2 GW koko
     7 vrk:n pakkasjakson. [T + P]
   - Todellisuudessa viikon jousto ei ole siirtoa vaan tuotannon keskeytystä (sellu, metallit, elektrolyysi,
     datakeskukset). Lämpöpumppujen ja sähköautojen implicit DSR siirtää tunteja, ei päiviä. [P]
   - **ERAA-datapaketista (tarkistettu 14.12.2026, `tieto/todisteet/eraa/data/`):** [T]
     - EVA:n +2 000 MW = Residential_DSR band 1 (1 000 MW) + Commercial_DSR band 1 (1 000 MW), lähde
       "VOLL CONE study". Aktivointiraja 3 h/vrk (kotitaloudet) ja 4 h/vrk (palvelut), aktivointihinta 9,57 €/MWh,
       CAPEX 76 / 41 €/kW, elinikä 15 v. → Tämä 2 GW kattaa vain päivän 3–4 huippotuntia, ei vuorokautta.
     - Lisäksi National Trends -skenaarion nykyinen explicit DSR FI: 1 332 MW (2028), 1 679 (2030), 2 132 (2033),
       2 490 (2035); siitä 1 282 / 1 617 / 2 053 / 2 233 MW mallinnettu **24 h/vrk** (hinnat 150–1 500 €/MWh),
       vain yksi kaista 8 h/vrk. Rajoitusta peräkkäisille vuorokausille ei ole.
     - Vertailu: Viron DSR 173–235 MW, 6 h/vrk, 2 000 €/MWh; SE3/SE4 24 h/vrk.
   - **Johtopäätös:** 7 vrk:n tuulettomalla pakkasjaksolla ERAA:n Suomen jousto on noin 1,3 GW koko ajan
     (teollisuus, 24 h/vrk, kestoa ei rajoiteta) + 2 GW kotitalous- ja palvelujoustoa 3–4 h/vrk. Kestävyys on
     testaamatta teollisuuskaistan osalta; se on mallin heikoin oletus pitkässä tapahtumassa. [P]
8. **Viron oma luotettavuusstandardi on 8 h/a** (Annex 1). ERAA:n LOLE 13–44 h/a ylittää senkin. [T]
5. **Maakommentti (FI):** niukkuustapahtumat 1–4 GW, kesto enintään 56 h; strateginen reservi voimassa 2032 asti,
   mutta siihen ei ole sopimuksia; Meri-Pori on Huoltovarmuuskeskuksen kriisireservinä vuoden 2026 loppuun. [T]
7. **Maakommentti (DK):** ERAA 2025:n säävuosivalinta on hieman keskimääräistä lämpimämpi. Suomen LOLE voi siis olla
   aliarvioitu kylmien vuosien osalta. [T + P]
6. **Ruotsi** nimeää syyksi naapurialueiden samanaikaisen niukkuuden. [T]

### 6.1 Toteutunut hintajousto talvella 2025–2026 (`tieto/analyysit/dsr-2026/`)

Perusmalli (OLS, hinta < 100 €/MWh -tunnit, R² 0,88, jäännöksen sd 443 MW): kulutus ~ lämpötila, 24 h lämpötila,
tunti × arki/vkl, pyhät. Jäännös korkean hinnan tunteina: [T: laskettu; P: tulkinta]

| Hinta €/MWh | h | jäännös ka MW | lämpötila ka |
|---|---|---|---|
| < 100 | 1 239 | +4 | −4,4 |
| 100–150 | 518 | −367 | −12,2 |
| 150–250 | 294 | −445 | −12,7 |
| 250–500 | 83 | −595 | −15,1 |
| ≥ 500 | 1 | (−1 015) | — |

- Kylmin kymmenys (≤ −18,1 °C, sama ka −20,3 °C): halvat tunnit +31 MW, ≥ 150 €/MWh −539 MW → ero noin 570 MW.
  Ei selity lämpötilamallin harhalla.
- Hintajaksoja ≥ 150 €/MWh 47, pisin 22 h. Jäännös ei hiipunut jakson sisällä (13+ h: −601 MW).
- Suuruus on samaa luokkaa kuin ERAA:n National Trends -DSR alle 375 €/MWh (noin 540–790 MW, 2028).
- **Ei testattu:** ≥ 500 €/MWh (1 tunti) eikä monen vuorokauden kesto (pisin jakso 22 h). Tuonti SE1:stä oli täynnä,
  mutta katkaisi jaksot.
- Reagoija on tuntematon. Todennäköinen osa: kaukolämmön sähkökattilat, jotka ajetaan alas kalliina tunteina
  (polttoaineen vaihto, ei tuotannon keskeytys). [?] Tarkistettava.
- Varaukset: tuntihavainnot eivät ole riippumattomia (autokorrelaatio), joten keskivirheet ovat liian pieniä;
  hinta ja kulutus määräytyvät yhdessä.

### 6.2 Toteutunut tuonti tiukkoina tunteina, talvi 2025–2026 (`tieto/analyysit/tuontivarmuus-2026/`)

MARIa edeltävä vertailutaso. ENTSO-E A11 fyysiset virrat, tunnin ka, nettotuonti Suomeen (+). [T: laskettu]

| Tunnit | h | nettotuonti ka / max MW | SE1 | SE3 | EE | FI–EE hinta sama |
|---|---|---|---|---|---|---|
| Koko talvi | 2 160 | 1 232 / 3 421 | +1 413 | +615 | −824 | 44 % |
| FI ≥ 150 €/MWh | 381 | 2 104 / 3 421 | +1 719 | +947 | −595 | 77 % |
| FI-kulutus ylin 5 % (≥ 14 323 MW) | 108 | 1 554 / 3 375 | +1 605 | +718 | −803 | 54 % |
| Kylmin 10 % (≤ −18,1 °C) | 216 | 2 025 / 3 375 | +1 716 | +873 | −603 | 74 % |
| Pisin ≥ 150 €/MWh -jakso (2.2.2026, 22 h) | 22 | 2 897 / 3 375 | +1 773 | +1 115 | −53 | 95 % |

- **Viro toi Suomeen vain vähän ja harvoin.** Suomi vei Viroon 98 % talven tunneista ja 90 % ≥ 150 €/MWh -tunneista.
  Tuontia Virosta oli 40 kalliina tuntina (ka 116 MW, enintään 356 MW).
  Valinta ratkaisee: tunteina, joina nettotuonti oli yli 3 000 MW (47 h), EE toi Suomeen 37 tuntina (79 %), suurimpana
  tuontituntina 30.1.2026 klo 19 Suomen aikaa 212 MW. Tämä toistaa SM-021 § 02:n havainnon (78 %). Viro tuli siis mukaan
  juuri syvimpinä tunteina, mutta pienellä teholla; koko talvena EE→FI-virtaa oli 60 tuntina. [T]
- Tuonti tuli Ruotsista: SE1 + SE3 enintään 3 298 MW tunnissa. Kalliina tunteina FI erosi hinnaltaan SE1:stä ja SE3:sta lähes
  aina ja kytkeytyi EE:hen (sama hinta 77 %, pisimmällä jaksolla 95 %). **Hintaero ei flow-based-kytkennässä osoita,
  että juuri tämä raja oli täynnä**: SE1→FI-virta oli ≥ 90 % talven maksimistaan (2 105 MW) vain 11 %:na kalliista tunneista,
  SE3→FI (max 1 196 MW) 55 %:na. Sitova rajoite voi olla muualla (esim. SE1:n sisäinen tai Pohjoismaiden CNE). [?]
- **Kestotuonti (suurin liukuva keskiarvo):** 24 h 3 096 MW, 72 h 2 804 MW, 144 h 2 452 MW, 168 h 2 445 MW nettona;
  Ruotsista (SE1 + SE3) 144 h 2 855 MW. Paras kuuden vuorokauden jakso alkoi 2.2.2026. Hetkellinen maksimi (3 421 MW)
  ei siis kuvaa viikon mittaista tuontia. Luvut ovat toteutunut markkinatulos, eivät kapasiteetti: tuonti voi jäädä
  alle rajan myös siksi, ettei Suomi tarvinnut enempää.
- Baltia oli samaan aikaan omassa kulutushuipussaan: ≥ 150 €/MWh -tunneista EE 40 %, LV 40 %, LT 37 %, SE3 42 %
  (odotus ilman samanaikaisuutta 10 %). SE1 vain 8 %.
- Fingridin talviarvion tuontikapasiteetti (Ruotsista 2 400 MW, Ruotsista ja Virosta 3 400 MW, talvi 2025–2026) on
  siirtokapasiteetti. Toteutunut Viro-osuus tiukkoina tunteina oli nettona vientiä. [P] Laskelma, jossa EE tuo ~1 000 MW
  Suomeen samanaikaisessa pakkasjaksossa, ei saa tukea talvesta 2025–2026.
- Rajaus: yksi talvi; ≥ 150 €/MWh on hintastressin mittari, ei fyysisen niukkuuden osoitus (FI kallein jakso ka 330 €/MWh).
  Virta seuraa hintaeroa; todellisessa Suomen niukkuudessa EE-suunta voisi kääntyä, jos Virossa on ylijäämää. ERAA:n
  EE LOLE 13–44 h/a viittaa siihen, ettei sitä ole varmasti. Tuloksia ei yleistetä vuoteen 2029 ilman lisätalvia ja
  muuttuneen kapasiteetin huomioimista.
- Tarkastettu: ChatGPT (Marko + ChatGPT, 15.12.2026, keskustelussa). Puuttuvien virtojen nollaus ja tuntien peräkkäisyys
  korjattu koodiin; ei muuttanut lukuja. Hintaero-tulkinta, EE-sanamuoto, yleistysraja ja kestotuonti korjattu tähän.

### 6.3 Kotimainen korjauskyky samoina tunteina: mFRR, talvi 2025–2026 (`analysoi_saato.py`)

Syöte: WEM:n lukittu kalibrointiaineisto (DS 373 tarjottu ylössäätö, DS 342 aktivoitu, DS 244 hinta, 15 min; tiiviste
11b0dc5b68a2). Ei uutta hakua. MARIa edeltävä vertailutaso. [T: laskettu]

| Tunnit | tarjottu ylös med / p10 MW | aktivoitu ylös ka MW | RP_margin < 40 % | ylössäätö ≥ 500 €/MWh (varttia) |
|---|---|---|---|---|
| Koko talvi (2 160 h) | 958 / 655 | 50 | 0,3 % | 52 |
| FI ≥ 150 €/MWh (381 h) | 678 / 574 | 49 | 1,0 % | 46 |
| Kylmin 10 % (216 h) | 921 / 644 | 43 | 0,6 % | 18 |
| Pisin ≥ 150 €/MWh -jakso (2.2.2026, 22 h) | 632 / 499 | 74 | 5,7 % | 18 |
| Paras 144 h tuontijakso (alk. 2.2.2026) | 788 / 615 | 41 | 0 % | 7 |

- **Korjauskyky on pienimmillään juuri silloin, kun tuonti on suurimmillaan.** Tarjottu ylössäätö kalliina tunteina
  678 MW (mediaani), 29 % vähemmän kuin koko talven 958 MW. [P] Joustava kapasiteetti on jo myyty day-ahead-markkinalle.
- Aktivoinnit pysyivät pieninä (ka 40–75 MW), ja RP_margin oli yleensä lähes 100 %. Niukkuus oli lyhyitä piikkejä:
  52 talven ≥ 500 €/MWh -varttia, joista 46 kalliina tunteina.
- **Talven tiukin hetki 2.2.2026 klo 8.00 Suomen aikaa:** ylössäätöhinta 4 400 €/MWh, tarjottu 529 MW, aktivoitu 495 MW,
  RP_margin 6,4 %. Samalla tunnilla day-ahead 407 €/MWh, kulutus 14 497 MW, nettotuonti 2 685 MW
  (SE1 +1 679, SE3 +1 162, EE −156). Tuonti Ruotsista oli lähellä talven maksimia, ja Suomi vei Viroon.
- Paras 144 h tuontijakso ei ollut korjauskyvyn kannalta tiukka (RP_margin ≥ 46 %, max 700 €/MWh): pitkä jakso ei ollut
  sama kuin terävin hetki.
- Rajaus: DS 373 sisältää vain käytettävissä olevat tarjoukset; kuvaa tarjontaa, ei fyysistä varakapasiteettia. MARIn jälkeen
  sama sarja muuttaa merkitystään (yhteinen tarjouslista), joten vertailu tähän tasoon tehdään saman määritelmän sarjalla. [?]

## 7. Lisäkapasiteetin vuoto naapureihin [P]

- Vain Suomessa niukkuutta: lisäkapasiteetin hyöty jää Suomeen.
- Kaikilla niukkuutta: markkinakytkentä ja curtailment sharing jakavat sen siirtorajojen puitteissa (vienti EE noin 1 000,
  SE3 1 200, SE1 noin 1 900 MW). Suomen oma LOLE paranee vähemmän kuin MW-määrä antaisi olettaa.
- Vientiä ei voi rajoittaa kotimaisen niukkuuden vuoksi (EU-sähkömarkkina-asetus, 70 % -sääntö) [?] artiklaviite tarkistamatta.
- Seuraus: toimitusvarmuus on alueellinen hyödyke. Maksaja (Suomi) ja hyötyjä (alue) eriytyvät, mikä on OGAS3-rajauksen kysymys.

## 9. Svenska kraftnät KMA2025 (Kortsiktig marknadsanalys 2026–2030, maaliskuu 2026)

Tarkistettu PDF:stä 15.12.2026 (Markon toimittama tiedosto, sha256 `e03ed255447502dc…`; ei tallennettu repoon,
tekijänoikeus epäselvä). KMA ei ole ennuste vaan suunnittelumalli (s. 3), 35 säävuotta (s. 5). [T]
- SE1:n keskimääräinen energiaylijäämä 14 TWh (2026) → −1 TWh (2030): nettoviejästä nettotuojaksi (s. 16, 28). [T]
- 2030 SE1 nettotuo Pohjois-Suomesta; vienti- ja tuontimäärät lähenevät (s. 25). [T]
- SE1–FI-hintaero kapenee; Suomen hinta laskee jakson lopussa suhteessa SE1:een vahvistuneen taseen vuoksi (s. 17, 21). [T]
- Sitovat nätelementit (s. 62): SE1–FI-CNEC A 11,8 % ajasta 2026 → 3,2 % 2030; SE1–FI-CNEC B 19,6 % ajasta 2030
  (varjohinta 9,4 tEUR/MWh). Lisäksi SE1–FI:n RAM < 70 % Fmax:sta 25 % ajasta 2030. [T]
  (Korjaus: aiempi WebFetch-ote yhdisti kaksi eri CNEC:iä muotoon "11,8 → 19,6 %".)
- Oletukset: Suomen kulutus 88 → 116 TWh (2026–2030), 6–11 TWh alempi kuin KMA2024:ssä (s. 10); Suomen muu
  lämpövoima 6 305 → 5 699 MW (s. 35); Baltian muu lämpövoima 4 373 → 3 313 MW (s. 37). EU ETS 71,9 → 82,0 €/t (s. 41). [T]
- Ruotsin kysyntä: teollisuus 48 → 62 TWh, vety 0 → 13 TWh (s. 9); alueittain ei eritelty. [T]
- Ei erillistä Suomen tai Baltian riittävyyslukua (energiatase, ei tehotase). [T]
- Seuraus tuontivarmuudelle: SE1 on ainoa naapuri, jolla on pelivaraa (ERAA § 6), ja KMA2025 ennakoi sen ylijäämän
  katoavan vuoteen 2030. Energiatase ei kuitenkaan kerro talvihuipun tehotasetta. [P]

## 8. Kytkennät ACI:n työhön

- **WEM § 12 (BCI)** mittaa FI–SE1-hintaeron sitovuutta, koska flow-based-laskennassa ei ole kahdenvälistä NTC:tä.
- **WEM § 16** EstLink-käyttöaste: raja on Baltic CNTC, joten NTC-suhde on siellä mielekäs.
- **Q-012** (4/2027): samanaikaisuuden testi § 1 kohta 7.
- **TN-025 / poikkeama 13:** HE 354/2026:n kapasiteettisitoumus koskee samaa tarjousaluetta (koko Suomi);
  tuonti ei kelpaa sitoumukseksi.
