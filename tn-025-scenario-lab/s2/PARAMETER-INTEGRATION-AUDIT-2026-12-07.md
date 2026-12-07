# TN-025 Satama S2 — parametrien integraatiokatselmus v0.1
7.12.2026. Rajattu staattinen koodikatselmus, ei uusi koeajo. Perustana käyttäjän toimittama TN-025 v0.3 ja S2-haaran tiedostot. Julkinen TN-025 URL ei auennut; alkuperäisiä ulkoisia lähteitä ei varmennettu. Mission-010-indeksin haku tästä haarasta palautti 404. Ei koko repositorion kattavuusväitettä.

## Havainto
Aikasarjat ovat kytkettyjä (FMI, spot, Fingrid 106/244 ja johdetut 33/34); talousparametrit eivät muodosta yhteistä suorittavaa rekisteriä. economic-parameter-candidates.json: 12 tietuetta, active=false, kaikki base=null, 10 original_source=null, kaksi SMR-tietuetta sallittu herkkyyskäyttöön. Lähdeviite ei osoita käyttöä.

## Parametrit ja kuluttajat
| Tiedosto | Käytetty arvo | Puute |
|---|---|---|
| s2/partial_lifecycle.py | elektrolyysi 3000 EUR/kW, moottori 1000 EUR/kW, metanointi 13.89*1000 EUR/(kg/h), LNG 4000 EUR/m3, tiheys .45 t/m3, käyttöosuus .85, 5%,20 v, loppuvaranto 0 | osittainen CAPEX, ei yhteistä rekisteriä |
| s2/staged_investment.py | 750 EUR/kW, 5%,10% laajennuslisä, vuodet 0/3/6 | tutkimusoletukset, ei operatiivista kassavirtaa |
| s2/engine_storage_capex.py | 600/1000/1500 EUR/kW; 2000/4000/8000 EUR/m3 | toimitussisältö avoin |
| s2/financing.py | parametrisoitu funktio; CLI 250 M€, 25 v, 5%, tukiosuudet 0–60% | havainnollistava, ei tukipäätös |
| s2/economic_ledger.py | loppuvaranto 50/100/150 EUR/MWh; lämpö 20/40/60 | herkkyydet, ei kokonaiskannattavuus |
| s2/run_annual_baseline.py | hake/polttoaine 30 EUR/MWh, ETS 80 EUR/t, verollinen CO2 .2 t/MWh, muu lämpökulu 5, sähkölisä 5 EUR/MWh | oletuksia, ei historiallisesti varmennettuja tariffeja |
| malli/demand/temperature_demand.py | 1015.6 GWh lämpö, 606.7 GWh sähkö, 35 MW pohja, 30% lämpötilariippuva sähkö, 17 C | vuosienergiat lähteistetty S1-syötteisiin; muut oletuksia |
| malli/chp_envelope.py, s1_chp_units.py | HP2 lokakuu 2016 70/200/280 MW sähkö/lämpö/polttoaine; tammikuu 70/160/245; HP3 historiallinen 50/100/180 vs kortti 50/100/159 | vaihtoehdot säilytetty, oletus lokakuu/historiallinen |
| malli/s1_hourly.py | lämpövarasto 800 MWh, 85 MW, häviö 0 | sekundäärilähde ja häviöoletus |
| malli/s1_market.py | sähkökattila 60 MW | CAPEX ei kytketty |
| malli/s1_smr.py | 0–4 moduulia, enintään 150 MWth, ei sähköä | CAPEX annettava erikseen, ei rekisterikytkentää osoitettu |
| s2/technology_cases.py | ALK 53+2, PEM 56.77+0, PA 52+1, SOEC 38.8+2 kWh/kg; SOEC höyry 8.88 kWh/kg | osin valmistajatietoa, osin oletuksia; nolla erillistä puristuslisää ei todista ilmaista puristusta |
| s2/engine_fleet.py | 18.434 MW, .502 sähkö, .35 lämpö, .16 pakokaasu, .10 minimikuorma | nimellispiste, ei validoitu osakuormakartta |
| s2/run_integrated_annual.py | biomethane_in=0; CO2 3000*scale kg/h 16 h/vrk; ulkoiset lämmöt vakioita | ei alueellisten lähteiden sopimus- tai saatavuusmallia |
| s2/diagnostic_economics.py, diagnostic_ledger.py | null myös puuttuville tuloille; spot-ostosähkö laskettu | polttoaine, ulkoinen lämpö, muut kulut ja tulot puuttuvat |

## TN-025:n tutkimustieto vs käyttö
Gasum 35 ja Kiuruvesi 125 GWh/v ovat kapasiteetteja, eivät vapaata toimitusta. Tarkastetussa vuosiajossa biometaanisyöttö on nolla. Kiuruveden 17500 t/v CO2 suunniteltu kapasiteetti, TN-025:n 21000 t/v laskennallinen yläraja; scale=2 tuottaa tarjontaoletuksen 35136 t/8784 h ennen vastaanottorajoja. Ei todellinen hyväksytty virta. VolagHy 640 GWh/v lämpöarvio ja Mustakorven 500 MW sähkökuorma eivät ole lähdekohtaisia tuntisarjoja tarkastetussa ajossa. SMR 200–360 M€ FOAK, 75–150 M€/sarjareaktori rekisterissä, ei suorittavaa kytkentää osoitettu. 2026+ sähkökattila ja HP2:n poistuminen historiallisella säällä ovat skenaarioita, eivät vuoden 2024 toteutuneen järjestelmän toisinto.

## Talousrekisterin muut ehdokkaat
ALK 500–1500, PEM 1100–1800 EUR/kW; moottori 940 EUR/kW; sähkökattila 70–150 EUR/kWth; lämpösäiliö 2–3 M€/GWh; allas .5 M€/GWh; kaasuvarasto .06 M€/GWh (teknologia tuntematon, ei LNG/CNG-säiliöön); ulkoinen lämpö 35–45 EUR/MWh; hake 37.6 EUR/MWh; ETS 60–80 EUR/t. Ei varmennettuja saman toimitussisällön hintoja. 20 MW elektrolyysin 60 M€ vanha oletus vs 10–30 M€ ALK-ehdokas: 30–50 M€ laskennallinen ero, ei todistettu säästö.

## Korjausjärjestys
1. Inventoi myös muut moduulit, työnkulkujen CLI-yliajot ja evidence/ tutkimusindeksi; kirjaa lähde, yksikkö, hintavuosi, toimitussisältö, tila, kuluttaja ja käyttöalue.
2. Yhteinen parametrien resolveri, eksplisiittinen skenaario, puuttuva arvo null; ei hiljaista fallbackia. Säilytä S1 ja historialliset ajot.
3. Erota lähdekapasiteetti, sopimuksella saatava virta, toteutunut virta, vaihtoehtoiskustannus ja alkuperä. Kytke O/R/I samaan parametrikuvaan.
4. Tallenna ajokohtainen parametrikuva ja SHA256, koodiversio, aineistot ja yliajot. Testaa yksiköt, null, lähdevariantit, parametrin muutoksen vaikutus tulokseen ja vanhan ajon regressio.
5. Älä käytä osittaisia kustannusseuloja investointien paremmuusjärjestykseen. K00–K06 järjestys säilyy; ei uutta taloudellista vuosiajoa ennen integraation tarkastusta.

Tämä raportti ei muuta laskentakoodia, aktivoi parametreja tai todista koko repositorion kattavuutta. Aiemmat fysikaaliset tulokset säilyvät rajattuina koeasetelmina.
