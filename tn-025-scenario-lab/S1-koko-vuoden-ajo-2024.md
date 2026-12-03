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
