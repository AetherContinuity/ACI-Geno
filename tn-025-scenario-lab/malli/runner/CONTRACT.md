# Tuntitaseen koordinaattori — rajapinta v0.2 (TN-025 vaihtoehtojen vertailun laajennus)

**Rakentaja:** ChatGPT
**Arkkitehti:** Claude
**Tarkastaja:** Kimi (ogas3:n katselmointi-workflow; testiajon tuloste liitetään pyyntöön)
**Riippuvuudet:** `core`, `demand`, `heat`, `fuel` ja Pythonin standardikirjasto
**Lähdevertailu:** S1 v0.2, `malli/s1_tase.py` `aja_tunti` ja `aja`; INTERFACE-CONTRACT.md §6–7

## 1. Tehtävä ja rajaus

Koordinaattori ajaa yhden aikavälin INTERFACE-CONTRACT §6:n järjestyksessä ja kokoaa `HourResult`in.
Sarja-ajo toistaa tämän aikaväleittäin ja kuljettaa polttoainevaraston tilan eteenpäin.

Koordinaattori ei:
- laske kysyntää itse (kutsuu `demand.calculate_demand`);
- valitse lämmön toimitusta itse (kutsuu `heat.dispatch_heat`);
- päivitä varastoa itse (kutsuu `fuel.step_storage`);
- iteroi lämpö- ja sähködispatchia: v0.1:ssä lämpö ratkaistaan ensin, sähkö kirjataan seurauksena;
- rajoita tuontia: tuonti ja vienti tasaavat sähkötaseen, `unserved_mw` = 0 [A, v0.1];
- tee skenaariokohtaisia haaroja koodiin. Skenaario on dataa (§2).

## 2. Skenaariokonfiguraatio

Toteutuspolku: `malli/runner/config.py`.

```python
@dataclass(frozen=True)
class HeatSourceSpec:
    name: str
    capacity_mwth: float
    provenance: Provenance
    enabled: bool = True
    price_max_eur_mwh: Optional[float] = None    # tarjolla vain, kun hinta <= raja
    electricity_mw_per_mwth: float = 0.0         # lämpöpumppu 1/COP, sähkökattila 1.0 [A]
    coupled_electricity_mw_per_mwth: float = 0.0 # CHP 0.199 [A]
    linked_load_mw: float = 0.0                  # sähkökuorma aina, kun lähde on tarjolla,
                                                 # toimituksesta riippumatta (Volaghy-elektrolyysi)

@dataclass(frozen=True)
class GasEngineSpec:            # VE2
    name: str
    electricity_mw: float
    fuel_mw_lhv: float
    price_min_eur_mwh: float    # käy, kun hinta >= raja
    fuel_name: str
    provenance: Provenance
    enabled: bool = True

@dataclass(frozen=True)
class LoadSpec:                 # esim. Mustakorven datakeskus
    name: str
    electricity_mw: float
    provenance: Provenance

@dataclass(frozen=True)
class ScenarioConfig:
    name: str
    heat_sources: tuple[HeatSourceSpec, ...]     # järjestys = dispatch-prioriteetti
    gas_engines: tuple[GasEngineSpec, ...]
    loads: tuple[LoadSpec, ...]
    storages: tuple[StorageConfig, ...]          # fuel.StorageConfig
    initial_storage_mwh_lhv: Mapping[str, float]  # fuel_name -> alkuvarasto
```

Tarjouksen muodostus (`HeatOffer`): `available_mwth` = `capacity_mwth`, jos `enabled` ja
(`price_max_eur_mwh is None` tai hinta ≤ raja), muuten 0. `coupled_electricity_mw` =
`coupled_electricity_mw_per_mwth × available_mwth`. `fuel_mw_lhv` = 0 v0.1:ssä (CHP:n polttoainetta
ei seurata) [?]. Prioriteetti = `heat_sources`-järjestys.

Funktio `s1_v02_scenario(name: str) -> ScenarioConfig` rakentaa S0, S1a, S1b ja S1c v0.2:n
`Parametrit`-oletuksista ja `tee_skenaario`-säännöistä. Arvot ja provenienssiluokat v0.2:n
docstringin mukaan. Volaghy: `capacity_mwth` = 640 000 / 8 760 MWth, `linked_load_mw` 250,
`price_max` 100. Datakeskus: `electricity_mw_per_mwth` = 1 / `dc_cop`. Ei uusia arvoja.

## 3. Rajapinta

Toteutuspolku: `malli/runner/hour.py`. Testit: `malli/runner/test_runner.py`.

```python
def run_hour(inp: HourlyInput, demand: DemandPoint, scenario: ScenarioConfig,
             storage_opening_mwh_lhv: Mapping[str, float],
             fuel_step=fuel.step_storage) -> HourOutcome

@dataclass(frozen=True)
class HourOutcome:
    result: HourResult                           # core.types.HourResult
    storage_closing_mwh_lhv: Mapping[str, float]
    depleted_offset_h: Mapping[str, float]       # vain tässä aikavälissä tyhjenneet

def run_series(inputs: Sequence[HourlyInput], calibration: DemandCalibration,
               scenario: ScenarioConfig) -> SeriesResult

@dataclass(frozen=True)
class SeriesResult:
    hours: tuple[HourResult, ...]
    first_depletion_utc: Mapping[str, Optional[datetime]]
    closing_storage_mwh_lhv: Mapping[str, float]
```

`fuel_step` on injektoitava, jotta koordinaattorin testit voi ajaa ennen kuin `fuel`-moduuli on yhdistetty.
Testidouble saa olla vain testitiedostossa, ja sen pitää noudattaa `fuel/CONTRACT.md`:tä. Tuotantopolku
käyttää aina `fuel.step_storage`a.

## 4. Yhden aikavälin laskenta

1. `Demand(electricity_mw = demand.electricity_demand_mw, heat_mwth = demand.heat_demand_mwth)`.
   `demand.step` on oltava sama kuin `inp.step`, muuten virhe.
2. Hinta: jos jokin käytössä oleva spec on hintasidonnainen ja `inp.electricity_price_eur_mwh` on `None`
   tai ei-äärellinen → `ValueError`. Puuttuva hinta ei ole nolla.
3. Tarjoukset §2:n mukaan → `dispatch_heat(heat_mwth, offers, priority, duration_h)`.
4. Lähdekohtainen sähkö: `delivered × electricity_mw_per_mwth` jokaiselle lähteelle.
   Summa tarkistetaan `HeatDispatch.heat_pump_electricity_mw`:tä vasten (1e-9); ero → virhe.
5. CHP-sähkö: `heat.chp_coupled(offer, delivered)` jokaiselle lähteelle, jolla `coupled_electricity_mw > 0`.
6. Kaasumoottorit: jos `enabled` ja hinta ≥ raja, pyyntö = `fuel_mw_lhv`, muuten 0.
   `fuel_step(opening, pyyntö, storage, duration_h)`; sähkö = `electricity_mw × served_fraction`.
   Kaksi moottoria samasta varastosta: virhe v0.1:ssä.
7. `PowerLedger`:
   - `generation_mw`: CHP-lähteet ja kaasumoottorit nimillään;
   - `demand_mw`: `"kuopio_peruskuorma"`, jokainen `LoadSpec`, jokaisen lähteen `linked_load_mw`
     (kun lähde tarjolla) ja jokaisen lähteen §4.4-sähkö nimellä `"<lähde>_sahko"`, kun > 0;
   - netto = tuotanto − kysyntä; `exports_mw` = max(0, netto), `imports_mw` = max(0, −netto), `unserved_mw` = 0.
8. `HourResult`: `fuel` = varastojen `FuelState`it, `co2_t` = {} v0.1:ssä, `diagnostics` = tyhjenemiset
   muodossa `"depleted:<fuel_name>:<offset_h>"`.

Tasejäännökset (INTERFACE-CONTRACT §7) tarkistetaan jokaisessa aikavälissä; ylitys (1e-6) → virhe, ei pyöristystä.

## 5. Testitapaukset (käsin lasketut)

Yhteinen testiskenaario R: järjestys pitkalahti 3,5 MWth; datakeskus-lämpöpumppu 30 MWth, COP 3;
sähkökattila 60 MWth, hinta ≤ 20, sähkö 1,0/MWth; CHP 250 MWth, 0,199; varakattilat 362,1 MWth.
Kuorma Mustakorpi 500 MW. VE2 200 MW / 490 MW_LHV, hinta ≥ 100, LNG-varasto 25 020 MWh, nopeus 490.

| Testi | Syöte | Odotus |
|---|---|---|
| R-01 | lämpö 100, peruskuorma 50, hinta 10 | lämpö pitkalahti 3,5 / HP 30 / kattila 60 / CHP 6,5; HP-sähkö 10, kattila 60, CHP-sähkö 1,2935; kysyntä 620; tuonti 618,7065; vienti 0; VE2 0; LNG 25 020 |
| R-02 | lämpö 20, hinta 50 | pitkalahti 3,5, HP 16,5, HP hylätty 13,5, HP-sähkö 5,5, kattila 0, CHP 0 |
| R-03 | saarto (nopeus 0), LNG alku 600, hinta 150, lämpö 0, perus 100, ei Mustakorpea, 3 aikaväliä | t1: VE2 200, LNG 110. t2: VE2 200 × 110/490 = 44,8979591837, LNG 0, tyhjeneminen t2 + 0,2244897959 h. t3: VE2 0 |
| R-04 | hintasidonnainen spec, hinta `None` | `ValueError` |
| R-05 | R-01 kestolla 0,25 h | tehot samat kuin R-01; polttoaine-energiat × 0,25 |
| R-06 | synteettinen vuosi (8 760 h, siniprofiili kuten `demand/test_demand.py`), S1a | jokaisen tunnin lämpö-, sähkö- ja polttoainejäännös < 1e-6 |
| R-07 | R-06 kahdesti | identtiset tulokset |
| R-08 | `demand.step` ≠ `inp.step` | `ValueError` |

S1 v0.2 -vertailu ei ole rakentajan testi. Arkkitehti kirjoittaa sen (`malli/test_v02_vertailu.py`), kun
`fuel` ja `runner` on yhdistetty. Odotus: lämpötoimitus, vaje, CHP- ja VE2-sähkö sekä LNG tunneittain
samat kuin v0.2; lämpöpumpun sähkö ≤ v0.2 (ero = v0.2:n hylätyn lämmön virhe).


---

## 6. TN-025 v0.3:n mukainen normatiivinen laajennus

**Tila:** rajapintasopimus; ei vielä toteutettu eikä validoitu.  
**Tarkoitus:** mahdollistaa §5:n vaihtoehtojen vertailu saman toimitusvelvoitteen alla.  
**Periaate:** nykyinen S1-lämpömalli ja sen rajapinnat säilyvät. Laajennus lisää sähkö-, polttoaine-, käyttövarmuus- ja kustannusrajat niiden ympärille. Tämä sopimus ei muuta historiallista vuoden 2024 baselinea.

Tämän luvun vaatimukset ovat ensisijaisia ristiriitatilanteissa suhteessa v0.1:n seuraaviin oletuksiin:
- §1:n rajoittamaton tuonti/vienti ja aina nollaksi asetettu toimitusvaje;
- §2:n nimellistehon käsittely suoraan käytettävissä olevana tarjontana;
- §4.6:n polttoaineen pyyntö ilman tuotantoyksikön käytettävyyden ja polttoainerajan yhteistä optimointia;
- §4.7:n tuonnin ja viennin automaattinen tasaus.

Edellä mainitut säilyvät vain vanhan v0.1-testin historiallisina oletuksina. Niitä ei saa käyttää TN-025:n toimitusvarmuus- tai vaihtoehtokustannustuloksina.

### 6.1 Vertailun yhteinen toimitusvelvoite

Uusi vertailukerros käsittelee toimitusvelvoitetta erillisenä syötteenä, ei vaihtoehdon ominaisuutena.

Vähimmäiskäsitteet:
- tarkastelujakso ja aikavälin kesto;
- sähkökuorman toimituspiste ja vaadittu teho (MW);
- lämpökuorman toimituspiste ja vaadittu teho (MWth), jos lämpö kuuluu velvoitteeseen;
- sallittu keskeytys tai toimitusvaje, jos sellainen määritellään;
- vaadittu kesto ja tarkasteltavat sää-/käyttövuodet;
- verkon tila: verkkokytketty tai saarekeajo;
- polttoaineen toimitusehdot ja mahdolliset saarron/katkon skenaariot.

Vertailtavien vaihtoehtojen on saatava sama velvoite, sama aikajana, sama kysyntä ja samat ulkoiset olosuhteet. Vaihtoehto ei saa saada helpompaa kuormaa, lyhyempää kestoa tai suotuisampaa säävuotta kuin toinen.

### 6.2 Aikajana, yksiköt ja puuttuva tieto

- Sisäinen aikaleima on UTC-aikavälin alku; jokaisella rivillä on myös aikavälin loppu tai yksiselitteinen kesto.
- Paikallinen aika Europe/Helsinki on esitystieto. Kesä-/talviajan toistuva tai puuttuva tunti ei saa muuttaa aikavälien määrää eikä aiheuttaa kaksoislaskentaa.
- Teho ja energia erotetaan: MW ≠ MWh, MWth ≠ MWhth.
- Polttoaine-energia ilmoitetaan eksplisiittisesti LHV- tai HHV-perusteella. Muunnosta ei saa tehdä ilman ilmoitettua perustetta.
- Puuttuva havainto, nolla-arvo ja mallinnettu arvio ovat eri tiloja.
- Puuttuvaa tietoa ei saa muuttaa nollaksi, interpoloida tai ekstrapoloida ilman aineistokohtaista, dokumentoitua sääntöä. Täydennys säilyttää alkuperäisen arvon, menetelmän ja epävarmuuden jäljitettävissä.
- Jokaisella syötteellä on lähde, aineistotunniste tai tiedostopolku, aikajakso, resoluutio, yksikkö, provenienssiluokka ja validointitila.

Vähimmäistason provenienssiluokat:
- `observed`: lähteestä havaittu;
- `derived`: havaituista tiedoista johdettu;
- `estimated`: arvioitu tai kalibroitu;
- `assumed`: skenaario-oletus;
- `planned`: suunniteltu, ei käytössä;
- `unknown`: ei riittävää näyttöä.

### 6.3 Käytettävissä oleva kapasiteetti

Nimellisteho ei ole sama kuin toimitushetkellä käytettävissä oleva teho.

Jokaiselle tuotanto-, varasto- ja joustoresurssille on erotettava vähintään:
- nimellisteho;
- käytettävissä oleva teho kyseisellä aikavälillä;
- tekninen käyttörajoite ja mahdollinen minimiteho;
- käynnistys- ja vasteaika, jos merkityksellinen;
- huolto-/vikatila tai muu poissaolo;
- polttoaineen tai energialähteen saatavuus;
- käytettävissä oleva energia ja sen kesto;
- näyttöluokka ja lähde.

Jos arvoa ei tunneta, se on tuntematon eikä oletusarvoisesti nimellistehon suuruinen. Suunniteltua kapasiteettia ei saa laskea nykyiseksi kapasiteetiksi. Käyttöönoton jälkeinen skenaario on erotettava historiallisesta baseline-ajosta.

### 6.4 Sähkötase, lämpötase ja verkkorajat

Sähkö ja lämpö ovat erilliset taseet, joilla on eksplisiittiset kytkennät:
- CHP:n lämpö- ja sähkötuotanto on sidottava samaan käyttötilaan tai validoituun toimintakäyrään;
- sähkökattila ja lämpöpumppu ovat sähkökuormia, eivät sähköntuotantoa;
- lämpöpumpun sähkönkulutus riippuu COP:sta ja lämpötilasta, jos mallin tarkkuus sitä edellyttää;
- lämpövaraston lataus ja purku vaikuttavat lämpötaseeseen, eivät automaattisesti sähköntuotantoon;
- kaasumoottorin sähköteho, polttoaineenkulutus, hyötylämpö ja mahdollinen hukkalämpö on pidettävä erillisinä ja sidottava samaan käyttöön.

Sähköjärjestelmän vähimmäistulos jokaiselle aikavälille:
- tuotanto resurssikohtaisesti;
- kuorma komponenttikohtaisesti;
- tuonti ja vienti erikseen;
- käytettävissä oleva siirtokapasiteetti tai sen puuttumisen tila;
- toimittamatta jäänyt teho ja energia;
- tasejäännös.

Tuontia ei saa käyttää automaattisena tasapainottavana jäännöksenä ilman rajasiirron kapasiteetti- ja saatavuusrajoja. Kaupallista siirtoa, fyysistä rajavirtaa, siirtokapasiteettia ja aluehintaa ei saa käsitellä samana suureena. Jos rajasiirron rajoja ei ole aineistossa, tulos merkitään rajoittamattoman tuonnin oletukseksi eikä fyysiseksi toimitusvarmuustulokseksi.

Lämpötase raportoi erikseen toimitetun lämmön, lämpövajeen, varaston tilan sekä lämpöresurssien rajoitteet. Sähkön toimitusvaje ei saa peittyä lämpötaseen onnistumisen alle eikä päinvastoin.

### 6.5 Polttoaine, varastot ja yhteiskäyttö

Polttoainevaraston tase jatkaa nykyisen `fuel`-moduulin tilasiirtoa. Laajennus edellyttää lisäksi:
- resurssikohtainen polttoaineen kulutus ja muunnos hyötyenergiaksi;
- varaston alku- ja lopputila;
- toimitukset aikaväleineen ja toimitusrajoitteineen;
- kulutusraja ja mahdollinen purkaus-/syöttötehon raja;
- ensimmäinen tyhjenemishetki;
- polttoaineen alkuperä ja sopimus-/käyttöoikeuden tila.

Samaa polttoaine-erää tai biometaanimäärää ei saa allokoida samanaikaisesti usealle käyttökohteelle. Sopimuksella jo sidottu määrä erotetaan vapaasti käytettävissä olevasta määrästä. Saarto- tai toimituskatkoskenaariossa uusia toimituksia ei oleteta ilman erillistä oletusta.

Hiilidioksidin talteenotto, käyttö ja polttoaineeksi muunto muodostavat oman massataseensa. Talteen otettua CO2:ta ei saa laskea kahteen käyttökohteeseen. E-metaanin poltossa vapautuva hiili ei ole pysyvää hiilenpoistoa. Sähköstä polttoaineeksi ja takaisin -ketjun sähkö-, lämpö-, polttoaine- ja hiilivirrat raportoidaan erillisinä muunnosvaiheina.

### 6.6 Toimitusvarmuuden tulosmuuttujat

Jokaisen vaihtoehdon on raportoitava vähintään:
- toimitettu sähkö ja lämpö;
- toimittamatta jäänyt sähköenergia (MWh) ja lämpöenergia (MWhth);
- suurin ja ajallinen jakauma toimitusvajeesta;
- vaaditun tehon ylläpidetty kesto;
- ensimmäinen polttoaineen tai varaston tyhjenemishetki;
- verkkoriippuvuus ja saarekeajon mahdollisuus;
- vaste- ja käynnistysrajoitteet, jos ne tunnetaan;
- tuloksen kattavuus ja epävarmuus.

Kaksi erillistä tulosulottuvuutta on säilytettävä:
1. **Endurance:** pystyykö järjestelmä ylläpitämään vaadittua toimitusta ja kuinka kauan?
2. **Kotimainen omavaraisuus:** kuinka suuri osa energiasta ja polttoaineesta on kotimaista ja säilyykö toimitus ilman ulkoisia polttoainetoimituksia?

Kotimainen polttoaine ei yksin todista saarekeajokykyä. Varastossa oleva tuontipolttoaine voi puolestaan tarjota rajatun keston, mutta ei kotimaista omavaraisuutta.

### 6.7 Vaihtoehtojen vertailu

Vertailukerros ei saa sisältää Satamaa oletusarvoisesti suosivaa päätössääntöä. Sen on voitava antaa voittajaksi myös CHP:n jatkaminen, öljyreservi, kysyntäjousto, tuonti/siirtoyhteydet, varastot, muu tuotantoratkaisu tai investoimatta jättäminen.

Vertailun vähimmäisehdot:
- sama toimitusvelvoite ja kuormaprofiili;
- sama säävuosi ja häiriö-/saartoskenaario;
- sama tarkastelujakso ja luotettavuuskriteeri;
- sama kustannusrajaus ja hintavuosi;
- investointi-, käyttö-, polttoaine-, verkko-, varallaolo- ja ylläpitokustannusten erittely;
- kustannusten kohdentaminen maksajalle ja hyödynsaajalle;
- epävarmuus- ja herkkyystarkastelu.

Kustannusvertailussa on erotettava ainakin:
- kokonaisjärjestelmän kustannus;
- toimitusvelvoitteen täyttämisen kustannus;
- julkinen tuki tai kapasiteettikorvaus;
- kustannuksen maksaja;
- hyödyn saaja.

Jos kustannus- tai suorituskykytieto puuttuu, vaihtoehtoa ei saa sijoittaa paremmuusjärjestykseen keksityllä pistearvolla. Tulos voi olla `not_comparable` tai `insufficient_evidence`.

### 6.8 Toteutusjärjestys ja yhteensopivuus

Toteutus tehdään inkrementaalisesti:
1. Säilytä nykyinen S1-lämpödispatch ja sen testit muuttumattomana vertailukohtana.
2. Lisää aikaleima-, yksikkö-, provenienssi- ja puuttuvan tiedon validointi.
3. Lisää resurssikohtainen käytettävissä oleva kapasiteetti ja polttoaineen kulutus.
4. Lisää rajattu sähköverkkotase, jossa tuonti ei ole rajoittamaton jäännös.
5. Lisää yhteinen toimitusvelvoite ja vaihtoehtojen vertailukerros.
6. Lisää hiili- ja kustannustaseet vasta, kun niiden syötteet ja rajaukset ovat lähteistettyjä.

Jokaisessa vaiheessa vanhat testit säilyvät. Uudet testit kattavat vähintään puuttuvan arvon, nollan, nimellistehon ja käytettävissä olevan tehon eron, polttoaineen loppumisen, rajasiirron rajoittumisen, kesä-/talviajan, resurssin suunnitellun käyttöönottopäivän sekä saman toimitusvelvoitteen vertailun.

**Hyväksymiskriteeri:** runner ei saa tuottaa toimitusvarmuutta tai vaihtoehtojen paremmuusjärjestystä, jos tarvittavat fyysiset rajat, aikajaksot tai kustannussyötteet puuttuvat. Se saa ja sen pitää palauttaa puuttuvan näytön tila eksplisiittisesti.
