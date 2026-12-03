# TN-025 S1 — ensimmäinen Kuopion tuntitase

**Päiväys:** 2026-12-03  
**Tila:** ensimmäinen integraationäyttö; ei tuotantoennuste eikä käytettävyystodistus  
**Toteutus:** `malli/demand/temperature_demand.py` → `malli/s1_hourly.py` → `malli/heat_balance/balance.py`

## 1. Aineisto ja menettely

- FMI:n Kuopio-Savilahti 2024 tuntisarja: `tieto/syotteet/kuopio-savilahti-fmi-2024.csv`.
- Aineistossa 8 784 tuntiriviä (2024 on karkausvuosi).
- Kysyntämoduuli kalibroitiin koko vuoden 2024 lämpötilasarjalla.
- Kaukolämmön vuosienergian tavoite: 1 015 600 MWh.
- Tuntikohtainen kysyntä laskettiin lämpötilamallilla; se ei ole mitattu tuntikulutus.
- Tase laskettiin vuoden suurimmalle mallinnetulle kysyntätunnille.

## 2. Ensimmäisen huipputunnin tulos

| Suure | Tulos |
|---|---:|
| Aikaleima UTC | 2024-01-05 04:00 |
| Ulkolämpötila | −34,6 °C |
| Mallinnettu lämpökysyntä | 374,734765 MWth |
| Haapaniemen laitosalueen toimitus | 300,000000 MWth |
| Lämpökeskusten toimitus | 74,734765 MWth |
| Varaston purku | 0 MWth |
| Lämpövaje | 0 MWth |
| Varaston alkutila | 0 MWhth |
| Varaston lopputila | 0 MWhth |

Tase:

`374,734765 = 300,000000 + 74,734765 + 0,000000` MWth.

## 3. Tuotantotarjousten rajaus

Tämä oli tarkoituksella nimellistehojen ylärajaskenaario:

- Haapaniemi: 300 MWth käytettiin skenaariossa täyden tunnin tarjontarajana. Operaattorin ilmoittama laitosalueen kaukolämmön huipputeho; ei yksikkökohtainen CHP-teho eikä vahvistettu tuntikäytettävyys.
- Lämpökeskukset: 362,1 MWth käytettiin tarjolla olevana ylärajana. Luku on rekisterin yksikkötehojen summa, ei todennettu samanaikainen käytettävyys.
- Pitkälahden uusi 3–4 MW biokaasukattila: perustilassa pois, koska toteutunutta käyttöönottoa ei ole tässä aineistossa vahvistettu.
- Haapaniemen 60 MW sähkökattila: perustilassa pois, koska toteutunutta käyttöönottoa ja tuntikäytettävyyttä ei ole tässä ajossa vahvistettu.
- Lämpövarasto: 800 MWh / 85 MW nimellisarvot, alkutila eksplisiittisesti 0 MWh. Nollan seisontahäviö on vain tämän yhden tunnin demonstraation oletus.

Käyttöjärjestys oli eksplisiittinen malliskenaario: Haapaniemi → Pitkälahti biokaasu → lämpökeskukset → sähkökattila. Se ei ole väite operaattorin todellisesta ajotavasta.

## 4. Tulkinta

1. Aiemmin esillä ollut 374,7 MW kysyntähuippu toistui modulaarisessa kysyntämallissa käytettäessä Kuopion vuoden 2024 FMI-tuntisarjaa ja samoja vuosienergia-/pohjakuormalähtöarvoja.
2. Nimellistehojen ylärajaskenaariossa Haapaniemi kattoi 300 MW ja lämpökeskuksilta tarvittiin 74,735 MW. Tase sulkeutui ilman varaston purkua.
3. Tämä ei osoita, että 74,735 MW lämpökeskuskapasiteettia olisi ollut 5.1.2024 klo 04 UTC käytettävissä. Käytettävyys, käynnistysajat, polttoaine, sähkö- ja hydrauliset rajoitteet eivät sisälly tähän näyttöön.
4. Näyttö ei myöskään vahvista CHP:n sähköntuotantoa: Haapaniemen yksikkökohtaisia nykyisiä lämpö-/sähkötehoja ja osakuormakäyriä ei ole kytketty tähän integraatioon.
5. Varaston alkutila oli nolla, joten tulos ei nojaa varaston energiasisältöön. Tässä tunnissa varasto ei ollut tarpeen nimellistehojen ylärajaskenaariossa.

## 5. Testaus

GitHub Actions `tn025-testit`:
- 67 TN-025-mallin yksikkö- ja integraatiotestiä: onnistui.
- Tieto/FMI-aineiston testit ja aineiston validointi: onnistui.
- Integraatiotesti tulosti yllä olevan huipputunnin tuloksen ja tarkisti kysyntä-, lähde- ja varastotaseet.

Ajo: https://github.com/AetherContinuity/ACI-Geno/actions/runs/47099093218

## 6. Seuraava tekninen askel

Tämä riittää ensimmäiseksi suljetuksi mallinnetuksi tuntitaseeksi. Seuraavaksi kannattaa tehdä ajallinen jatko: ajaa kaikki 8 784 tuntia ja seurata lämpökeskusten tarvetta, lämpövajeita ja varaston varaustilaa eksplisiittisellä alkutilalla. Ennen sitä ei pidä tehdä johtopäätöksiä todellisesta käyttövarmuudesta.
