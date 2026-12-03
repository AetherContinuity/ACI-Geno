# TN-025 S1 — Kuopion koko vuoden tuntiajo 2024

**Päiväys:** 2026-12-03  
**Tila:** koko vuoden laskennallinen integraatioajo läpäisty  
**Aineisto:** FMI Kuopio-Savilahti 2024, 8 784 tuntia  
**Koodi:** mallin/s1_annual.py ja mallin/test_s1_annual_integration.py  
**CI:** https://github.com/AetherContinuity/ACI-Geno/actions/runs/47100111156

## 1. Menettely

Kysyntäprofiili kalibroitiin koko vuoden 2024 lämpötilasarjalla. Sen jälkeen kaikki 8 784 tuntia laskettiin peräkkäin. Jokaisen tunnin varaston sulkeutuva varaustila siirrettiin seuraavan tunnin alkutilaksi.

Laskettiin kaksi skenaariota:

1. **Perustase:** varastoa ei ladata ylijäämällä. Alkutila 0 MWh.
2. **Ylijäämälataus:** Haapaniemen käyttämättä jäävää 300 MW:n nimellistä tarjontaa saa käyttää varaston lataamiseen. Alkutila 0 MWh. Tämä on idealisoitu herkkyystarkastelu, ei väite todellisesta ajotavasta.

Molemmissa skenaarioissa:
- Haapaniemen laitosalueen lämpötehon yläraja 300 MW.
- Lämpökeskusten nimellistehojen summa 362,1 MW.
- Pitkälahden uusi biokaasukattila ja sähkökattila pois käytöstä.
- Varaston energiaraja 800 MWh ja lataus-/purkutehoraja 85 MW.
- Seisontahäviö 0 %/h laskennan yksinkertaistamiseksi.
- Keskusverkon yksi lämpötase; hydrauliset siirtorajat ja paikallisverkot eivät sisälly.

## 2. Perustase — ei varaston latausta

| Suure | Tulos |
|---|---:|
| Laskettuja tunteja | 8 784 |
| Mallinnettu lämpöenergia | 1 015 600 MWh |
| Kysyntähuippu | 374,735 MW |
| Huipputunnin aika UTC | 5.1.2024 04:00 |
| Haapaniemen lämpöenergia | 1 008 421 MWh |
| Lämpökeskusten lämpöenergia | 7 179 MWh |
| Lämpökeskuksia tarvittiin | 244 tuntia |
| Lämpökeskusten suurin hetkellinen teho | 74,735 MW |
| Toimittamaton lämpöenergia | 0 MWh |
| Tunnit, joilla syntyi lämpövaje | 0 |
| Varaston lataus / purku | 0 / 0 MWh |
| Varaston lopputila | 0 MWh |

Lämpökeskusten tarve syntyi niillä tunneilla, jolloin mallinnettu kysyntä ylitti Haapaniemen 300 MW:n skenaariotarjouksen. Näitä tunteja oli 244.

## 3. Ylijäämälatausskenaario

| Suure | Tulos |
|---|---:|
| Varastoon ladattu energia | 800 MWh |
| Lataustunteja | 32 |
| Varaston suurin varaustila | 800 MWh |
| Varaston lopputila | 800 MWh |
| Varastosta purettu energia | 0 MWh |
| Lämpövaje | 0 MWh |

Varasto saavutti täyden mallinnetun varaustilan 32 lataustunnin aikana. Se ei purkautunut kertaakaan, koska lämpökeskusten nimellistehojen ylärajaskenaario kattoi kaikki mallinnetut kysyntätunnit.

Tätä tulosta ei pidä tulkita varaston todelliseksi käyttöprofiiliksi. Lataus perustuu oletukseen, että Haapaniemen nimellistä 300 MW:n tarjontaa voidaan käyttää myös ylijäämän tuottamiseen ja varastoon lataamiseen. Malli ei tunne CHP-yksiköiden todellista lämpö-/sähkö-käyttöaluetta eikä lämpöakun todellista ohjausstrategiaa.

## 4. Tulkinta ja rajat

1. **Nimellistehojen ylärajaskenaariossa lämpövajeita ei synny yhtenäkään vuoden 2024 tuntina.** Tämä on mallin tulos, ei näyttö todellisesta toimitusvarmuudesta.
2. **Lämpökeskusten käyttö on mallissa rajallista:** 244 tuntia ja 7,18 GWh. Tämä johtuu siitä, että Haapaniemi oletetaan aina käytettävissä olevaksi 300 MW:n tarjontarajalla.
3. **Lämpövarasto ei ole tässä skenaariossa välttämätön kysynnän kattamiseksi.** Ylijäämälatausskenaariossa se täyttyy, mutta ei purkaudu, koska muu nimellisteho kattaa huipputunnitkin.
4. Tämä ei osoita, että 300 MW olisi joka tunti käytettävissä, eikä että 362,1 MW lämpökeskuksia olisi samanaikaisesti käytettävissä. Käytettävyys, käynnistysajat, minimikuormat, polttoaineet ja verkkorajoitteet puuttuvat.
5. Varaston 800 MWh / 85 MW arvot ovat toissijaisesta lähteestä. Käytettävissä oleva nettoenergia, seisontahäviöt ja todellinen käyttöstrategia eivät ole vahvistettuja.
6. Mallin kysyntä on lämpötilasta kalibroitu profiili, ei mitattu tuntikohtainen kaukolämmön kulutus.

## 5. Testaus

GitHub Actions -ajossa:
- 68 TN-025-mallin testiä läpäisi, mukaan lukien koko vuoden 8 784 tunnin integraatioajo.
- 78 tieto/FMI-aineiston testiä läpäisi.
- FMI-aineiston validointi ilmoitti täydellisen sarjan: 8 784 havaintoa, 0 puuttuvaa.

Ajo: https://github.com/AetherContinuity/ACI-Geno/actions/runs/47100111156

## 6. Seuraava kysymys mallille

Tämä ajo osoittaa, että nimellistehojen ylärajaskenaario on kysyntään nähden väljä. Seuraava hyödyllinen koe ei ole lisätä monimutkaisuutta sokkona, vaan tehdä selkeä herkkyystarkastelu Haapaniemen käytettävissä olevan tehon rajoitukselle ja nähdä, missä vaiheessa lämpökeskukset ja varasto alkavat olla välttämättömiä.

Tällaisen rajoituksen arvot on merkittävä skenaario-oletuksiksi, ei Kuopion todellisiksi laitosarvoiksi.


## 7. Haapaniemen tehon herkkyyskoe

**Ajo:** https://github.com/AetherContinuity/ACI-Geno/actions/runs/47100792729  
**Koodi:** `malli/s1_hourly.py`, `malli/s1_annual.py` ja `malli/test_s1_annual_integration.py`  
**Menettely:** sama 8 784 tunnin FMI 2024 -kysyntäsarja ja samat lämpökeskusten 362,1 MW:n nimellistehot. Haapaniemen tarjontaraja asetettiin vuorotellen 250, 200 ja 150 MWth. Varaston lataus oli näissä herkkyysajoissa pois päältä, jotta vaikutus voidaan erottaa varaston ohjausoletuksesta. Varaston alkutila oli 0 MWh.

Kaikki arvot ovat skenaario-oletuksia, eivät Haapaniemen mitattuja tai vahvistettuja käytettävyysrajoja.

| Haapaniemen skenaarioraja | Haapaniemen lämpöenergia | Lämpökeskusten lämpöenergia | Lämpökeskusten käyttötunnit | Lämpökeskusten huipputeho | Lämpövaje |
|---:|---:|---:|---:|---:|---:|
| 300 MWth (perusajo) | 1 008 421 MWh | 7 179 MWh | 244 h | 74,735 MW | 0 MWh |
| 250 MWth | 989 453 MWh | 26 147 MWh | 497 h | 124,735 MW | 0 MWh |
| 200 MWth | 957 480 MWh | 58 120 MWh | 861 h | 174,735 MW | 0 MWh |
| 150 MWth | 883 810 MWh | 131 790 MWh | 2 499 h | 224,735 MW | 0 MWh |

Kaikissa neljässä skenaariossa mallinnettu vuotuinen lämpökysyntä oli 1 015 600 MWh ja huippu 374,735 MW. Lämpökeskusten nimellistehojen ylärajaskenaario kattoi jäljelle jäävän kysynnän myös 150 MWth Haapaniemi-oletuksella. Yhdessäkään skenaariossa ei syntynyt toimittamatonta lämpöä.

Varaston lataus ja purku olivat herkkyysajoissa 0 MWh, koska lataus oli rajattu pois eikä lämpövajausta syntynyt. Tämä ei osoita varaston tarpeettomuutta todellisessa käyttötilanteessa: lämpökeskusten samanaikainen käytettävyys, polttoaineet, käynnistysajat, minimikuormat ja verkon siirtorajat puuttuvat edelleen.

### Tulkinnan raja

Tulos kertoo, kuinka paljon mallin lämpökeskuskuorma kasvaa, kun Haapaniemen oletettua tarjontarajaa alennetaan. Se ei vielä kerro, riittävätkö lämpökeskukset todellisessa häiriö- tai pakkastilanteessa. Seuraava erottelukykyä parantava koe edellyttää erillistä, eksplisiittisesti hypoteettista lämpökeskusten käytettävissä olevan tehon rajoitusta tai yksikkökohtaista saatavuustietoa. Niitä ei ole tässä kokeessa oletettu.


## 8. Lämpökeskusten samanaikaisen käytettävyyden herkkyys

**Ajo:** https://github.com/AetherContinuity/ACI-Geno/actions/runs/47101230924  
**Menettely:** Haapaniemen tarjontaraja pidettiin 300 MWth:ssa. Lämpökeskusten yhteenlaskettua tarjontaa rajoitettiin skenaarioissa 100, 75 ja 50 MWth. Varaston ylijäämälataus Haapaniemestä sallittiin, ja varaustila siirrettiin tuntien välillä. Lämpökeskusten rajat ovat hypoteettisia samanaikaisen käytettävyyden rajoja, eivät yksikkökohtaisia saatavuustietoja.

| Lämpökeskusten skenaarioraja | Lämpökeskusten energia | Huipputeho | Varaston lataus | Varaston purku | Lämpövaje | Vajeen tunnit | Suurin tuntivaje |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 100 MWth | 7 179 MWh | 74,735 MW | 800 MWh | 0 MWh | 0 MWh | 0 h | 0 MW |
| 75 MWth | 7 179 MWh | 74,735 MW | 800 MWh | 0 MWh | 0 MWh | 0 h | 0 MW |
| 50 MWth | 6 535 MWh | 50,000 MW | 1 103 MWh | 303 MWh | 341 MWh | 19 h | 24,735 MW |

100 ja 75 MWth rajoissa tulos on sama kuin perusajossa, koska vuoden 2024 suurin mallinnettu lämpökeskustarve on 74,735 MW. 50 MWth rajalla tarjontaa ei enää riitä kaikilla tunneilla. Varasto lataa vuoden aikana 1 103 MWh ja purkaa 303 MWh; varaustila käy 800 MWh:ssa. Tästä huolimatta 19 tunnille jää yhteensä 341 MWh kattamatonta lämpöä. Suurin tuntikohtainen vaje on 24,735 MW.

Tämä koe osoittaa mallissa olennaisen kynnyksen: 75 MWth:n hypoteettinen käytettävissä oleva lämpökeskuskapasiteetti riittää vuoden 2024 kysyntäprofiiliin Haapaniemen 300 MWth-oletuksen rinnalla, mutta 50 MWth ei riitä edes idealisoidun varaston lataus/purkauslogiikan kanssa.

### Tulkinnan raja

Varaston lataus perustuu oletukseen, että Haapaniemen käyttämätön tarjonta voidaan ohjata varastoon kaikilla mallin sallimilla tunneilla. Nollan seisontahäviö, 800 MWh kapasiteetti ja 85 MW lataus-/purkuteho ovat mallin nykyiset yksinkertaistukset / lähdearvot, eivät tämän kokeen yhteydessä varmennettuja operaattorin käyttöarvoja. Kokeessa ei ole yksikkökohtaisia seisokkeja, polttoainevarmuutta, käynnistys- ja rampitusrajoja, CHP:n sähkön ja lämmön yhteistuotannon käyttöaluetta eikä verkon hydraulisia rajoja. Tulos on oppimisalustan herkkyyskoe, ei käyttövarmuustodiste.


## 9. Varaston latausrajoitteiden herkkyys — toteutus

**Koodimuutokset:** `malli/s1_annual.py`, `malli/test_s1_annual_integration.py`  
**Vertailukohta:** luvun 8 lämpökeskusten 50 MWth:n hypoteettinen saatavuusraja, jossa varasto latautuu ja purkautuu.

Toteutettiin kaksi toisistaan erotettua [A]-rajoitetta:

1. **Ei latausta.** Vertailu, jossa varaston lataus on pois päältä myös 50 MWth:n lämpökeskusskenaariossa.
2. **Latausenergian kumulatiivinen katto 400 MWh.** Tämä on puolet luvun 8 idealisoidun skenaarion 800 MWh:n latausenergiasta. Katto rajoittaa vuoden aikana varastoon syötettävää energiaa; se ei muuta varaston 800 MWh:n nimellistä energiakapasiteettia.
3. **Lataustehon katto 42,5 MWth.** Tämä on puolet varastolle ilmoitetusta 85 MWth:n lataustehon arvosta. Se rajoittaa lataustehoa jokaisella tunnilla.

Rajoitteet ajetaan erikseen, ei samanaikaisesti, jotta energiarajan ja tehorajan vaikutukset voidaan erottaa. Testi tulostaa kummankin skenaarion vuosiyhteenvedon ja tarkistaa latausrajan, varaustilan kapasiteetin sekä lataustehon ylärajan.

**Tulkinnan raja:** 400 MWh ja 42,5 MWth ovat koetta varten valittuja oletuksia, eivät Kuopion Energian vahvistamia käyttörajoja. Koe ei vielä mallinna latauksen kellonaikaikkunoita, seisokkeja, lämpötilariippuvaista varaston käytettävyyttä eikä todellista CHP:n käyttöaluetta.

**Tulokset (GitHub Actions -ajo #47102000787, commit `5febaa7`):**

| Latausskenaario | Lataus | Purku | Varaston suurin SOC | Lämpövaje | Vajetunnit |
|---|---:|---:|---:|---:|---:|
| Ei latausta | 0 MWh | 0 MWh | 0 MWh | 644,552 MWh | 51 h |
| Vapaa ylijäämälataus | 1 103,189 MWh | 303,189 MWh | 800 MWh | 341,362 MWh | 19 h |
| Latausenergia enintään 400 MWh | 400 MWh | 303,189 MWh | 275,553 MWh | 341,362 MWh | 19 h |
| Latausteho enintään 42,5 MWth | 1 103,189 MWh | 303,189 MWh | 800 MWh | 341,362 MWh | 19 h |

Kaikissa skenaarioissa suurin yksittäinen tuntivaje oli 24,735 MWth.

**Tulkinta:** 400 MWh:n vuotuinen latausenergiakatto ei tässä vuoden 2024 tapauksessa kasvattanut lämpövajausta verrattuna vapaaseen lataukseen. Se kuitenkin muutti varaston varaustilan huippua ja loppuvarastoa: vapaan latauksen 800 MWh:n huippu-SOC ja loppu-SOC putosivat 275,553 MWh:n huippuun ja 96,811 MWh:n loppu-SOC:iin. 42,5 MWth:n lataustehoraja ei muuttanut vajetta eikä latauksen kokonaisenergiaa, mutta lataus jakautui 45 tuntiin vapaan latauksen 38 tunnin sijasta. Tämä tarkoittaa, että tässä aineistossa latausikkunan ajoittuminen ja riittävä kokonaislataus olivat tehorajaa ratkaisevampia.

Nämä ovat vain vuoden 2024 kysynnän ja mallin oletusten mukaisia tuloksia. Ne eivät todista todellisen varaston latausmahdollisuuksia.

**CI-todennus:** GitHub Actions [#47102000787](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47102000787) onnistui. Mallin 68 testiä ja tieto/FMI-validoinnin 78 testiä läpäisivät; FMI-aineistossa oli 8 784 havaintoa ja 0 puuttuvaa tuntia.


## 10. Varaston latausikkunan ajoituksen herkkyys

**Koodimuutos:** `malli/s1_annual.py` lisää parametrin `storage_charge_allowed_hours_local`. Latausikkuna tulkitaan Kuopion paikallisessa ajassa (`Europe/Helsinki`), joten kesä- ja talviajan siirtymät huomioidaan aikavyöhykesäännöillä. Purkamista ei rajata samalla ikkunalla: varasto voi purkautua aina, kun lämpötase sitä tarvitsee.

**Kokeen rajaus:** Haapaniemen tarjontaraja 300 MWth, lämpökeskusten hypoteettinen saatavuusraja 50 MWth, varaston alkutila 0 MWh, energiaraja 800 MWh ja lataus-/purkutehon nimellisraja 85 MWth. Vain latauksen kellonaikaikkuna vaihtuu. Kaikki ikkunat ovat synteettisiä [A]-oletuksia, eivät Kuopion Energian käyttöaikoja tai todellisia ohjausrajoitteita.

- **Yöikkuna:** lataus sallittu klo 00–06 paikallista aikaa.
- **Päiväikkuna:** lataus sallittu klo 10–16 paikallista aikaa.
- Vertailukohta: aiempi vapaa ylijäämälataus ilman kellonaikarajausta.

**CI:** GitHub Actions [#47103373512](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47103373512), onnistui. Ajo suoritti 68 mallin testiä ja 78 tieto/FMI-validoinnin testiä. FMI-sarjassa oli 8 784 havaintoa ja 0 puuttuvaa tuntia.

| Latausskenaario | Lataus | Purku | Lataustunnit | Vajelämpö | Vajetunnit | Suurin tuntivaje |
|---|---:|---:|---:|---:|---:|---:|
| Vapaa ylijäämälataus | 1 103,189 MWh | 303,189 MWh | 38 h | 341,362 MWh | 19 h | 24,735 MW |
| Yö 00–06 | 859,694 MWh | 59,694 MWh | 15 h | 584,857 MWh | 41 h | 24,735 MW |
| Päivä 10–16 | 887,000 MWh | 87,000 MWh | 21 h | 557,552 MWh | 36 h | 24,735 MW |

Molemmat ikkunaskenaariot saavuttivat mallissa 800 MWh:n suurimman ja lopullisen varaustilan. Tämä ei tarkoita, että latausikkuna olisi ollut riittävä: vuosittainen ladattu energia ja varaston purku ajoittuivat eri tavoin suhteessa lämpövajeisiin. Rajoitetut ikkunat kasvattivat lämpövajeen määrää vapaaseen lataukseen verrattuna:

- Yöikkuna: lämpövaje kasvoi 243,495 MWh ja vajetunteja tuli 22 lisää.
- Päiväikkuna: lämpövaje kasvoi 216,190 MWh ja vajetunteja tuli 17 lisää.

Päiväikkuna toimi tässä aineistossa yöikkunaa paremmin, mutta ero ei ole näyttö minkään todellisen latausstrategian paremmuudesta. Kokeen tulos riippuu valituista keinotekoisista aikaikkunoista, vuoden 2024 lämpötilapohjaisesta kysyntäprofiilista, 50 MWth:n lämpökeskusrajasta ja muista edellä kuvatuista yksinkertaistuksista.

### Johtopäätös ja seuraava falsifiointi

Koe osoittaa, ettei vuosittainen latausenergia tai latauksen nimellisteho yksin kuvaa varaston hyötyä. **Latauksen ajallinen sijoittuminen suhteessa myöhempiin vajetunteihin ratkaisee tässä mallissa olennaisesti.** Seuraava teknisesti perusteltu askel on tarkastella latausmahdollisuutta lähde- ja järjestelmärajoitteiden kautta: Haapaniemen lämpöylijäämän on oltava samanaikaisesti fyysisesti tuotettavissa, siirrettävissä ja varastoon hyväksyttävissä. Nykyinen malli ei vielä todista näistä mitään.


## 11. Lämmönlähteen ylijäämätarjonta ja varaston vastaanottokyky erillisinä rajoitteina

### Kokeen rakenne

Edellinen malli yhdisti käytännössä Haapaniemen käyttämättömän tarjonnan ja varaston latausmahdollisuuden: jos lämpötehoa jäi suoran kysynnän jälkeen, varasto saattoi ottaa sitä vastaan nimellisen lataustehon rajoissa. Tämä oli liian optimistinen yksinkertaistus.

Malliin lisättiin kaksi erillistä parametria:

- `haapaniemi_surplus_available_mwth`: lähdepuolen raja sille, kuinka paljon Haapaniemen suoran lämpökysynnän ylittävää tehoa on kyseisen tunnin aikana tarjolla varastointiin.
- `storage_charge_power_mwth`: varastopuolen raja sille, kuinka paljon lämpövarasto voi ottaa kyseisen tunnin aikana vastaan.

Lähdepuolen raja lisätään suoran kysynnän päälle Haapaniemen kokonaislämpötarjoukseen. Se ei vähennä suoraan kaukolämpöön toimitettavaa lämpöä. Varastopuolen raja vaikuttaa vain latauksen vastaanottotehoon. Molemmat ovat hypoteettisia [A]-parametreja.

Koe ajettiin 8 784 tunnin vuoden 2024 kysyntäsarjalla, Haapaniemen 300 MWth ylärajalla ja lämpökeskusten hypoteettisella 50 MWth saatavuusrajalla. Lähdepuolen ylijäämärajat olivat 0/25/50/85 MWth ja varaston vastaanottotehorajat 25/50/85 MWth.

### Tulokset

Taulukossa esitetään kunkin rajoiteyhdistelmän vuosittainen varastoon lataus, varastosta purku, lämpövaje ja vajetunnit.

| Haapaniemen ylijäämätarjonta | Varaston vastaanottoteho | Lataus | Purku | Lämpövaje | Vajetunnit |
|---:|---:|---:|---:|---:|---:|
| 0 MWth | 25 MWth | 0 MWh | 0 MWh | 644,552 MWh | 51 h |
| 0 MWth | 50 MWth | 0 MWh | 0 MWh | 644,552 MWh | 51 h |
| 0 MWth | 85 MWth | 0 MWh | 0 MWh | 644,552 MWh | 51 h |
| 25 MWth | 25 MWth | 1 098,555 MWh | 298,555 MWh | 345,997 MWh | 19 h |
| 25 MWth | 50 MWth | 1 098,555 MWh | 298,555 MWh | 345,997 MWh | 19 h |
| 25 MWth | 85 MWth | 1 098,555 MWh | 298,555 MWh | 345,997 MWh | 19 h |
| 50 MWth | 25 MWth | 1 098,555 MWh | 298,555 MWh | 345,997 MWh | 19 h |
| 50 MWth | 50 MWth | 1 103,189 MWh | 303,189 MWh | 341,362 MWh | 19 h |
| 50 MWth | 85 MWth | 1 103,189 MWh | 303,189 MWh | 341,362 MWh | 19 h |
| 85 MWth | 25 MWth | 1 098,555 MWh | 298,555 MWh | 345,997 MWh | 19 h |
| 85 MWth | 50 MWth | 1 103,189 MWh | 303,189 MWh | 341,362 MWh | 19 h |
| 85 MWth | 85 MWth | 1 103,189 MWh | 303,189 MWh | 341,362 MWh | 19 h |

Varaston suurin ja vuoden lopun varaustila oli näissä lataavissa skenaarioissa 800 MWh. Lähdepuolen 0 MWth -skenaariossa latausta ei tapahtunut, joten vajaus palasi lataamattoman vertailun 644,552 MWh:iin ja 51 tuntiin.

### Tulkinta

1. **Nollan lähdeylijäämä tekee varaston vastaanottotehosta merkityksettömän.** Vaikka vastaanottoteho nostetaan 25 MWth:sta 85 MWth:iin, varasto ei lataudu ilman tarjolla olevaa ylijäämälämpöä.
2. **25 MWth:n lähdeylijäämäraja on tässä ajossa käytännön pullonkaula.** Varaston vastaanottotehon nostaminen 25:stä 85 MWth:iin ei paranna tulosta.
3. **Kun lähdepuolen raja on 50 MWth, 25 MWth:n varaston vastaanottoraja rajoittaa latausta.** Vastaanottotehon nostaminen 50 MWth:iin parantaa tulosta hieman.
4. **85 MWth:n lähdepuolen raja ei paranna tulosta 50 MWth:n lähdeylijäämään verrattuna.** Tässä vuoden 2024 skenaariossa varaston vastaanotto, 800 MWh:n energiakapasiteetti ja latauksen ajoittuminen rajaavat lopputulosta ennen 50 MWth:n ylijäämärajaa.

Tämä ei osoita, että Haapaniemessä olisi todellisuudessa 25, 50 tai 85 MWth varastoitavaa ylijäämää. Se osoittaa mallin sisäisen mekanismin: lähteen tuotantoylijäämä ja varaston vastaanottokyky ovat eri ehtoja, ja molempien täytyy toteutua samanaikaisesti.

### Testinäyttö

GitHub Actions [#47104972940](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47104972940) onnistui. Ajo testasi commitin `9a1b472cc15394e0980abf4bdb7abe72b7fcfad0`:
- 68 mallin testiä läpäisi.
- 78 tieto/FMI-validoinnin testiä läpäisi.
- FMI-sarjassa oli 8 784 havaintoa eikä puuttuvia tunteja.
- Uusi 4 × 3 matriisi suoritettiin osana koko vuoden integraatiotestiä.

**Rajaus:** kaikki lähdeylijäämä- ja varaston vastaanottotehorajat ovat synteettisiä [A]-oletuksia. Malli ei vielä sisällä Haapaniemen CHP-yksiköiden sähkö-lämpö-käyttöaluetta, yksikkökohtaisia käytettävyys-/seisokkitietoja, käynnistys- ja rampitusrajoja, polttoaineen saatavuutta eikä kaukolämpöverkon hydraulisia siirtorajoja. Kyseessä on TN-025:n oppimisalustan herkkyyskoe, ei toteutuneen käyttötilanteen rekonstruktio.


## 12. Haapaniemen CHP-yksiköiden lämpö–sähkö-kytkentä — ensimmäinen parametrirakenne

### Lähteistä erotetut yksikkötiedot

Haapaniemeä ei käsitellä yhtenä 300 MWth CHP-yksikkönä. Kuopion Energian nykyinen tuotantosivu vahvistaa kahden erillisen voimalaitosyksikön rakenteen. Haapaniemi 2:n vuoden 2016 tietokortti ilmoittaa vastapaineturbiinille 70 MWe ja 200 MWth, polttoainetehoksi 280 MWpa. Kuopion kaupungin SaVE-raportin historiallinen laitoskuvaus ilmoittaa Haapaniemi 3:lle 50 MWe, 100 MWth ja 180 MW polttoainetehoa.

Haapaniemi 2:n 2015 savukaasupesuri/lämmöntalteenotto on erotettava turbiiniin kytketystä lämpötehosta: vanhassa lähdekuvauksessa lisälämmöntalteenoton teho on 50 MW. Siksi mallin H2-rakenne on 200 MWth CHP-lämpö + enintään 50 MWth erillistä talteenottolämpöä, ei 250 MWth:n ja 70 MWe:n yksi jakamaton turbiinipiste.

Lähteet:
- Kuopion Energia, Haapaniemi 2 -tietokortti (2016): https://www.kuopionenergia.fi/wp-content/uploads/2016/10/Haapaniemi-2-tietokortti18102016.pdf
- Kuopion kaupunki, SaVE-loppuraportti (2017): https://www.kuopio.fi/uploads/sites/2/2024/06/save_loppuraportti.pdf
- Kuopion Energia, nykyinen tuotanto- ja laitoskuvaus: https://www.kuopionenergia.fi/yritys/tuotanto-ja-jakelu/voimalaitokset-ja-lampokeskukset/

### Koodiin lisätty rakenne

- `malli/chp_envelope.py` sisältää yksikkökohtaiset, päivättyihin lähdearvoihin perustuvat nimellispisteet.
- `evaluate_nominal_line` laskee nimellispisteen lineaarisen osakuormaskaalauksen. Tämä on eksplisiittinen [A]-skenaarioviiva, ei mitattu käyttöalue eikä todellinen CHP:n toimintakäyrä.
- H2:n savukaasulämmön talteenotto pidetään erillisenä lämpökomponenttina. Se ei kasvata turbiinin sähkötehoa.
- `evaluate_heat_only_bypass` mallintaa turbiinin ohituksen laadullisen toimintatilan. Haapaniemen turbiinin ohituskäytöstä on julkinen kuvaus, mutta tässä käytetyistä lähteistä ei saada yksikkökohtaista lämpötehon ylärajaa eikä polttoainekäyrää. Siksi lämpötehoraja on pakollinen hypoteettinen syöte ja polttoaineenkulutus palautetaan tuntemattomana, ei arvattuna.
- `test_chp_envelope.py` testaa nimellispisteet, erillisen lämmöntalteenoton, osakuormaskaalauksen, ohitustilan ja parametrien rajat.

### Tärkeä ristiriita / rajoitus

Historiallisten yksikkötietojen yhteenlasku tuottaisi H2:n 200 + 50 MWth ja H3:n 100 MWth eli 350 MWth, kun taas Kuopion Energian myöhempi tiedote ilmoittaa Haapaniemen voimalaitoksen kaukolämmön huipputehoksi 300 MW. Näitä lukuja ei saa yhdistää yhdeksi nykyiseksi kapasiteetiksi. Lähteiden vuosiluvut, tehomääritelmät, yksiköiden samanaikaisuus ja laitoksen myöhemmät muutokset eivät ole yhteismitallisesti selvitettyjä.

Siksi uutta CHP-rakennetta ei vielä kytketä S1:n vuotuiseen lämpödispatchiin eikä sillä muuteta aiempia 2024 tuloksia. Seuraava tarvittava aineisto on yksikkökohtainen, ajantasainen käyttöalue: vähimmäiskuorma, sähkötehon ja lämpötehon riippuvuus kuormasta, turbiinin ohitustilan rajat, savukaasupesurin lämpöteho käyttötilanteittain sekä yksiköiden saatavuus. Ilman niitä voidaan tehdä vain nimellispisteisiin perustuvia skenaarioita, ei todellista tuntikohtaista CHP-dispatchia.

Tämä vaihe on siis parametrirakenteen ja lähderajojen toteutus, ei Haapaniemen CHP:n käyttöalueen validointi.


## 13. Haapaniemen lähdetietojen ristiriitojen tarkennus

Lähdehaku osoitti, ettei Haapaniemi 2:lle tai 3:lle ole vielä perusteltua asettaa yhtä kanonista nimellispistettä CHP-skenaariomalliin.

### Haapaniemi 2: ristiriitaiset lähdeversiot

| Lähde | Polttoaineteho | Sähköteho | CHP-kaukolämpö | Erillinen savukaasulämpö |
|---|---:|---:|---:|---:|
| Kuopion Energia, 2016-01 tietokortti | 245 MW | 70 MW | 160 MW | ei ilmoitettu |
| Kuopion Energia, 2016-10 tietokortti | 280 MW | 70 MW | 200 MW | ei ilmoitettu |
| AVI:n ympäristölupapäätös 5.7.2019 | 245 MW | 70 MW taulukossa | 200 MW | 50 MW |

2019 päätöksen samassa teknisessä kuvauksessa mainitaan lisäksi HP1-turbiini, jonka teho on 29 MW vastapainetuotannossa ja noin 34 MW lauhdekäytössä. Tämä ei sovi suoraan saman taulukon HP2:n 70 MW sähköteholukuun. HP1-kattila on päätöksen mukaan poistettu käytöstä, joten turbiinimerkinnän ja yksikkötunnusten suhde vaatii Kuopion Energian teknisen vahvistuksen.

### Haapaniemi 3: polttoainetehon lähde-ero

| Lähde | Polttoaineteho | Sähköteho | Kaukolämpö |
|---|---:|---:|---:|
| Kuopion Energia, 2016 tietokortti | 159 MW | 50 MW | 100 MW |
| Kuopion kaupungin SaVE-raportti | 180 MW | 50 MW | 100 MW |
| AVI:n ympäristölupapäätös 2019 | 159 MW | 50 MW | 100 MW |

Lähteissä käytetään nimitystä polttoaineteho / MWpa. Polttoaineen lämpöarvoperustetta ei ole näissä lähdetiedoissa yksilöity, joten koodin kenttä on nimetty neutraalisti `fuel_input_mw`; sitä ei saa tulkita automaattisesti LHV-arvoksi.

### Mitä 300 MW:n laitoshuipputeho tarkoittaa?

Kuopion Energia ilmoittaa 2025 ja 2026 julkaisuissaan Haapaniemen voimalaitoksen nykyiseksi kaukolämmön huipputehoksi 300 MW. Vuoden 2019 AVI-taulukon komponenttilukujen summa olisi kuitenkin 200 MW CHP-lämpöä + 50 MW savukaasulämmön talteenottoa + 100 MW HP3-lämpöä = 350 MW. Näistä lähteistä ei voi päätellä, mikä komponentti tai käyttötilanne rajoittaa 300 MW:n laitoshuipun. 300 MW on siksi toistaiseksi erillinen operaattorin ilmoittama laitosraja, ei yksikkökohtaisten tehojen summasta johdettu arvo.

### Malliin tehty korjaus

- CHP-lähdearvot on nyt tallennettu erillisinä päivättyinä lähdevariantteina.
- H2:n 2016 tammikuun ja lokakuun tiedot eivät ylikirjoita toisiaan.
- H3:n 159 MW ja 180 MW polttoainetehot säilytetään eri lähdevariantteina.
- AVI:n 2019 HP2-tiedot säilytetään erillisenä raaka-evidenssinä, ei sovitettuna nimellispisteenä.
- Aiempi lineaarinen skenaarioviiva on edelleen vain yhden valitun lähdevariantin [A]-skaalaus. Sitä ei saa käyttää Haapaniemen validoituna käyttöalueena.
- Uutta lähdetietoa ei vielä kytketä S1:n vuotuiseen dispatchiin.

Lähteet:
- Kuopion Energia, HP2 tammikuu 2016: https://www.kuopionenergia.fi/wp-content/uploads/2016/01/Haapaniemi-2.pdf
- Kuopion Energia, HP2 lokakuu 2016: https://www.kuopionenergia.fi/wp-content/uploads/2016/10/Haapaniemi-2-tietokortti18102016.pdf
- Kuopion Energia, HP3 tietokortti: https://www.kuopionenergia.fi/wp-content/uploads/2016/01/Haapaniemi-3-tietokortti-003.pdf
- AVI päätös 39/2019, 5.7.2019: https://ylupa.avi.fi/api/v1/documents/attachment/6178458
- Kuopion kaupungin SaVE-raportti: https://www.kuopio.fi/uploads/sites/2/2024/06/save_loppuraportti.pdf
- Kuopion Energia, 60 MW sähkökattila ja 300 MW Haapaniemen huipputeho, 10.6.2026: https://www.kuopionenergia.fi/ajankohtaista/sahkokattila-monipuolistaa-kaukolammon-tuotantoa-joustavuus-lisaantyy-polttoaineiden-kaytto-vahenee/


### Käyttöaika-arviot ympäristölupapäätöksessä

AVI:n vuoden 2019 päätöksen tekninen taulukko antaa HP2:lle arvioiduksi vuotuiseksi käyttöajaksi 7 500 h/a ja HP3:lle 2 500–3 000 h/a. Päätöksen tekstissä HP2:n kuvataan olevan toiminnassa noin 10 kuukautta vuodessa. Nämä ovat lähteen käyttöaika-arvioita, eivät tuntikohtaisia vuoden 2024 toteumatietoja. Ne kuitenkin estävät käsittelemästä HP2:ta ja HP3:a automaattisesti yhtä aikaa täydellä teholla koko vuoden ajan. Lähde ei kerro, miten HP3:n käyttöajat jakautuvat vuoden sisällä eikä sitä, ovatko nämä tunnit päällekkäisiä HP2:n käyttöjaksojen kanssa.
