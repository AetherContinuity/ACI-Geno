# Tuntitaseen koordinaattori — rajapinta v0.1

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
