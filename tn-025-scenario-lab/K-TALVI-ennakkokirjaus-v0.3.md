# TN-025 K-TALVI v0.3 — varannon vapautus todellisesta signaalista

**Ennakkokirjaus v0.3** · 7.12.2026 · lukitaan yhdistämällä · ei ajettu · jatkaa [v0.2:ta](K-TALVI-ennakkokirjaus-v0.2.md)

## 1. Miksi

v0.2:ssa S2:n varanto-ohjaus säästi polttoaineen mutta ei käyttänyt sitä tuontijaksolla, koska varanto vapautuu S2:ssa vain hätätilassa, ja hätätilan ainoa laukaisija oli keinotekoinen tuontiraja. Tämä koe antaa varannolle todellisen, reaaliajassa havaittavan laukaisijan ja testaa, kestääkö S2:n varanto-ajatus sen kanssa.

## 2. Asetelma

Kuten v0.2 (S2-ajaja, 30.4.2025–1.5.2026, ikkuna 17.1.2026 + 753 h, ei tuontirajaa, ei hintalattiaa, SOEC, 8 SG-moottoria, varanto-ohjaus, oma CH₄ 50 GWh, ei ostotäydennystä), paitsi: laukaisijan ollessa päällä varanto-ohjaus ajaa moottorit täydellä teholla ja saa käyttää myös varantotavoitteen alittavan osan varastosta (uusi `release`-tila). S2:n olemassa oleva `emergency`-tila ei käy tähän, koska varanto-ohjauksessa se käynnistää moottorit vain sähkövajeen kattamiseen, eikä vajetta ole ilman tuontirajaa. Laukaisija on voimassa koko vuoden, ei vain ikkunassa.

| Laukaisija | Ehto tunnilla t | Lähde |
|---|---|---|
| L0 | ei laukaisijaa (v0.2:n varanto-ohjaus) | – |
| L1 | FI day-ahead ≥ 200 €/MWh | ENTSO-E A44 |
| L2 | FI day-ahead ≥ 300 €/MWh | ENTSO-E A44 |
| L3 | Fingridin sähköpulatila (DS 336) ≥ 1 | Fingrid |
| L4 | Suomi on ollut yhtäjaksoisesti nettotuoja vähintään 72 h | ENTSO-E rajavirrat FI–SE1, FI–SE3, FI–EE, FI–NO4, tunneittain |

L4 käyttää vain tuntiin t mennessä havaittua tietoa.

Vertailukohta: hintaohjaus samoin asetuksin (v0.2: 10 034 MWh moottorisähköä ikkunassa).

## 3. Mittarit

Moottorisähkö ikkunassa (MWh); moottorisähkö ikkunan 100 suurimman Kuopion tuontitunnin aikana; varasto ikkunan alussa; moottorisähkö 1.10.2025–16.1.2026; laukaisijan päällä olotunnit vuodessa ja ikkunassa.

## 4. Hypoteesit

**T5.** L1:llä varanto-ohjauksen moottorisähkö ikkunassa on vähintään hintaohjauksen suuruinen. Kumoutuu, jos se on alle 80 % hintaohjauksesta. Väli raportoidaan ratkaisemattomana.

**T6.** L4:llä varanto-ohjauksen moottorisähkö ikkunan 100 suurimman tuontitunnin aikana on suurempi kuin hintaohjauksella. Kumoutuu, jos se on pienempi tai yhtä suuri.

L2 ja L3 raportoidaan ilman hypoteesia. L3:n odotetaan olevan pois päältä koko ikkunan (v0.2: DS 336 = 0).

## 5. Koodimuutos

`s2/run_integrated_annual.py` saa valinnaisen parametrin `--release-signal` (CSV: timestamp_utc, flag), ja `s2/integrated_hour.py`:n `hour()` saa parametrin `release` (oletus epätosi). Ilman niitä käytös on ennallaan.
