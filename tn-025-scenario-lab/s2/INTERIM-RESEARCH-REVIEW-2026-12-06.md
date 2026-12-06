# TN-025 Satama S2 — tutkimuksen välitilinpäätös
6.12.2026 | Aether Continuity Institute | Kuopio | v0.1 | työversio

## 1. Tarkoitus
Tutkimus on kehittynyt kotimaisen kemiallisen energiavarannon konseptista alueellisen energiajärjestelmän oppimisalustaksi. Sataman paremmuus ei ole oletus. Yrityksen kannattavuus, kaupungin omistaja-arvo ja kansallinen kestokyky arvioidaan erikseen.

## 2. Arkkitehtuuri ja aineisto
S1 fysikaaliset moduulit, S2 kronologinen tuntiaskel, tilojen siirto, koeautomaatio ja kumulatiivinen tutkimusmuisti. WEM, TIKKA ja Haka täydentävät alustaa, mutta automaattista kokonaisintegraatiota ei ole osoitettu. FMI ja spot 2024–2025 sekä Fingrid mFRR 2024; aineistojen kattavuus ja provenienssi dokumentoitu erillisissä manifesteissa. Katso [käsikirja](HANDBOOK.md), [synteesi](RESEARCH-SYNTHESIS.md), [vaihetavoitteet](PHASE-OBJECTIVES.md). Käsikirjan vanhat oletukset eivät ole uusimpien kokeiden parametreja.

## 3. Tekninen kokonaisuus
Sähkö -> elektrolyysi -> H2 + CO2 -> metanointi -> CH4-varasto -> moottorisähkö ja lämpö. Erilliset lämpö-, höyry- ja kemialliset varastot. Kiinnostava vertailukokoonpano 20 MW ALK, 1000 kg/h metanointi, 3 x 18.434 MW moottorit, 15 GWh CH4. Ei optimikoko. HP2 jatko/poistuma, HP3, SMR ja ulkoiset lämmöt ovat vaihtoehtoja; Mustakorven polttoainehankinta erillinen.

## 4. Kestokyky ja mitoitus
[Observed](verified-observed-results-2026-12-06.json): 753 h synteettinen stressi, 50 MW tuontiraja, +25% sähkökysyntä. Vertailuvaje 6312.42 MWh, hintakäyttö 4876.35, varantoa suojaava ohjaus 35.17 MWh (-99.44%). Ei saariverkkotodistetta. [Fleet](verified-fleet-sizing-results-2026-12-06.json) ja [PtX](verified-ptx-sizing-results-2026-12-06.json): pienempi 3 moottorin ja 15 GWh:n kokoonpano kiinnostava tutkituissa tapauksissa; 2 moottoria N-1 heikompi. Jäännösvajeen mekanismi avoin. [Annual cycle](verified-annual-cycle-results-2026-12-06.json): 20 MW/1000 kg/h kiinnostava, 1500 kg/h lisäys usein pieni. [Recovery](verified-winter-recovery-results-2026-12-06.json): 72h synteettinen halpa ikkuna 20 MW noin 724 MWh CH4.

## 5. Markkinat
[Reserve response](verified-reserve-response-results-2026-12-06.json): 10/20/30 MW ylössäätövaste 694/764/830 MWh, alassäätö 650/837/732 MWh. Ei hyväksyttyjä tarjouksia eikä tilitystä. Aiempi laskenta sisälsi capture power -kaksoisvähennyksen; dynaaminen tarjous uusittava. Koko energiayhtiön nettovaste puuttuu. [Network flex](verified-network-flex-results-2026-12-06.json): yksinkertainen hintarajaohjaus lisäsi ostosähkökustannusta, ei osoita jouston kokonaisarvoa.

## 6. Lämpö ja viimeisin koe
[Heat control](verified-heat-control-results-2026-12-06.json): kolme strategiaa, 8784 h kukin, 30.24 MWh verkostopuskuri, 20 MW ALK. Identtiset tulokset, ei varaajakelpoisen Satama-lämmön hylkäystä. Elektrolyysin potentiaali 15.866 GWh, esilämmitys 12.693 GWh, käyttämätön 3.173 GWh. Talteenottoparametri oletus.
[External heat control](verified-external-heat-control-results-2026-12-06.json), [ajo 47705220504](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47705220504), success, 12 x 8784 = 105408 skenaariotuntia. Mustakorpi 0/25/50/100 MW, VolagHy 10 MW vakiona; ei vahvistettuja toimituksia, ei lämpöpumppukuormaa. Kaikki kolme ohjausta identtisiä kussakin tapauksessa.
| Ulkoinen lämpö MW | Ostosähkö MEUR |
|---:|---:|
|0 (edellinen koe)|25.1642|
|10|25.4884|
|35|26.6112|
|60|28.3585|
|110|32.8732|
Lämpövaje 0, Sataman raportoitu hylätty korkean lämpötilan lämpö 0, CH4 loppu 14.544 GWh kaikissa. 110 MW vs 0 MW +7.709 MEUR (+30.6%). CHP-syrjäytyminen todennäköinen selitys, vahvistettava lähdekohtaisesti. Sataman etusija ja ulkoisten lämpöjen hylkäyksen puuttuva raportointi voivat selittää nollakontrastin. Ei näyttöä siitä, ettei kilpailua todellisuudessa synny. Recovered heat sisältää tarjottua lämpöä. Seuraava koe: lähdekohtainen tarjonta/toimitus/lataus/hylkäys, CHP-sähkö ja polttoaine, ohjauksen aktivoituminen, vaihtoehtoiset lämpöprioriteetit ja sopimukset.

## 7. Talous
Osittainen CAPEX/OPEX-seulonta, ei toimittajatarjouksia eikä investointilaskelmaa. ALK/SOEC/PEM vertailu oletuksilla [Technology](verified-technology-economics-results-2026-12-06.json). Ostosähkö ei ole koko kustannus; polttoaine, lämpökauppa, sähkömyynti, reservit, huolto, uusiminen, rahoitus ja loppuvarannot erikseen. Nollatuki vertailussa. Yritys, kaupunki ja yhteiskunta erilliset tilit.

## 8. Valmius ja seuraava vaihe
Toimiva tutkimusprototyyppi, ei validoitu digitaalinen kaksonen eikä tuotannonohjaus. Ei kalibroitua verkostohydrauliikkaa, todellista CHP-sitoutumista, kattavaa lämpötilamallia, varmistettua CO2-alkuperää tai riippumatonta toistokoetta. Ennakoiva ohjaus on kausaalinen heuristiikka, ei MPC. Tuntiledgerit vanhenevia artefakteja; pysyvä arkisto avoin. Koko tutkimuksen skenaariotuntien ja testien yhteismäärää ei ole auditoitu, ei lasketa päällekkäisiä ajoja yhteen. Seuraava työ: lähdekohtainen energia- ja kassavirtakirjanpito, lämpöprioriteettien koe, markkinatilitys, elinkaaritalous, HP2/SMR/ulkoiset lämmöt, ennakoiva ohjaus ja riippumaton validointi. Kuopio säilyy ainoana kaupunkitapauksena. Ei investointisuositus.
