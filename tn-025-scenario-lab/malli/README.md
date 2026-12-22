# S1-tuntitasemalli (v0.2)

**Rakentaja:** Kimi K3.1 Pro, kaksi kierrosta ogas3:n katselmointi-workflown kautta.
**Liaison ja tarkistus:** Claude-istunto. Koodi on Kimin raakatulos sellaisenaan.

- Pyynnöt, raakavastaukset ja käsittelyt: ogas3 `katselmoinnit/tn025-s1-malli-*` (PR #123).
- Vertailumallin testit: `python3 -m unittest test_s1_tase`.
- Vertailumallin ajo: `python3 s1_tase.py sarja.csv --skenaario S0|S1a|S1b|S1c [--saarto]`.
  CSV: `aika_utc, lampotila_c, hinta_eur_mwh`, tunti- tai 15 min resoluutio, koko vuosi.

## Modulaarinen toteutus (TN-025 Modular Core)

S1 v0.2:n tiedostot ja tulokset säilytetään vertailupohjana. Modulaariset toteutukset ovat erillisiä, eikä vanhaa monoliittia korvata hiljaisesti.

### Moduulien vastuut

| Moduuli | Tehtävä |
|---|---|
| `demand/temperature_demand.py` | Ulkolämpötilasta kalibroidut Kuopion kaukolämpö- ja sähkökuorman tuntiprofiilit |
| `heat/dispatch.py` | Lämpölähteiden prioriteettiperusteinen dispatch |
| `heat_balance/balance.py` | Lämpötase, varaston lataus/purkaus ja lähdekohtainen sähkönkulutus |
| `s1_hourly.py` | Kysyntäpisteen, Kuopion tuotantorekisterin skenaariotarjousten ja lämpötaseen yhdistävä yhden tunnin sovitin |

### Ensimmäinen rekisteri-integraatio

- `s1_hourly.py` sisältää eksplisiittisen nimellistehojen ylärajaskenaarion: Haapaniemi 300 MW ja lämpökeskusten 362,1 MW.
- Lämpökeskusten summa ei ole tuntikohtainen käytettävyys. Haapaniemen 300 MW on laitosalueen ilmoitettu huipputeho, ei CHP-yksikön dispatch-raja.
- Pitkälahden uusi biokaasukattila ja Haapaniemen sähkökattila ovat integraation perustilassa pois käytöstä, koska niiden toteutunutta käyttöönottoa/tuntikäytettävyyttä ei ole tässä rekisterissä vahvistettu.
- Lämpövarasto käyttää ilmoitettuja 800 MWh / 85 MW rajoja. Alkutila annetaan aina eksplisiittisesti. Nollan seisontahäviö on yhden tunnin demonstraation oletus, ei fyysinen väite.
- Yhden keskusverkon tuntitase ei sisällä hydraulisia siirtorajoja eikä paikallisverkkoja.

### Testaus

- `python3 -m unittest discover -v` suorittaa kaikki moduulitestit.
- `test_s1_hourly_integration.py` käyttää repossa olevaa Kuopion Savilahden FMI:n vuoden 2024 tuntisarjaa, kalibroi kysyntäprofiilin koko vuodelle ja laskee suurimman mallinnetun kysyntätunnin taseen.
- Integraatiotesti tulostaa tunnin ajan, lämpötilan, mallinnetun kysynnän, lähteittäin toimitetun lämmön ja varaston tilan.
- Tulos on mallinnettu tuntitase nimellistehojen ylärajaskenaariossa, ei mitattu kulutus eikä todellisen käytettävyyden osoitus.

Testin läpäisy osoittaa laskennan sisäisen taseyhtälön ja moduulien rajapintaintegraation. Se ei vahvista kaikkien tuotantoyksiköiden samanaikaista käytettävyyttä eikä mallin ennustetarkkuutta.


### Koko vuoden tuntiajo (Kuopio 2024)

- `s1_annual.py` ajaa koko DemandPoint-sarjan tunti kerrallaan ja siirtää lämpövaraston sulkeutuvan varaustilan seuraavan tunnin alkutilaksi.
- `test_s1_annual_integration.py` ajaa 8 784 FMI-tuntia perustaseessa, idealisoidussa ylijäämälatauksessa sekä erillisissä Haapaniemen, lämpökeskusten ja varaston latausrajoitteiden herkkyyksissä.
- Perustaseessa varaston alkutila on 0 MWh eikä varastoa ladata. Ylijäämäskenaarion latausmahdollisuus on oletus, ei operaattorin ajotavan kuvaus.
- Kaikki nimellistehot ovat ylärajaskenaarioita, eivät vahvistettuja tuntikäytettävyyksiä.
- Seisontahäviö on asetettu nollaksi vain laskennan yksinkertaistamiseksi. Varaston 800 MWh ja 85 MW arvot ovat toissijaisesta lähteestä.
- Testitulokset raportoidaan tiedostossa `../S1-koko-vuoden-ajo-2024.md`. Tulokset ovat mallinnettuja, eivät mitattua tuotantoa tai käyttövarmuustodiste.


### Haapaniemen tehon herkkyys

- `run_annual_s1(..., haapaniemi_offer_mwth=...)` sallii skenaariokohtaisen Haapaniemen tarjontarajan ilman tuotantorekisterin nimellisarvon muuttamista.
- Parametrin oletusarvo `None` säilyttää rekisterin 300 MW:n ylärajaskenaarion. Herkkyysparametrin arvot kirjataan mallissa luokkaan A: ne ovat hypoteettisia, eivät mitattuja käytettävyysarvoja.
- Koko vuoden integraatiotesti ajaa 250, 200 ja 150 MWth herkkyydet samalla 8 784 tunnin FMI-kysyntäsarjalla. Näissä ajoissa varaston lataus on pois päältä.
- Tulokset ja rajoitukset: `../S1-koko-vuoden-ajo-2024.md`, luku 7.


### Lämpökeskusten samanaikaisen käytettävyyden herkkyys

- `run_annual_s1(..., heat_centres_offer_mwth=...)` rajoittaa lämpökeskusten aggregoitua tarjontaa skenaariokohtaisesti muuttamatta lähderekisterin nimellisarvoa.
- Integraatiotesti ajaa 100, 75 ja 50 MWth skenaariot Haapaniemen 300 MWth ylärajan kanssa. Ylijäämälataus varastoon on kytketty päälle ja SOC siirtyy tuntien välillä.
- Rajat ovat hypoteettisia samanaikaisen käytettävyyden oletuksia, eivät yksikkökohtaisia saatavuusarvoja.
- Tulokset ja rajoitukset: `../S1-koko-vuoden-ajo-2024.md`, luku 8.


### Varaston latausrajoitteiden herkkyys

- `run_annual_s1(..., storage_charge_energy_limit_mwhth=...)` rajoittaa vuoden aikana varastoon syötettävän kokonaisenergian kumulatiivista määrää. Raja koskee latausenergiaa, ei varaston varaustilan kapasiteettia.
- `run_annual_s1(..., storage_charge_power_mwth=...)` rajoittaa latauksen hetkellistä enimmäistehoa.
- Integraatiotesti ajaa molemmat rajoitteet erikseen 50 MWth:n lämpökeskusten saatavuusskenaariossa.
- 400 MWh:n latausenergiabudjetti ja 42,5 MWth:n tehoraja ovat hypoteettisia [A]-rajoitteita, eivät operaattorin käyttöarvoja.
- Rajoitteet eivät kuvaa tuntikohtaista latausikkunaa tai todellista lämpövaraston ohjausta. Tulokset ja rajoitukset: `../S1-koko-vuoden-ajo-2024.md`, luku 9.


### Latausikkunan ajoituksen herkkyys

- `run_annual_s1(..., storage_charge_allowed_hours_local=...)` rajoittaa varaston lataamisen sallittuihin paikallisen kellon tunteihin. Aikavyöhyke on `Europe/Helsinki`, joten kesä- ja talviajan vaihtelut käsitellään aikavyöhykkeen sääntöjen mukaan.
- Integraatiotesti vertaa kahta synteettistä [A]-profiilia 50 MWth:n lämpökeskusten saatavuusskenaariossa: lataus sallitaan klo 00–06 tai klo 10–16 paikallista aikaa.
- Kellonaikaikkunat ovat tarkoituksellisesti keinotekoisia falsifiointiskenaarioita. Ne eivät ole Kuopion Energian todellisia käyttöaikoja, sähkön hintaperusteisia ohjausikkunoita tai teknisiä rajoitteita.
- Testi tarkistaa latauksen rajoittumisen sallittuihin tuntimääriin, varaston kapasiteetin ja lataustehon. Tulkinnassa verrataan erityisesti latausenergiaa, purkua, lämpövajeen energiaa ja vajetunteja.
- Tulokset ja tulkinnan rajat: `../S1-koko-vuoden-ajo-2024.md`, luku 10. CI-ajo #47103373512 onnistui (68 mallin testiä, 78 tieto/FMI-testiä).


### Lämmönlähteen ylijäämätarjonta vs. varaston vastaanottokyky

- `run_annual_s1(..., haapaniemi_surplus_available_mwth=...)` rajaa Haapaniemen suoran lämpökysynnän ylittävän, varastointiin tarjolla olevan lämpöylijäämän määrää. Raja on lähdepuolen hypoteettinen [A]-oletus; se ei muuta suoran lämmöntoimituksen prioriteettia.
- `run_annual_s1(..., storage_charge_power_mwth=...)` rajaa erikseen varaston vastaanottaman lataustehon. Se on varastopuolen hypoteettinen [A]-oletus.
- Integraatiotesti ajaa 4 × 3 herkkyysmatriisin: lähdepuolen ylijäämärajat 0/25/50/85 MWth ja varaston vastaanottotehorajat 25/50/85 MWth. Lämpökeskusten saatavuus pidetään samassa 50 MWth:n hypoteettisessa skenaariossa.
- Rajat ovat keinotekoisia falsifiointiparametreja, eivät mitattuja Haapaniemen tuotantoylijäämiä tai varaston todellisia latausrajoja.
- Tulokset ja tulkinnan rajat: `../S1-koko-vuoden-ajo-2024.md`, luku 11. CI-ajo [#47104972940](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47104972940) onnistui (68 mallin testiä, 78 tieto/FMI-testiä). 0 MWth lähdeylijäämällä lataus jäi nollaan; 25 MWth lähderaja teki varaston 25–85 MWth vastaanottotehosta tuloksen kannalta sitomattoman; 50 MWth lähderajalla vastaanottotehon nosto 25:stä 50 MWth:iin paransi tulosta hieman.


### Haapaniemen CHP:n lämpö–sähkö-kytkennän alustava rakenne

- `chp_envelope.py` erottaa Haapaniemi 2:n ja 3:n päivätyt nimellispisteet.
- Haapaniemi 2:n 200 MWth / 70 MWe vastapaineturbiinin piste erotetaan 50 MWth savukaasulämmön talteenotosta.
- Lineaarinen osakuormaskaalaus on vain [A]-skenaarioviiva, ei mitattu CHP-käyttöalue.
- Turbiinin ohitustila on mallinnettu vain sähkötehon nollana ja erikseen annetun hypoteettisen lämpötehorajan puitteissa. Polttoainekäyrää ei keksitä.
- Yksikkökohtaisia arvoja ei summata nykyiseksi Haapaniemen kapasiteetiksi: historiallisten nimellispisteiden summa ei täsmää myöhempään 300 MWth laitosalueen huipputehoilmoitukseen.
- CHP-rakenne ei vielä vaikuta vuotuiseen S1-dispatchiin. Ajantasainen käyttöalue, minimikuorma, turbiinin ohitusraja ja yksikkökohtainen saatavuus puuttuvat.
- Lähde- ja mallirajat on kirjattu raportin lukuun 12.


### CHP-lähdevariantit ja epävarmuus

Haapaniemi 2:n julkaistut arvot eroavat lähteittäin: tammikuun 2016 kortti 245 MW polttoaineteho / 70 MW sähkö / 160 MW lämpö; lokakuun 2016 kortti 280 / 70 / 200; AVI:n 2019 päätöksen taulukko 245 / 70 / 200 + 50 MW savukaasulämpö. Samassa 2019 päätöksessä kuvataan HP1-turbiinille 29 MW vastapaineteho ja 34 MW lauhdeteho. Tämä ristiriita vaatii operaattorin teknisen vahvistuksen.

Haapaniemi 3:n polttoaineteho on 159 MW Kuopion Energian tietokortissa ja AVI:n 2019 päätöksessä, mutta 180 MW SaVE-raportissa. Nämä säilytetään eri lähdevariantteina.

Koodin `fuel_input_mw` ei oleta lähteissä yksilöimätöntä LHV-perustetta. Operaattorin ilmoittama Haapaniemen 300 MWth laitoshuippu pidetään erillään yksikkökohtaisten komponenttien summasta. Katso raportin luku 13.

AVI:n vuoden 2019 päätöksen käyttöaika-arviot: HP2 7 500 h/a, HP3 2 500–3 000 h/a. Nämä eivät ole vuoden 2024 tuntikohtaisia toteumia eivätkä osoita yksiköiden samanaikaista käytettävyyttä.

## Suuren lämpövaraston vuosiajo `s1_annual_buffer.py` (22.12.2026)

Laajennettu kopio `s1_annual.run_annual_s1`:stä. Alkuperäistä ei muuteta, koska koemanifestit lukitsevat sen
(git blob). Oletusparametreilla tulokset ovat samat (testi `test_s1_annual_buffer.Equivalence`, vuosi 2024).
Taustalla OGAS3 `katselmoinnit/tn025-malli-kasittely-2026-12-22.md`.

Lisäykset:

- `opening_storage_mwhth`: alkutila skenaarioparametrina (oletus 0).
- `smr_offer_mwth`: tasaisesti ajava lämpö-SMR ensimmäisenä tuotantojärjestyksessä; ylijäämä lataa varastoa
  (`charge_from_smr`), loput raportoidaan hylättynä SMR-lämpönä.
- `displace_heat_centres_from_storage` ja `storage_reserve_mwhth`: varasto purkaa myös korvatakseen
  lämpökeskusten tuotannon, mutta vain reserviin asti. Todellinen vaje saa käyttää koko varaston.
- Vuositase: Haapaniemen lataus ja kokonaislämpö (suora + lataus), hylky, varaston häviö, alku- ja minimitila,
  syrjäytetty lämpö ja taseen jäännös (`annual_balance_residual_mwhth`).
- CHP-sähkö: Haapaniemen kokonaislämpö × `chp_power_to_heat` (oletus 2024: 195,7 GWh / 985 GWh ≈ 0,199).

Hintaohjaus (lisätty 22.12.2026, `electricity_price_eur_mwh`): kalliilla tunneilla Haapaniemen CHP lataa ylijäämänsä
varastoon (enemmän CHP-sähköä), halvoilla tunneilla CHP:tä vähennetään reserviin asti ja sähkökattila
(`electric_boiler_mwth`) lataa. Kynnykset annetaan tai lasketaan edellisten 168 tunnin hinnoista (70./30. persentiili,
ei ennakointia). `haapaniemi_displaced_mwhth` on halpojen tuntien CHP-vähennys; korvaajana on varasto tai, jos
sähkökattila on päällä, kattila suoraan. Raportissa myös CHP:n keskiteho kalleimman hintadesiilin tunneilla.
Kausitavoite (`seasonal_target`, 22.12.2026): kalenteriin sidottu täyttötavoite, ei ennuste. Tavoite nousee
lineaarisesti 1.9. nollasta täyteen 1.12. ja pysyy täytenä vuodenvaihteeseen, koska pakkasjaksot alkavat yleensä
silloin. Tavoitteen alla CHP lataa kaikilla paitsi halvoilla tunneilla, eikä varastoa käytetä kustannusperusteiseen
syrjäytykseen tavoitteen alle; todellinen vaje saa aina käyttää varaston.
Haapaniemen polttoaine: turpeen suunnitelmallinen käyttö päättyi kevään 2026 jälkeen, ja turve jää varapolttoaineeksi;
vuonna 2025 turpeen osuus oli noin 11 % (Kuopion Energia, Energian alkuperä -sivu ja vastuullisuusraportti 2025;
EUTL-päästöt 2025 noin 48 kt CO2 selittyvät tällä). Mallin polttoaine on siksi pelkkä metsähake.
Polttoaine (`chp_fuel_eur_mwh`, oletus ajoskriptissä metsähake 2024 36,2 €/MWh; kokonaishyötysuhde 0,9 [H]): kalliin
tunnin CHP-lataus sallitaan vain, jos r·hinta + V ≥ polttoaine·(1+r)/η. V on varastoidun lämmön arvo: 0, jos SMR-lämpöä
on hukattu edellisen viikon aikana, muuten CHP-lämmön nettokustannus viikon mediaanihinnalla.
Kevättyhjennys (`spring_drain_month`, ajoskriptissä toukokuu SMR-tapauksissa): kalliin tunnin CHP-latauksen katto laskee
1.2. alkaen reserviin ja pysyy siinä syksyn täyttöön asti, jotta kesän SMR-lämmölle jää tilaa.
Kokosarjan ajo: `run_buffer_2024.py`; alkutila on tasapainotila (vuosi alkaa siitä, mihin se päättyy), ja
vuodenvaihteen täyttöaste raportoidaan.

Rajoitukset, jotka pysyvät: ohjaus on kausaalinen sääntö eikä optimointi, ja CHP-sähkö on vakiosuhde ilman
osakuormaa tai menoveden lämpötilaa. Kausivarastolle raportoidaan aina alku- ja lopputila; loppuun jäävä energia
ei ole varaston hyöty.

### Säädöstermit (22.12.2026)

`run_annual_s1_buffer(..., electric_boiler_adder_eur_mwh=...)` lisää sähkökattilan sähköön veron ja verkon energiamaksun (luku tai sarja). Termi on vain kustannuslaskentaa: ajojärjestys seuraa edelleen spot-hinnan persentiilejä. Tulos on kentässä `electric_boiler_adder_cost_eur`; `electric_boiler_cost_eur` pysyy pelkkänä spot-kustannuksena.

`run_buffer_2024.py --saantely` laskee termin `parametrit/saantely.py`:llä (vero päivän mukaan, jakeluverkon maksu Savon Voiman 110 kV -hinnastosta) ja kirjaa säädöstilan tulokseen. `--luokka-i` ja `--nollaluokitus-pois` ovat herkkyyskytkimiä. Ilman `--saantely`-valintaa ajo on sama kuin kokosarjassa 51022859045; tulokseen tulee vain uusi nollakenttä `electric_boiler_adder_cost_eur`, joten tiedoston SHA256 toistuu vain commitista af74b47.

### Sähkökattilan ohjaus (22.12.2026)

`electric_boiler_rule="cost"` ajaa sähkökattilan ensimmäisenä aina, kun spot + `electric_boiler_adder_eur_mwh` on pienempi kuin CHP-lämmön rajakustannus `chp_fuel_eur_mwh × (1 + r) / η − r × spot`. Vaatii polttoaineen hinnan. Oletus `"percentile"` säilyttää aiemman toiminnan (kattila 168 h:n liukuvan 30 %:n persentiilin halvoilla tunneilla). FlexTool-vertailussa kustannussääntö kuroi noin puolet optimin erosta (`experiments/S1-buffer-size-cost-rule-2024.md`). `run_buffer_size_2024.py --eb-rule cost`.
