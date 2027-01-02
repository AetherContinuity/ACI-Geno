# WEM-seuranta: kuukausiajo

Kytkee WEM-välimuistin (aci-fingrid-acquisition, `wem/sarja/<ds>/<kk>.json`) ACI-Genon lukittuihin mittauksiin.
Workflow `wem-seuranta.yml` ajaa kuun 5. päivänä ja kirjoittaa tulokset haaraan `wem-seuranta` (ei mainiin).
WEM-monitori lukee tulokset sieltä. Laskenta ei tapahdu selaimessa, joten menetelmä pysyy lukittuna.

1. **Tiukat jaksot:** `kokoa.py` → lukittu `../tiukat-jaksot/kuvaa.py` (muuttamaton) → `tulos-talvi-<talvi>.json`.
2. **Talven huipputunti ja SE1-siirto:** `huipputunti.py` → `huipputunti-talvi-<talvi>.json`. Piste merkitään KMA 2025:n
   mallinnetun vuosisiirron (SE1→FI 10 → −1 TWh/v 2026–2030; Liite B v0.30, varmentamatta) rinnalle.

**Lähtötaso talvi 2025–26:** huippu 8.1.2026 klo 17.00 Suomen aikaa, kulutus 15 553 MW, tuonti SE1:stä 1 791 MW
(94 % Aurora Line -kapasiteetista 1 900 MW). Haettu proxysta, koska välimuisti alkoi 16.12.2026.

Talven 2026–27 RP_margin-sarja on vajaa ennen 16.12.2026 (lokakuu–joulukuun puoliväli puuttuu); se kirjataan tulokseen.

## Havainto 17.12.2026: 1 900 MW ei ole fyysinen katto

Ensimmäinen kuukausiajo (run 49959399125, haara `wem-seuranta`): talven 2026–27 tähänastinen kulutushuippu 15.12.2026
klo 16.15 Suomen aikaa, 14 000 MW, tuonti SE1:stä **1 930 MW** (DS 60, 15 min keskiarvo). Fingridin 1 900 MW on rajan
enimmäiskapasiteetti, mutta flow-based-laskennassa fyysinen siirto voi ylittää sen. Prosenttiosuus 1 900 MW:sta ei siksi
ole käyttöaste kiinteästä katosta; sitovuus todennetaan hintaerosta (FI vs SE1). Kentän `aurora_kapasiteetti_mw` nimi on
harhaanjohtava (arvo on koko rajan enimmäiskapasiteetti, ei Aurora Line); nimetään uudelleen seuraavassa skriptimuutoksessa.
Liite B v1.1:n "94 % enimmäiskapasiteetista" on laskettu oikein Fingridin luvusta; tämä täsmennys viedään liitteeseen vain,
jos liitettä päivitetään muusta syystä.

## Rakennemuutos: MARI-liittymä (kirjattu 21.12.2026, ennen vaikutusta; aikataulu korjattu samana päivänä)

Pohjoismaiset kantaverkkoyhtiöt aikovat liittyä eurooppalaiseen mFRR-energian MARI-alustaan Q1 2027 (Svk, Balancing market
outlook 2030, päivitys 9.6.2026, s. 45). MARI:ssa mFRR-energiatarjousten hintarajat ovat ±15 000 €/MWh (Svk, konsultaatio
tasehallinnan ehtojen muutoksesta). Muutos osuu kesken talven 2026–27 mittauskauden.

**Korjaus 21.12.2026:** Svk:n raportin Q1 2027 on vanhentunut. Fingridin tiedotteen (2.9.2026) mukaan pohjoismaiset
kantaverkkoyhtiöt siirsivät liittymistä, koska MARI-alustalle tarvittava kriittinen muutospyyntö ei valmistu aiemmassa
aikataulussa; todennäköisin ajankohta on syys–lokakuu 2027, ja päivä vahvistetaan myöhemmin. Fingridin uusi
markkinajärjestelmä Mimosa otetaan käyttöön samassa yhteydessä. Talvi 2026–27 mitataan siis kokonaan nykyisellä
pohjoismaisella mFRR-energiamarkkinalla; rakennemuutos osuu talven 2027–28 alkuun. Alla oleva jako ennen/jälkeen koskee
sitä talvea.

Vaikutus WEM:n mittareihin:

- **RP_margin** (DS 373, DS 342) on määräpohjainen. Se ei riipu hintakatosta, mutta tarjousten ja aktivointien määrä voi
  muuttua, kun tarjouksia aktivoidaan Euroopan laajuisesti. Talven 2027–28 tulos raportoidaan erikseen ennen ja jälkeen
  liittymäpäivän, jos liittymä osuu mittauskaudelle; lukittu menetelmä (`kuvaa.py`) ei muutu.
- **Ylössäätöhinta** (DS 244, §14:n hintapiikit) ei ole vertailukelpoinen yli liittymäpäivän, koska hintakatto ja
  hinnanmuodostus muuttuvat.

Liittymäpäivä kirjataan tähän, kun se on vahvistettu. Svk:n raportissa ei ole SE1–FI-kohtaista tarjousniukkuuden sarjaa;
Ruotsin mFRR-kapasiteettimarkkinan enimmäismäärä on 1 300 MW ylös ja 1 155 MW alas (s. 42).

## Selittävä muuttuja: mFRR-tuonti (kirjattu 21.12.2026, ennen talven 2026–27 tulosta)

RP_margin (DS 373, DS 342) mittaa vain suomalaisten osapuolten mFRR-tarjouksia (Fingridin datasettikuvaukset). Rajan yli
tuotu säätöenergia näkyy erikseen sarjassa DS 381 (mFRR-energian nettovienti +, tuonti −; 15 min). DS 381 lisättiin
välimuistiin 21.12.2026, joten sen kuukausisarja alkaa joulukuusta 2026.

Talven 2026–27 tuloksen yhteydessä raportoidaan tiukoilta varteilta (RP_margin < 0,4) mFRR-nettotuonti ja se, oliko
SE1–FI-yhteys sitova (hintaero). Tämä on **selittävä jälkikäteinen analyysi**, ei osa lukittua menetelmää (`kuvaa.py`
ei muutu). Kysymys: paikkasiko tuonti matalan kotimaisen marginaalin, vai osuiko se sitovaan yhteyteen.

## Rakenneriskit Ruotsin politiikasta (kirjattu 21.12.2026; seurataan, ei mitata)

Suomen tiukkojen tuntien tuonti tulee SE1:stä, ja suomalainen RP_margin voi nojata myös rajan yli tuotuun mFRR:ään (DS 381).
Kaksi Ruotsin poliittista linjaa voi muuttaa tätä. Kumpikaan ei ole päätös.

1. **Vienti ja pullonkaulatulot.** Energiaministeri Busch uhkasi 16.3.2026 rajoittaa vientiä naapurimaihin, jos EU:n
   verkkopaketti ohjaisi 25 % pullonkaulatuloista EU-hankkeisiin (Reuters; hallituksen puhe Energiarådetissa 16.3.2026).
   Toukokuussa uusien vientikaapelien suunnittelu keskeytettiin ja Tanskan-yhteyden uusiminen pantiin tauolle
   (regeringen.se 8.5.2026). Kesäkuussa jäsenmaat lievensivät ehdotusta (Reuters 17.6.2026). Uhka kohdistui pääosin
   Manner-Euroopan kaapeleihin; SE1–FI-yhteyttä ei mainittu erikseen. Svk:n pullonkaulatulot 2025: 30,5 mrd SEK, josta
   22,6 mrd sisäisistä pullonkauloista ja 2,0 mrd SE–FI-rajalta (Ei PM2026:01).
2. **Tarjousaluejako.** Hallituksen tavoite on vähemmän tarjousalueita, pitkällä aikavälillä yksi. Svk:n tehtävää
   laajennettiin 5/2026: raportti rakenteellisesta ylikuormituksesta (EU-prosessin käynnistämiseksi) ja arvio erillisistä
   vientialueista (regeringen.se). ENTSO-E:n tarjousaluetarkastelu (4/2025) ei löytänyt Ruotsille nykyistä tehokkaampaa
   jakoa. Jos SE1 yhdistetään etelään, SE1:n hinta nousee ja SE1–FI-hintaero, joka ohjaa tuontia Suomeen, kapenee.

**Tilanne 21.12.2026:** uusi hallitus (M, C, KD, L; pääministeri Kristersson, energiaministeri Carl-Oskar Bohlin)
4.12.2026. Hallitusohjelmassa ei mainita vientiä, kaapeleita eikä tarjousalueita; talven sähkön hintojen todetaan voivan
olla ennätyskorkeita.

**Vaikutus WEM:iin:** ei mittarimuutosta. Jos jompikumpi toteutuu, se kirjataan rakennemuutokseksi kuten MARI, ja
SE1-tuonnin ja mFRR-tuonnin sarjat (DS 60, DS 381) jaetaan ennen/jälkeen. Vesivoiman ympäristölupien uudelleenarviointi
(kansallinen suunnitelma, enintään 1,5 TWh, säätökyky ei saa heikentyä) seurataan samalla periaatteella.

## SE1:n oma kuukausitase (lisätty 31.12.2026)

Pohjoisen uusi teollisuuskuorma näkyy SE1:n omassa kulutuksessa ennen kuin se pienentää tuontia Suomeen. `se1_tase.py`
laskee kuukausittain kulutuksen (A65), tuotannon (A75), ylijäämän ja nettosiirron Suomeen (A11, fyysinen virta) ENTSO-E:stä.
Kuukausiajo täydentää sarjan haaraan `wem-seuranta`; WEM § 18 lukee sen. Lähtötiedosto on `se1-tase.json` ja tuntisarja
`se1-tunnit-2025-2026.csv.gz`. Ei osa lukittuja menetelmiä.

| | 2025 | 2026 (kesken, 8 749 h) | KMA 2025, vuosi 2026 |
|---|---|---|---|
| Kulutus, TWh | 11,11 | 10,69 | – |
| Tuotanto, TWh | 26,81 | 26,76 | – |
| Ylijäämä, TWh | 15,70 | 16,07 | 14 |
| Netto Suomeen, TWh | 5,91 | 8,01 | 10 |
| Tuontitunnit Suomeen | 84,5 % | 81,2 % | 87 % |

- KMA:n luvut ovat säävuosien keskiarvoja ja sen tuntiosuus kauppavirtaa. Yhden vuoden ero ei vahvista eikä kumoa skenaariota.
- Kulutuksen kasvua ei näy vuosina 2025–2026.
- Ristiintarkistus: A11 ja Fingridin DS 60 täsmäävät (401 tuntia joulukuussa 2026, keskiero 2 MW, suurin 29 MW).
- Poikkeama: kulutussarjassa on 28.3.2026 noin 4 000–4 400 MW:n tunteja, kun talvihuiput ovat muuten alle 2 500 MW.
  Epäillään lähdevirheeksi. Jätetty korjaamatta; vaikutus kuukausisummaan on pieni.

**Kattavuus talvella** (`se1_kattavuus.py`; tammi-, helmi- ja joulukuu 2026, 1 548 tuntia, joina nettovirta Suomeen yli
1 500 MW): SE1:n oma ylijäämä kattoi viennin 88 %:ssa tunneista. Tasainen lisäkulutus 5 TWh/v pudottaa osuuden 61 %:iin ja
10 TWh/v 17 %:iin. Laskelma on staattinen: vesivoiman lisäajoa ja läpikulkua SE2:sta ei mallinneta, joten se ei ennusta
tuonnin määrää.

### Lämpötilakorjaus ja Aurora Line (lisätty 2.1.2027)

`se1_lampokorjaus.py`, tulos `se1-lampokorjaus.json`, aineisto `alueet-lampotila-tunnit-2025-2026.csv.gz` (ENTSO-E:n kulutus
SE2–SE4 ja FI, Suomen tuulivoima, kuuden pisteen lämpötila Open-Meteosta; haku `hae_alueet.py`). Kuvaileva kahden vuoden vertailu, ei trendi.

**Haun poikkeama:** sarjat haettiin ensin 1.1.2027 kaappausikkunassa ja osin rinnakkain, vastoin sääntöä S-04 (Claude). Haku uusittiin
2.1.2027 peräkkäin, ja tulos perustuu siihen. Yhteiset tunnit olivat kaikissa sarjoissa samat. OGAS3:n tammikuun kaappaus valmistui 1.1.

| Alue | Raaka muutos | Lämpötilakorjattu | Keskivirhe |
|---|---|---|---|
| SE1 | −50 MW (−3,9 %) | −61 MW (−4,8 %) | 11 MW |
| SE2 | −18 MW (−1,0 %) | −32 MW (−1,8 %) | 22 MW, ei erotu nollasta |
| SE3 | +334 MW (+3,6 %) | +224 MW (+2,4 %) | 72 MW |
| SE4 | +33 MW (+1,4 %) | +5 MW (+0,2 %) | 21 MW, ei erotu nollasta |
| FI | +456 MW (+4,7 %) | +343 MW (+3,6 %) | 50 MW |

- SE1:n lasku on yhtä suuri yöllä ja päivällä (kumpikin −4,6 %), ja 2 %:n kvantiili putosi 801 → 718 MW. Se sopii jatkuvan
  kuorman laskuun eikä pientuotantoon. Syytä ei ole todennettu. Tulos kestää lämpötilarajan ja kuukausivakioiden vaihdon (−61…−67 MW).
- SE3:n ja SE4:n lämpötilana on käytetty Suomen pisteitä, joten niiden korjaus on karkea.
- **SE1–FI-virran taso muuttui marraskuun 2025 puolivälissä:** huippu 1.–10.11. oli 1 292 MW ja 15.–30.11. 1 992 MW (Aurora Line).
  Vuosia 2025 ja 2026 ei siksi pidä lukea tuonnin trendinä. Jos vuoden 2026 virta leikataan 1 200 MW:iin, netto on 5,81 TWh
  (2025: 5,91; 2026 toteuma 8,01); 1 500 MW:n katolla 7,07 TWh. Kattoa vastaava raja vaihteli vuonna 2025, joten luvut ovat haarukka.
- Tammi–helmikuu 2026 oli Suomessa noin 7 astetta edellisvuotta kylmempi (−10,6 / −3,2 °C, painotettu), mikä kasvatti tuonnin tarvetta. Lämpötilan ja
  kapasiteetin osuuksia ei voi erottaa siististi, koska ne vaikuttavat yhdessä.
- SKGS arvioi 6/2026 SE1:n teollisuuden käytöksi 9 TWh (2025) ja 11 TWh (2026). ENTSO-E:n koko kulutus oli 10,7 TWh. Luvut eivät
  ole suoraan vertailukelpoisia: SKGS:n rajausta tehtaiden oman tuotannon osalta ei ole varmistettu.
