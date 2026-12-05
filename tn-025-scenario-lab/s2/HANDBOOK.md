# TN-025 Satama S2 — tutkimuskäsikirja
6.12.2026 | työversio | Kuopio | ei tuotannon ohjausjärjestelmä
## Tarkoitus
Tutki saman sähkö- ja lämpöpalvelun toteuttamista eri tuotantorakenteilla, kotimaista kestokykyä ja kustannuksia. Sataman paremmuus on hypoteesi, ei lähtöoletus. [ACI-järjestelmäkartta](../ACI-SYSTEM-MAP.md), [koeprotokolla](experimental-protocol-v0.1.md).
## Laskentaketju
FMI ja spot 2024 -> S1 kysyntä ja vertailu -> S2 tuntiaskeleet -> tulosledger -> talous ja investointiseulonta.
Sähkö -> elektrolyysi -> H2 + CO2 -> metanointi -> CH4-varasto -> moottorit -> sähkö ja lämpö. Talteenotettu CO2 voi kiertää takaisin. Lämpöverkko yhdistää CHP:n, sähkökattilat, Sataman, SMR:n ja ulkoiset lämpövirrat. Ei oletettua saariverkkokykyä.
## Toteutus
| Tiedosto | Tehtävä |
|---|---|
| run_annual_baseline.py | 8784 tunnin historiallinen referenssi |
| run_integrated_annual.py | skenaariot, tilojen siirto, ledger |
| integrated_hour.py | yhteinen tuntiaskel |
| coupled.py, loads.py, power.py | lämpö- ja sähköpalvelun kytkentä |
| commitment.py, engine_fleet.py | käynnistys, säätö, moottorit |
| technology_cases.py, chp_steam.py | elektrolyysi ja höyry |
| economic_ledger.py | osittainen sähkökustannus ja varastoarvo |
| capex.py, engine_storage_capex.py, capacity_service.py | erilliset investointiseulonnat |
S1-moduulit sijaitsevat ../malli-hakemistossa. O/R/I-arkkitehtuurin investointitaso ei ole vielä yhtenäinen optimoija.
## Fysiikka ja yksiköt
Tuntiaskel: MW * 1 h = MWh. CH4-varasto sulkeutuu avaava + hyväksytty tuotanto/toimitus - häviö - polttoaine. H2 ja CO2 kg; synteesin stoikiometria S1:ssä. Moottorin sähkö = polttoaine * hyötysuhde. Lämpö ja sähkö jaetaan yhteisessä taselaskennassa; toimittamaton energia raportoidaan. Lämpövarasto, höyry ja kemialliset varastot erillisiä.
## Aktiiviset oletukset
Neljä 18.434 MW moottoria, hyötysuhde 0.502, polttoaineen purkuraja 145 MW; SOEC 30 MW, synteesi 1000 kg/h, ulkoinen CO2 3000 kg/h 16 h/vrk. HP2 jatko/poistuma, kesä–elokuussa oletettu CHP-seisokki. Ulkoiset lämpövirrat oletetaan kaukolämpökelpoisiksi, ei lämpöpumppukuormaa. Nämä eivät ole mitattuja Kuopion käyttöarvoja.
PRICE: hinta/häiriö; DEFICIT: vertailutaseen vaje; RESERVE: vaje ja normaalin hintakäytön varantoraja. Ei ennustavaa optimointia. WEM-stressi synteettinen kylmäikkuna, ei WEM-havaintosyöte.
## Toistaminen
Repojuuresta Python 3.12. Spot-aineisto GitHub Actions run 47202350271, artifact tn025-spot-2024-47202350271, SHA256 71c57ef1011f11b8c41d6a4a1e7c814f7e6ad7b61330b54b97466633742477b1. FMI: tieto/syotteet/kuopio-savilahti-fmi-2024.csv. Spot-artefaktin pysyvä saatavuus ja jakeluoikeudet ratkaisematta.
```sh
export PYTHONPATH=tn-025-scenario-lab/malli
python tn-025-scenario-lab/s2/run_annual_baseline.py spot-2024/spot-fi-2024.csv e02.json
python tn-025-scenario-lab/s2/run_integrated_annual.py e02.json result.json --hours 168 --engine-prices 100 --engine-units 4 --technology soec --hp-steam-limit 10
```
Vuosikoe: --hours 8784. Tarkat muut parametrit .github/workflows/tn025-*.yml. Säilytä commit, syötehashit, komento, tulos ja alku/loppuvarannot.
## Vahvistetut ajot
- [Ulkoiset lämmöt, vuosikoe](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47581544316): success, tulosvertailu vielä avoin.
- [Synteettinen stressi](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47582207734): success; 753 h, 50 MW tuontiraja, 200 EUR/MWh hintalattia, HP2 poistuma: ilman Satamaa 5544.82 MWh sähkövajetta, 48.53 GWh varastolla 1776.44 MWh.
- [Varastomitoitus](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47582797236): success; 168 h kaikilla 50–120 GWh varastoilla 38.18 MWh vajetta; 753 h 120 GWh varastolla 395.76 MWh. Alkuvaranto 50 % kapasiteetista, ei yhtäläinen energia.
- Ohjausvertailu: workflow tn025-policy-comparison.yml, 25 GWh yhtäläinen alkuvaranto, tulos tässä versiossa vahvistamatta.
## Tunnetut rajat
Ei kalibroitua paikallista verkkotopologiaa, todellista tuntikohtaista CHP-käyttöä, vahvistettuja ulkoisia lämpösopimuksia, täydellistä polttoaineen alkuperäketjua, lämpötilatasojen validointia tai kattavaa CAPEX/OPEX-optimointia. Hintastressi ei todista sähköpulaa. Varastojen loppuarvot eivät ole yhtäläisiä. Moottorien käynnistys- ja purkurajat sekä CHP-höyryn malli vaativat katselmointia. TIKKA/Haka/WEM automaattinen kytkentä ei ole osoitettu. Riippumaton toistokoe puuttuu.
## Syventävä aineisto
[Arkkitehtuuri](README.md), [käyttöpolitiikka](operating-policy.md), [inventaario](operating-inventory.md), [talous](utility-business-scenarios.md), [suvereniteetti](sovereignty.md), [varastointi](storage-capex-optimization.md), [historiallinen vahdinvaihto](TN025-S2-HANDOVER-2026-12-05.md). CORVUS-handoff.md on historiallinen; nykyinen identiteetti TIKKA.
