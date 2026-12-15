# Tarkastus: WEM-EXTERNAL-LITERATURE-REVIEW-2026-12-15-CHATGPT.md

15.12.2026 · Claude · Markon pyynnöstä. Tarkastettava tiedosto (commit 6949be0) jää sellaisenaan; tämä on erillinen tarkastus.
Periaate: alkuperäislähde, ei tiivistelmä; havaittu ja mallinnettu erikseen; omin sanoin.

## 1. Korjaukset katselmukseen

**L1 Kittel, Roth & Schill.** Luettu arXiv 2411.17683 kokonaan (lehtiversio ei auennut; luvut voivat poiketa hieman).
Varastotarve, mediaani / maksimi yli 35 säävuoden:

| Skenaario | Mediaani TWh | Maksimi TWh |
|---|---|---|
| Saarekkeet | 232 | 378 |
| TYNDP-sähkösiirrot | 206 | 385 |
| Sähkö- ja vetysiirrot | 170 | 351 |
| Kuparilevy | 91 | 159 |

- Katselmuksen "351 TWh realistisemmilla siirtoyhteyksillä" on vetysiirtoskenaarion maksimi. **Oikaisu 15.12.2026:** kirjoittajat
  itse kutsuvat tätä skenaariota tiivistelmässä "policy-relevant interconnection", joten katselmuksen sanamuoto vastaa lähdettä.
  Asiahuomio pysyy: pelkillä sähkösiirroilla maksimi ei pienene.
- **Vastanäyttö on pahimman tapahtuman osalta liian vahva.** Sähkösiirrot pienentävät tavallisen vuoden tarvetta, mutta
  maksimi ei juuri muutu (378 → 385). Selvä lasku vasta vedyllä tai kuparilevyllä. Pahin tapahtuma talvi 1996/97, monessa
  maassa yhtä aikaa, kuukausia, vuodenvaihteen yli. Rajaukset: ei vesivoimakuivuutta, täydellinen ennakointi, ei ilmastonmuutosta.

**L2 Malmipuro ym.** Luettu koko teksti (PDF Markolta 15.12.2026, sha256 16fae2b3283255b5…, ei repossa). Vastaanotettu 22.10.2025,
korjattu 8.6.2026. **Katselmuksen luvut pitävät:** 35 säävuotta 1982–2016 (ERAA 2022 PECD, historiallinen, ei ilmastoprojektioita),
FI 2,6–9,1 h/a sähköautojen joustosta riippuen (EE 0,1–0,6, SE3 0–0,3; ERAA 2024 LOLE 2030: FI 6,5, SE3 7,4, EE 6,6 h/a).
- Pahin vaje FI: noin 1 500 MW perustapauksessa, lähes 4 000 MW OL3 + Estlink 2 poissa (H25 %, säävuodet 2007, 2011). Pahimmat
  kahden viikon jaksot tammi–helmikuussa; hinta katossa "useita peräkkäisiä tunteja tai jopa päiviä" – kestoja ei tekstissä lukuina.
- Samat säävuodet ongelmallisia myös SE, NO, DK -alueilla; ongelma leviää siirtoyhteyksien kautta (osittainen tuki samanaikaisuudelle).
- Herkkyys: kokonaiskysyntä ±5 % → niukkuus jopa kymmenkertaiseksi tai lähes nollaan (FI H25 %: 0,06 h).
- **Tarjontaoletukset optimistisia:** FI 13 GW maatuulta 2030 (kirjoittajat itse: optimistinen, nyt noin 9 GW ja rakentaminen lähes
  pysähtynyt); CHP 4 150 MW kiinteänä, ei poistumia eikä investointeja. Yhteistuotannon poistuminen pahentaisi tuloksia.
- Reservejä ei mallinneta (keinotekoinen vajegeneraattori 3 999 €/MWh ei ole strateginen reservi).
- Havaittu jousto: tammikuu 2024 ja marraskuu 2023 noin 1 000 MW (viitteet [29], [37]); mallin DSM FI 1 689 MW.
- Zenodo-aineisto kattaa vain 10 säävuotta 2007–2016 (pahimmat 2007 ja 2011 mukana).

L3 ja L4: ei tarkastettu.

## 2. Katselmuksesta puuttuvat, kokonaan luetut

**K1 Koivunen & Syri 2024**, Energies 17(23) 5928, doi:10.3390/en17235928. PLEXOS, FI/Baltia/SE/NO/DK, 2024 ja 2030, 35 säävuotta
1982–2016. Mallinnettu, ei validointia havaittuun.
- 2030 niukkuustunteja (3 999 €/MWh) keskimäärin 2,09 h/a; OL3 poissa tammikuussa 9,17 h/a. Niukkuutta 10 säävuodessa 35:stä,
  yli 10 h kahdessa. Jäännöskuorman huippu 17,2 GW (säävuosi 2007).
- Jousto oletettu 10 % huippukuormasta (FI 1 689 MW 2030), portaittain 200–1 000 €/MWh.
- Samanaikaisuus vain osin: 73 kalliista tunnista 4 johtui muista alueista. LOLE/EENS ei laskettu.

**K3 Li, Basu, Watson & Russchenberg 2021**, Energies 14(20) 6508. Simuloitu tuotanto (Renewables.ninja, MERRA-2, 1985–2016,
kapasiteetti 2016 tasolla), 11 maata, mm. FI (EE, LV pois). Tapahtuma: tuuli ja aurinko < 20 % yli 24 h.
- Lähes kaikki loka–helmikuussa, marras–tammikuussa noin 50–100 h/kk/v (Ruotsi yli 150).
- Naapurimaiden korrelaatio noin 0,3–0,4 (DK–SE 0,5–0,6); kaikissa maissa yhtä aikaa harvoin. Yhdistetty järjestelmä:
  tapahtumataajuus 3–9 % → noin 3,5 %. Kirjoittajat pitävät tuloksia alustavina.

**K11 Brayshaw, Poovadiyil, Fischer & Kirk-Davidoff 2026**, *Characterising European Low Renewable Availability Events in Present
and Future Climate Model Data*, Meteorological Applications 33(3) e70192, doi:10.1002/met.70192 (CC BY). Koko teksti (PDF Markolta,
sha256 2fa37ae47c9ea1f4…, ei repossa). Aineisto C3S-Energy ja ECEM (EURO-CORDEX, CMIP5, RCP8.5), 1980–2010 ja 2 °C lämpeneminen.
Tapahtuma: tuuli ja aurinko molemmat alle 30. persentiilin ≥ 2 vrk. Vain tarjonta, ei kysyntää eikä lämpötilaa.
- Historiallinen kuva johdonmukainen vasta huolellisella käsittelyllä; aineistojen välillä ja sisällä suuria eroja.
- C3S-ilmastomallit yliarvioivat 4–5 vrk tapahtumia 100–200 % omaan reanalyysiinsa nähden (ECEM selvästi parempi).
- NAO-negatiivinen talvi: enemmän tapahtumia Pohjois- ja Itä-Euroopassa.
- 2 °C: monimallikeskiarvo +5–25 % tapahtumia erityisesti pohjoisessa ja lännessä, mutta yksi malli −5–25 %; viisi tarinalinjaa,
  joita ei voi asettaa todennäköisyysjärjestykseen. Ensemble liian pieni luotettavaan ennusteeseen.
- CMIP6-pohjainen PECD-versio jätettiin pois (alle 10 v päällekkäisyyttä historian kanssa).

**Seuraus WEMin ilmastoakselille:** ilmastonmuutoksen suunta tuulikuivuuksiin on epävarma, ei automaattisesti helpottava. PECD 4.2:ta
ei käytetä sellaisenaan: projektiot validoidaan ensin reanalyysiä vasten, ja monipäiväiset (144 h) tapahtumat ovat juuri se, mitä
ilmastomallit toistavat heikoimmin. Kesto ja toistuvuus ERA5-reanalyysistä; projektiot vain tarinalinjoina.

**K12 ACER, Security of EU electricity supply – 2026 Monitoring Report, 19.11.2026.** Koko teksti (PDF Markolta, sha256 98d3d9feeace719f…,
ei repossa). Viranomaisraportti; mallitulokset ERAA 2025 -aineistosta (2028, 36 säävuotta × 15 vikanäytettä).
- **Kesto (s. 24):** ERAA 2025:n niukkuustapahtumat 2028 kestävät tunnista enintään kahteen vuorokauteen; noin 3 % ≥ 10 h; 4 h akku kattaa
  75 %. Alaviite: tapahtumien odotetaan harvenevan mutta pitenevän (viittaa ACER 2025 -raporttiin).
- **Baltia poikkeaa:** 4 h akun derating-kerroin EE 21 %, LT 27 % (EU:n alhaisimmat; ES 94 %) eli tapahtumat Baltiassa pitkiä (s. 47).
  FI ei taulukossa (alle 3 h LOLE:n alueet rajattu pois).
- **Koko (s. 28):** 60 % niukkuustunneista ENS alle 5 % huippukuormasta, 20 % alle 1 %.
- **Korreloidut shokit (s. 3, 23):** riippumattomiin keskimääräisiin vikataajuuksiin perustuvat arviot eivät tavoita harvinaisia
  korreloituneita tapahtumia; historialliset tapahtumat pitäisi ottaa käytettävyysoletuksiin. Esimerkki: elokuu 2026, Tonavan kuivuus,
  lähes 3 GW ydinvoimaa yhtä aikaa poissa.
- **Kestovaatimukset (s. 4, 23):** ACER suosii derating-kertoimia kiinteiden kestovaatimusten sijaan (vrt. TEM-työryhmän 18 + 4 × 15 h).
- **Suomi (s. 46, 49):** luotettavuusstandardi 2,1 h/a, VOLL 8 000 €/MWh, CONE-marginaaliteknologia käyttöiän pidennys (17 000 €/MW);
  KJV2026: yli 30 MW kuormat −30 % 15 minuutissa pyydettäessä.
- **Viro (s. 14):** Estlink 2 -katko 25.12.2024–20.6.2025; Viro nojasi palavakiveen; ERAA-perusteinen 750 M€ strateginen reservi.

**Seuraus WEMille:** ERAA:n "niukkuustapahtuma" on ENS-tunti; WEMin 144 h on tiukkuusjakso (kotimainen vaje), jonka sisällä tuonti ja jousto
kattavat valtaosan. Kesto ei siis ole ristiriidassa, mutta WEMin on raportoitava erikseen (1) tiukkuusjakson kesto ja (2) sen sisällä
toteutuneet katteettomat tunnit. ACER:n korreloitujen shokkien huomio tukee havaintopohjaista käytettävyyttä.

**K13 ENTSO-E, ERAA 2025 Executive Report** (ACER Decision 06/2026, Annex Ia). Koko teksti, kuvat s. 8 ja 15 tarkistettu (PDF Markolta,
sha256 07121416e1745545…, ei repossa).
- **Suomi (kuva 3, s. 8; kuva 7, s. 15):** LOLE 2030 2–3 h/a; standardi 2,1 h "riskivälin sisällä" 2028 ja 2030, ylittyy 2033 ja 2035.
  Vertailu: EE 13–14, LT 16–17, SE3 3–7 (standardi 1,0), SE4 8–13 h/a (2030). ERAA 2024:ssä FI 2030 oli 6,5 h/a (L2:n mukaan).
  CISAF-pikamenettely nojaa viimeisimpään ACER:n hyväksymään ERAA:han, joten Suomen raja 2030 on ERAA 2025:n mukaan rajatapaus.
- **Mallioletukset (s. 24):** täydellinen ennakointi (tuotanto, jousto, verkko ja viat tiedetään etukäteen), vain energiamarkkina
  (strategiset reservit vain tasapainon kannalta, ei stabiiliuden tai resilienssin), säävuodet ilmastoprojektioista.
- **EVA:n tulokatto 1 000 €/MWh (s. 25):** sijoittajat eivät laske harvinaisten äärihintojen varaan; FI00 mukana kaasun ja kivihiilen
  poistumisalueissa ja DSR-lisäyksessä (taulukko 1).

**Seuraus WEMille:** ERAA olettaa täydellisen ennakoinnin, joten ennuste- ja vikapoikkeamien korjaus (mFRR) on mallin ulkopuolella.
RP_margin mittaa juuri tätä. Tämä on WEMin selkein ero ERAA:han, ei kilpaileva riittävyysarvio.

**K15 Svenska kraftnät, En bedömning av resurstillräckligheten för svensk elförsörjning** (Svk2023/2960, 16.2.2024, kansallinen
riittävyysarvio). Koko teksti (PDF Markolta, sha256 ad33fd57005cba70…, ei repossa). EMPS/Samnett, flow-based, 35 säävuotta × 7, 2024–2028.
- LOLE Ruotsi 1,36–3,70 h/a 2024–2028 (standardi 1,0). Svk valitsi tietoisesti optimistiset oletukset; tulos "välin alapäässä" (liite 2).
- **Kuivat vuodet** (1982, 1994, 1996, 2003): LOLE esim. 2025 4,67 vs 1,85 h/a (taulukot 24, 28).
- **Syyt (taulukko 30):** 100 % niukkuustunneista 15.11.–15.3.; tuontirajoite SE4:n etelän HVDC:llä 93 % (2024) → 24 % (2028);
  ydinvoimala poissa SE3:ssa 43–71 %; tuuli alle 3 000 MW 31–46 %. Niukkuus ei ole pääosin tuulikuivuutta.
- **Samanaikaisuus:** Svk:n mukaan monet niukkuustunnit liittyvät samanaikaiseen niukkuuteen naapureissa; tuontia rajoitettiin
  naapurien ERAA-LOLE:n mukaan.
- **CHP:** malli yliarvioi lauhdevoiman ja CHP:n talvikäytettävyyden 390–470 MW → LOLE aliarvioituu (luku 2.1.3).
- **Havaittu korjausmarginaali:** Kraftbalansen 2023: huipputunnilla 16.12.2022 Etelä-Ruotsissa 682 MW ylössäätötarjouksia ja
  tehoreservi; normaalitalvella ja 9 % tuulella tilanne olisi todennäköisesti ollut kriittinen. **Svk tekee siis jälkikäteisen
  huipputunnin marginaalimittauksen vuosittain.** Korjaa tämän tarkastuksen kohtaa 3: WEMin korjausvara ei ole ainoa havaittu
  mittaus. WEMin oma osuus rajautuu korjausvaran kehitykseen pitkän jakson aikana (ei vain huipputunnilla) ja Suomeen.
- FI vie Viroon yli 90 % ajasta (vrt. RAJASIIRROT § 6.2: 98 %).

**Vesivoimavarastot:** ACI:n HEM-monitori seuraa jo NVE:n magasinstatistikkia ja ENTSO-E A72:ta (SE, FI) poikkeamana saman viikon
mediaanista. WEMin SOURCE-aukko ei vaadi uutta mittaria: HEMin varastopoikkeama kirjataan WEMin tiukkojen jaksojen rinnalle.
**K14 Beck-Bang, Overgaard & Keles 2026**, *Electricity supply and demand in the European market: the effect on generation adequacy
in a dunkelflaute period*, Energy Policy 208, 114910, doi:10.1016/j.enpol.2025.114910 (CC BY). Koko teksti (PDF Markolta,
sha256 36f36f804d25f44b…, ei repossa).
- **Lähin menetelmä WEMiin.** Havaittu osa: TSO-data 2016–2023, jäännöskysyntä ja Residual Capacity Margin = jäännöskysyntä /
  joustava kapasiteetti (asennettu, ei käytettävissä oleva). Liite 7.8: FI keskimäärin 0,56, pahin vuorokausi 0,93; EE 1,01; LT 0,96.
- Mallinnettu osa: 11 maata (ei FI, ei Baltiaa), suljettu järjestelmä, deterministinen, 2035, pahin kahden viikon jakso (TYNDP-määritelmä)
  = 2.–15.1.2021 kahdeksasta säävuodesta. ENS kaikissa skenaarioissa, pahin DE; NO ei ENS:ää, SE lähes nolla (GA/DE).
- Johtopäätös: varastot ja jousto eivät kata monipäiväistä vajetta; siirto ei korvaa samanaikaista vajetta. TYNDP ei raportoi samaan
  jaksoon ENS:ää, koska se mallintaa koko vuoden keskiarvoistetulla säällä.
- Heikkoudet: SE ja NO saavat Tanskan tuotantoprofiilin; AT, BE, NL vain vuositason kapasiteettikertoimet; ei kysyntäjoustoa;
  Pipeline-skenaariota ei sovitettu kysyntään (ENS osin rakenteellinen); teksti sanoo akkujen alkavan 100 %:sta, LP-kaava nollasta.

**K16 Energiavirasto, Risk Preparedness Plan of Finland** (1393/443/2021, 16.1.2023, asetus (EU) 2019/941). Koko teksti
(PDF Markolta, sha256 b0c3afea68fa…, ei repossa).
- Sähkökriisi = merkittävä pula, joka johtaa kiertäviin katkoihin ja kestää niin kauan, että seuraa vakavia kustannuksia.
- Skenaario 2 (ääri-sää + monivikatilanne tai pitkäaikainen tuotantovaje): "possible", EENS ja LOLE "major"; asiantuntija-arvio, ei
  lukuja eikä kestoja.
- **Fingridin kolmiportainen asteikko:** "suuri sähköpulan riski" = kaikki ylössäätötarjoukset käytössä eikä tuontia saada lisää.
  **RP_margin mittaa etäisyyttä juuri tähän viralliseen kynnykseen.** Tämä sitoo WEMin korjausvaran Fingridin omaan määritelmään.
- Vapaaehtoinen tukimenettely 2022: noin 350 MW.
- Alueellisia lisämekanismeja ei pidetty tarpeellisina. Suunnitelma ja skenaariot päivitetään vähintään neljän vuoden välein
  (edellinen 1/2023).

## 3. Vertailu WEMiin

| WEMin osa | Kirjallisuus | Havainto |
|---|---|---|
| DURATION, FREQUENCY, DEPTH | K1, K3, L1 | Muut mallintavat 35–38 säävuodella; WEM havaitsee 1–2 talvea. WEM ei anna toistuvuutta. |
| CORRECTION / RP_margin | K1, L2 (reservi hintakattona), K15 (Svk mittaa huipputunnin marginaalin jälkikäteen) | Havaittu marginaali huipputunnilla on Svk:n vakiokäytäntö. WEMin oma osuus: marginaalin kehitys pitkän jakson aikana, Suomessa. |
| Kestotuonti, samanaikaisuus (RAJASIIRROT § 6.2) | K1, K3, L1 | K3:n alhainen korrelaatio koskee tuulikuivuutta; ACI:n havaittu samanaikaisuus (Baltian ja SE3:n kulutushuiput noin 40 % kalliista tunneista) koskee kylmän ajamaa kysyntää. Eri ilmiöt, erotettava. |
| Kulutusjousto (dsr-2026, kuvaileva) | K1, L2 | Kulutus lämpötilamallin alapuolella keskimäärin −445 MW hinnoilla 150–250 ja −595 MW 250–500 €/MWh, talvi 2025–2026; samaa luokkaa kuin K1:n alimmat portaat. |
| Pitkäkestoinen varastointi | L1 | WEMissä ei energiakomponenttia. Pahin tapahtuma, ei keskiarvo, mitoittaa. |

**Kestovaatimus vertailukohtana (tarkistettu 15.12.2026).** TEM:n fossiilittoman jouston työryhmä (loppuraportti 27.5.2025)
esitti tarjousvelvoitteen: vuorokausimarkkinoille vähintään 18 h klo 05–23 ja hyväksytyn tarjouksen jälkeen neljänä päivänä vähintään
15 h; rytmi 5 + 2 lepopäivää (SFW:n ja WWF:n lausunnot VN/20253/2024). Tarjousvelvoite, ei toimitusvelvoite; yöt ja 6. vuorokausi
puuttuvat, joten "78 h vs 144 h" ei ole suora vertailu. Attribuutiota Fingridin toimitusjohtajan kalvoon 5.6.2025 ei varmennettu;
neuvottelukunnan muistiossa (13.6.2025) Fingridin eriävä mielipide: vain talvitarjonta ja aktivoitumisaikavaatimuksen puute.
Työryhmä: tehovajeen odotusarvo 2030 ilman uutta kapasiteettia 9 h/a (tavoite 2,1 h), uutta kapasiteettia 800 MW.
Komission kannan vuoksi pitkäkestoiseen joustoon kohdistus pudotettiin; nykyinen talvienergiatuki (TEM 12.5.2026) perustuu
ryhmäpoikkeusasetukseen (bioenergia, CHP:n käyttöiän pidennys), rahoitus 8 + 8 M€ (2027–2028). Kestoehto avoin; tarkistetaan
asetusluonnoksesta.

## 4. WEMin puutteet

1. **Kaksi akselia sekaisin.** Järjestelmän tila (mitä on käytettävissä, geopolitiikka mukaan lukien) mitataan havainnoista – WEMin
   vahvuus. Sään toistuvuus vaatii pitkän ja ilmastokorjatun aineiston: Copernicus PECD 4.2 (historia ERA5 1950–2024, CMIP6-projektiot
   SSP126–585, 6 mallia, 2015–2100; ENTSO-E käytti projektioilmastovuosia ensi kerran ERAA 2024:ssä). Kumpikaan ei korvaa toista.
2. **168 h ikkuna** on lyhyt pahimpiin tapahtumiin (L1: viikkojen–kuukausien sarjat).
3. **Ei kynnysherkkyyttä** (Kittel & Schill 2410.00244, tiivistelmä: tulokset riippuvat kynnyksestä).
4. **Vesivoimakuivuus** puuttuu (myös L1:stä).

## 5. Lähtöoletuksia haastava näyttö

- K3: kaikkien maiden samanaikainen tuulikuivuus on harvinaista.
- K1: Suomen mallinnettu niukkuus on lähes kokonaan omaa (69/73 h), keskimäärin noin 2 h/a.
- Vastapaino: L1:n pahin tapahtuma on monikansallinen eikä sähkösiirto juuri pienennä sen tarvetta.

## 6. Seuraavaksi

L2:n Zenodo-aineistosta vajejaksojen kestojakauma (2007–2016) WEMin DURATION-mittarilla; K5 ja WP-001:n siteeraamat (Grams 2017, Bloomfield 2020, Olauson 2017,
Staffell & Pfenninger 2018, Jääskeläinen 2018) alkuperäisistä; haku havaitusta korjauskyvystä ja pohjoismaisesta riittävyydestä.
