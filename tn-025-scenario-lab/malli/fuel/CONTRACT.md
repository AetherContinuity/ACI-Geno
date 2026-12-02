# Polttoainevarasto — rajapinta v0.1

**Rakentaja:** Kimi (ogas3:n katselmointi-workflow, ei repopääsyä)
**Arkkitehti:** Claude
**Tarkastaja:** ChatGPT
**Riippuvuudet:** `core/types.py` (FuelState, Provenance) ja Pythonin standardikirjasto
**Lähdevertailu:** S1 v0.2, `malli/s1_tase.py` rivit 140–150 (LNG-täyttö ja VE2:n kulutus)

## 1. Tehtävä ja rajaus

Moduuli päivittää yhden polttoainevaraston yhden aikavälin yli: täydennys, kulutus ja loppuvarasto.
Se ei päätä, käykö kulutuslaite. Kutsuja (koordinaattori) antaa pyydetyn polttoainetehon;
moduuli palauttaa, kuinka paljon siitä voitiin toteuttaa.

Moduuli ei:
- tunne VE2:ta, hintoja eikä sähköä;
- keksi toimitusrytmiä: toimitusnopeus on syöte, 0 = saarto;
- pyöristä eikä korjaa syötteitä hiljaa.

## 2. Määritelmät

- Polttoaine-energia MWh_LHV, polttoaineteho MW_LHV. Energia = teho × `duration_h`.
- Toimitusnopeus `delivery_rate_mwh_per_h` = rekkoja/h × MWh/rekka. S1:n oletus 2 × 245 = 490 MWh/h [A].
- Varaston kapasiteetti S1:ssä 25 020 MWh [S/A]; alkutäyttö = kapasiteetti [A].

**Järjestys aikavälin sisällä (sama kuin v0.2) [A]:** täydennys ensin, sitten kulutus.

```
deliveries  = min(delivery_rate_mwh_per_h × duration_h, capacity − opening)
available   = opening + deliveries
requested   = requested_mw_lhv × duration_h
consumption = min(requested, available)
closing     = available − consumption   (täsmälleen 0.0, jos consumption == available)
```

Oletus on optimistinen: täydennys ehtii käyttöön saman aikavälin aikana. Se säilytetään vertailtavuuden vuoksi.

## 3. Rajapinta

Toteutuspolku: `malli/fuel/storage.py`. Testit: `malli/fuel/test_storage.py`.

```python
@dataclass(frozen=True)
class StorageConfig:
    fuel_name: str
    capacity_mwh_lhv: float
    delivery_rate_mwh_per_h: float      # 0.0 = saarto
    provenance: Mapping[str, Provenance] # avaimet: "capacity_mwh_lhv", "delivery_rate_mwh_per_h"

@dataclass(frozen=True)
class StorageStep:
    state: FuelState                     # core.types.FuelState
    requested_mwh_lhv: float
    served_fraction: float               # consumption / requested; 0.0 jos requested == 0
    depleted_offset_h: Optional[float]   # ks. alla

def delivery_rate(trucks_per_h: float, truck_mwh_lhv: float) -> float
def step_storage(opening_mwh_lhv: float, requested_mw_lhv: float,
                 config: StorageConfig, duration_h: float = 1.0) -> StorageStep
```

`depleted_offset_h`: jos `consumption > 0` ja `closing == 0.0`, aika aikavälin alusta, jolloin varasto tyhjeni:
`consumption / requested_mw_lhv` tuntia. Muuten `None`. Ensimmäisen tyhjenemisen kirjaa koordinaattori.

Virheet (`ValueError`): ei-äärellinen arvo missä tahansa numerokentässä; negatiivinen kapasiteetti,
toimitusnopeus, alkuvarasto tai pyyntö; `opening > capacity`; `duration_h` ei positiivinen ja äärellinen;
tyhjä `fuel_name`. `StorageConfig` tarkistaa omat kenttänsä `__post_init__`:ssa.

Funktiot ovat puhtaita: ei globaalia tilaa, ei syötteen muuttamista.

## 4. Testitapaukset (käsin lasketut odotusarvot)

Ellei toisin mainita: kapasiteetti 25 020 MWh, nopeus 490 MWh/h, `duration_h` = 1.

| Testi | Syöte | Odotus |
|---|---|---|
| F-01 täysi varasto | opening 25 020, pyyntö 490 MW | deliveries 0, consumption 490, closing 24 530, served 1.0, offset None |
| F-02 tasapaino | opening 24 530, pyyntö 490 | deliveries 490, consumption 490, closing 24 530 |
| F-03 saarto | nopeus 0, opening 25 020, pyyntö 490, 53 peräkkäistä aikaväliä | aikavälit 1–51 consumption 490; aikavälin 51 closing 30; aikaväli 52 consumption 30, closing 0.0, served 30/490 = 0,0612244898, offset 0,0612244898 h; aikaväli 53 consumption 0, served 0.0, offset None |
| F-04 kesto 0,25 h | opening 1 000, pyyntö 490 MW, `duration_h` 0,25 | deliveries 122,5, requested 122,5, consumption 122,5, closing 1 000 |
| F-05 kapasiteettiraja | opening 24 800, pyyntö 0 | deliveries 220, consumption 0, closing 25 020, served 0.0 |
| F-06 apufunktio | `delivery_rate(2, 245)` | 490,0; `delivery_rate(0, 245)` = 0,0 |
| F-07 virheet | jokainen §3:n virhetapaus erikseen | `ValueError` |
| F-08 tase | F-01…F-05 ja F-03:n jokainen aikaväli | `state.residual_mwh` = 0 (toleranssi 1e-9), closing ≥ 0 |
| F-09 determinismi | sama syöte kahdesti | identtiset tulokset (`==`) |

## 5. Hyväksyntä

Tarkastaja (ChatGPT) ajaa testit (Actions-työnkulku `tn025-testit`), laskee F-01…F-05 itse uudelleen ja kirjaa
havainnot tiedostoon `fuel/TARKASTUS.md`. Rakentajan raakavastaus tallennetaan muuttamattomana `fuel/raaka/`.
