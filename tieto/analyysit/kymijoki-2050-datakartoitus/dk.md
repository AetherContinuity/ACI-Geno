# Kymijoki 2050 – datakartoitus

**Laatija:** Claude, 17.12.2026. **Tila:** alustava. Lähteet on tarkistettu verkkohauilla, dataa ei ole vielä ladattu (poikkeuksena SYKE:n hydrologiarajapinta ja ENTSO-E, joihin tehtiin koehaut).
**Päätös 17.12.2026 (Marko):** Kymijoki 2050 on ideointivaiheessa, ei käynnistetty tutkimusohjelma. Tämä kartoitus ei lukitse kysymyksiä. Myös päätös olla käynnistämättä on hyväksyttävä lopputulos.

## Lajit ja hankintareitit

- **Havainto** = mitattu. **Malli** = simulointi tai skenaario. **Arvio** = asiantuntijan luokitus tai synteesi. Lajeja ei yhdistetä samaan lukuun.
- **Vuosi 2050** on aina *malli*: havaintoaineistoon perustuva mallinnettu tulevaisuus, ei mitattu pohja.
- Työtilasta ei pääse suoraan yhteenkään tämän kartoituksen palvelimeen (tarkistettu 17.12.: ymparisto.fi, stat.fi, luke.fi estetty). Reitit:
  - **P** = olemassa oleva ACI-proxy (aci-nve-proxy `/syke`, aci-entsoe-proxy, aci-pxweb-proxy StatFin)
  - **A** = GitHub Actions -työnkulku, joka lataa tiedoston repoon (kuten `tieto-fmi-savilahti.yml`). Ei uutta infraa.
  - **R** = luetaan julkaistusta raportista käsin (WebFetch). Taulukot kirjataan lähteineen, ei koneluettavaa dataa.
  - **–** = ei avoimesti saatavilla.

## Kartoitustaulukko

| # | Aineisto | Lähde, avoimuus | Kattavuus | Erotuskyky | Laji | Voi osoittaa | Ei voi osoittaa | Reitti, työmäärä |
|---|---|---|---|---|---|---|---|---|
| **Reunaehdot: hydrologia ja ilmasto** |||||||||
| 1 | Vedenkorkeus, virtaama, jää, pintaveden lämpötila | SYKE Hydrologiarajapinta, CC BY 4.0 | Koko Kymijoen vesistöalue, osin 1800-luvulta (jää: Päijänne Vääksy 1871→, Säviä 1887→) | Asema, vrk | Havainto | Toteutunut muutos asemilla; säännöstellyn ja säännöstelemättömän vertailu | Tulevaisuutta; valuma-alueen pintoja | P, pieni (käytössä HEM:ssä ja jääanalyysissä) |
| 2 | Virtaamaskenaariot Kymijoelle | SYKE raportteja 30/2026 (Veijalainen ym.) | Anjalankoski; jaksot 2020–2049, 2040–2069, 2070–2099 vs 1991–2020; CMIP6 SSP1-2.6/2-4.5/5-8.5, 9 mallia | Yksi piste, vuodenajat | Malli | Vuosi- ja vuodenaikaisvirtaaman muutoksen suuruusluokka ja hajonta | Päijänteen tai järvien vedenkorkeuksia (ei raportoitu Kymijoelle); latvavesiä; simulaatiodataa ei julkaistu | R, pieni |
| 3 | Vesienhoidon ilmastonmuutostarkastelu 2028–2033 | ymparisto.fi, liite 2 "virtaaman muutokset eri vesistöissä" | Valtakunnallinen | Vesistöittäin | Malli | Muutossuunnat useammassa pisteessä kuin #2 | Sisältö Kymijoen osalta tarkistamatta | R, pieni |
| **Ekologia: vaelluskalat ja pullonkaulat** |||||||||
| 4 | Keskeiset vaellusesteet (971 patoa, luokiteltu: kalatie / haittaava / merkittävä / ei este) | ELY-keskusten asiantuntija-arvio VESTY-patorekisteristä, tilanne 2017 | Suomen suuret joet | Pato | Arvio | Missä esteet ovat ja kuinka haitallisiksi ne on arvioitu | **Ei löytynyt avoimena latauksena** (ei SYKE:n latauslistalla 17.12.2026). Käytetty SYKE:n indikaattorissa "Suomen jokien padot ja kalatiet 1900–2017" | – / R. Pullonkaulakysymyksen ratkaiseva puute |
| 5 | Lohikalakannat virtavesissä | SYKE, `lohikalakannat.zip`, CC BY 4.0, päivitetty 25.3.2025 | Koko Suomi | Uomaosuus | Arvio (ELY:t täyttäneet) | Missä lohikalakantoja esiintyy | Kantojen kokoa, kehitystä | A, pieni |
| 6 | Koekalastusrekisteri (sähkökoekalastukset 2007→) | Luke / SYKE Hertta | Virtavedet | Koealue, vuosi | Havainto | Poikastiheydet | **Ei avoimessa jakelussa** (rekisterin kuvaus) | – |
| 7 | Kymijoen lohikannan toimenpideohjelma | Luke 71/2025 (Pakarinen ym.) | Kymijoen alaosa | Voimalaitos, haara | Arvio | Lohen nykytila, esteet, toimenpiteet | Riippumatonta mittausta | R, keskisuuri (50 s.) |
| 8 | Kymijoen alaosan säännöstelyn monitavoitearviointi | Hanke 2025 (virtaamatarkastelut, vaihtoehdot) | Pernoo, Koivukoski, Korkeakoski | Haara | Malli + arvio | Virtaamajaon ja säännöstelykäytännön (muutos 2005) vaikutus vaellukselle ja energialle | Yläjuoksua | R, pieni |
| 9 | Kalatiestrategian taustaselvitys | Luke 28/2025 | Valtakunnallinen | Joki | Arvio | Palauttamisen menetelmät ja kokemukset | Kymijokikohtaisia lukuja (tarkistamatta) | R, keskisuuri (114 s.) |
| 10 | Pintavesien ekologinen tila, vesimuodostumat | SYKE, WFS + `VHSvesimuodostumat2022.zip`, CC BY 4.0 | Koko Suomi | Vesimuodostuma | Arvio (luokittelu) | Missä tila on heikko ja miksi (paineet) | Syy-yhteyttä yksittäiseen rakenteeseen | A, pieni |
| 11 | Vesibio, Purohelmi | SYKE, latauspaketit 2025 | Koko Suomi | Uoma, järvi | Malli | Lajiston muuttuneisuus | Kalojen vaellusta suoraan | A, pieni |
| **Vesivarastot ja säännöstely** |||||||||
| 12 | Päijänteen ja muiden järvien säännöstelyn havainnot | Hydrologiarajapinta (#1) | Päijänne säännöstelty 1964→, käytäntö muuttui 2005 | Vrk | Havainto | Säännöstelyn vaikutus vedenkorkeuteen ja virtaamaan ennen/jälkeen | Lupaehtoja | P, pieni |
| 13 | Säännöstelyluvat | Valtioneuvosto (Päijänne), aluehallinto / Lupa- ja valvontavirasto | Hankekohtainen | Lupa | Asiakirja | Sallitut vedenkorkeudet, velvoitteet | Toteutumaa | R, suuri (asiakirjat hajallaan, ei koostetta) |
| 14 | Säännöstelyluvat ilmastonmuutoksessa | SYKE-raportti (doria 10024/103585) | Useita vesistöjä | Järvi | Malli | Toimivatko kalenteriin sidotut lupaehdot skenaarioissa | Kymijoen kattavuus tarkistamatta | R, pieni |
| **Energiatalous: vesivoima** |||||||||
| 15 | Laitoskohtainen kapasiteetti ja tuotanto | ENTSO-E A71/A73 | Vain ≥ 100 MW yksiköt | Yksikkö, tunti | Havainto | – | **Kymijoen laitoksia ei listalla** (tarkistettu 17.12.: vesivoimasta vain Imatra, Isohaara, Ossauskoski) | P, ei käyttöä |
| 16 | Voimalaitosrekisteri | Energiavirasto, xlsx | Kaikki laitokset | Laitos | Rekisteri | Kymijoen laitokset, teho, omistaja | Tuotantoa, säätöä | A, pieni (nykyinen julkaisu tarkistamatta) |
| 17 | Vesivoiman kokonaistuotanto | Fingrid DS 191 | Koko Suomi, 2014→ | 3 min | Havainto | Kansallinen taso | Kymijoen osuutta | P, ei käyttöä tähän |
| **Yhteiskunnalliset riippuvuudet** |||||||||
| 18 | Väestöruutu 1 km | Tilastokeskus, CC BY 4.0, WFS | Koko Suomi | 1 km, vuosi | Havainto (rekisteri) | Asutus vesistön varrella ja sen muutos | Riippuvuuden laatua | A, pieni |
| 19 | Paavo postinumeroalueittain | Tilastokeskus | Koko Suomi | Postinumeroalue | Rekisteri | Ikärakenne, tulot, työpaikat | – | P (StatFin-polku tarkistamatta) |
| 20 | Rakennukset ja osoitteet | SYKE RYHTI, csv/json, viikoittain | Koko Suomi | Rakennus | Rekisteri | Rakennuskanta ranta- ja tulva-alueilla | Historiaa ennen rekisteriä | A, keskisuuri (iso tiedosto) |
| 21 | Tulvavaara- ja riskialueet, havaitut tulvat | SYKE, latauspaketit 2024–2026 | Koko Suomi | Alue | Malli + havainto | Mikä on vesistön varassa tai uhattuna | – | A, pieni |
| 22 | Vanhat kartat (yleiskartta 1864→, pitäjänkartasto →1968, venäläiset topografiset 1870–1917) | MML, georeferoidut, avoin (Paituli) | Koko Suomi | Karttalehti | Havainto (historiallinen) | Koskien, myllyjen ja asutuksen sijainti ennen rakentamista | Mitattuja virtaamia | A, suuri (rasteri, käsin tulkinta) |
| 23 | Senaatin kartasto 1:21 000 | Kansallisarkisto | Etelä-Suomi, 1870–1907 | Karttalehti | Havainto (historiallinen) | Kymijoen alaosa ennen voimalaitoksia | Ylävesistöä | R, suuri |

## Mitä kartoitus näyttää

| Kysymys (Marko 17.12.) | Edellytykset avoimella datalla |
|---|---|
| Kuinka laaja yhtenäinen vaelluskalojen elinympäristö voitaisiin muodostaa? | **Heikot.** Esteaineisto (#4) ei ole avoin; ilman sitä vain raporttien (#7, #9) toistaminen. |
| Missä ekologiset pullonkaulat sijaitsevat? | **Heikot–kohtalaiset.** Ekologinen tila ja paineet (#10) ovat avoimia, mutta estetieto puuttuu. Alaosan pullonkaulat on jo selvitetty (#7, #8). |
| Vesivarastojen merkitys muuttuvassa ilmastossa | **Hyvät.** Havainnot (#1, #12) ja skenaariot (#2, #3, #14). Puute: Päijänteen vedenkorkeusskenaarioita ei löytynyt. |
| Mitä vesivoimasta säilyttää, muuttaa, poistaa? | **Heikot.** Laitostiedot (#16) kyllä, laitoskohtaista tuotantoa ei. Arvio jäisi muiden selvitysten (#8) varaan. |
| Yhteiskunnalliset riippuvuudet sadassa vuodessa | **Kohtalaiset.** Nykytila hyvin (#18–#21), historia vain karttojen käsin tulkinnalla (#22, #23). |
| Palautettavissa oleva toimintakyky resursseilla | **Heikot.** Kustannuksia ei kartoitettu; kysymys vaatii #4:n ja #7:n lisäksi hankekustannukset. |

**Johtopäätös (alustava):** Avoin data kantaa parhaiten kysymystä *vesistön hydrologisista reunaehdoista ja säännöstelystä muuttuvassa ilmastossa*. Ekologisen jatkuvuuden ja vesivoiman kysymykset nojaisivat SYKE:n ja Luken jo tekemiin selvityksiin; ACI:n osuus olisi niiden kokoaminen samaan vesistökuvaan, ei uusi mittaus. Tämä vastaa Markon 17.12. kirjaamaa mahdollista erityispiirrettä. Ratkaiseva yksittäinen puute on avoimen vaellusesteaineiston puuttuminen.

## Ei kartoitettu

Kalastuksen saalis- ja lupatiedot (Luke tilastotietokanta, ei proxyä), virkistyskäyttö, kulttuuriperintö (Museovirasto), vedenlaadun havaintodata (SYKE Vesla-rajapinta; nykyinen proxy sallii vain hydrologiset entiteetit), Ilmatieteen laitoksen ilmastoskenaariot.

## Lähteet

- SYKE raportteja 30/2026: Veijalainen, Virman, Mäkelä, *Ilmastonmuutos ja virtaamien muuttuminen Kemi-, Kymi- ja Lieksanjoen alueilla – vuoden 2026 arvio*. https://www.kemijoki.fi/wp-content/uploads/2026/08/sykera2026-30veijalainenkemijoki.pdf
- Ilmastonmuutoksen huomioon ottaminen vesienhoitosuunnitelmissa 2028–2033. https://www.ymparisto.fi/sites/default/files/documents/Ilmastonmuutoksen%20huomioon%20ottaminen%20vesienhoitosuunnitelmissa%202028-2033.pdf
- SYKE ladattavat paikkatietoaineistot (tarkistettu 17.12.2026). https://www.syke.fi/en/environmental-data/downloadable-spatial-datasets
- Suomen jokien padot ja kalatiet 1900–2017 (keskeiset vaellusesteet, 971 patoa). https://www.suomenkalakirjasto.fi/wp-content/uploads/2020/09/Suomen-jokien-padot-ja-kalatiet-1900-2017.pdf
- Koekalastusrekisterin kuvaus. https://ckan.ymparisto.fi/en/dataset/koekalastusrekisteri-nordic-verkot-coastal-verkot-sahkokoekalastus
- Luke 71/2025, Toimenpideohjelma Kymijoen lohikannan elvyttämiseksi. https://jukuri.luke.fi/bitstreams/e3f4da85-1d0d-4342-b81a-a1c37c24e2ad/download
- Luke 28/2025, Vaelluskalojen palauttaminen – kalatiestrategian taustaselvitys. https://jukuri.luke.fi/bitstreams/0ee073cd-0f63-4a1e-954c-1e13d3f95a2f/download
- Kymijoen alaosan säännöstelyn kehittämisen monitavoitearviointi: virtaamatarkastelut (22.1.2025). https://kaakkois-suomi.vapaa-ajankalastaja.fi/app/uploads/sites/9/2025/01/Kymijoen-alaosan-saannostelyn-virtaamatarkastelu.pdf
- Kirjallinen kysymys KKV 149/2026 vastaus (Päijänteen säännöstely 1964→). https://www2.eduskunta.fi/valtiopaivaasiakirjat/KKV+149/2026
- Säännöstelyluvat ilmastonmuutoksessa. https://www.doria.fi/handle/10024/103585
- Pintavesien seurantapaikat ja vesimuodostumat (CC BY 4.0). https://ckan.ymparisto.fi/en/dataset/vesienhoitoalueiden-seurantapaikat-pintavesi
- Väestöruutuaineisto 1 km (CC BY 4.0). https://www.avoindata.fi/data/en_GB/dataset/activity/vaestoruutuaineisto-1-km-x-1-km
- MML vanhat kartat avoimena paikkatietona (27.5.2024). https://www.sttinfo.fi/tiedote/70246418/yli-30-000-vanhaa-karttaa-jopa-150-vuoden-takaa-nyt-paikkatietona?publisherId=69817990
- Kansallisarkisto, Senaatin kartastot. https://portti.kansallisarkisto.fi/fi/aineisto-oppaat/senaatin-kartastot
- Energiaviraston voimalaitosrekisteri (kopio 2018, OPSD). https://data.open-power-system-data.org/conventional_power_plants/2018-12-20/original_data/
- ENTSO-E A71 FI 2026 aci-entsoe-proxyn kautta, `/installed-capacity-per-unit?bzn=FI&year=2026` (haettu 17.12.2026).
