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
