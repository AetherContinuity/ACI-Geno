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
