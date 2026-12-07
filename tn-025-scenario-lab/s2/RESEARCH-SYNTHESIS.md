# TN-025 Satama S2 — kumulatiivinen tutkimussynteesi
6.12.2026 | v0.1 | Kuopio | työversio, ei investointisuositus

## Tarkoitus ja lukutapa
Oppimisalusta tutkii vaihtoehtoisia tapoja tuottaa sama sähkö- ja lämpöpalvelu, yrityksen kannattavuutta, kaupungin omistaja-arvoa ja kansallista kestokykyä erillisinä. Sataman paremmuus ei ole oletus. Vahvistettu ajo tarkoittaa onnistunutta malliajoa, ei empiirisesti validoitua laitosta. Tämä synteesi kokoaa aiemmin raportoidut tulokset ja uusimmat tarkistetut reserviajot; kaikkia vanhoja tuntiledgereitä ei ole katselmoitu uudelleen.

## Muuttunut tutkimuskuva
| Havainto | Näyttö | Rajaus |
|---|---|---|
| HP2 poistuma lisää tuontitarvetta | [E02](E02-results.md): D0 viikon huippu 93.576 -> 141.605 MW | Ei todellinen verkkoraja eikä ennuste |
| Varantoa suojaava ohjaus on tutkituissa stressitapauksissa hintakäyttöä vahvempi | [Observed](verified-observed-results-2026-12-06.json): 6312.42 MWh vertailuvaje, 4876.35 hintakäytöllä, 35.17 varanto-/ennakoivalla ohjauksella | Synteettinen 753h stressi, 50 MW tuontiraja, +25% kysyntä, ei saariverkkoa |
| Staattinen täyden tehon varastomitoitus ei ole optimikoko | [Fleet](verified-fleet-sizing-results-2026-12-06.json), [PtX](verified-ptx-sizing-results-2026-12-06.json): 3 x 18.434 MW ja 15 GWh kiinnostava vaihtoehto; 2 moottoria N-1 heikompi | Vain tutkittu stressi; 35.17 MWh jäännösvaje, ei yleinen riittävyystakuu |
| Elektrolyysi ja reaktori mitoitettava yhdessä | [Annual cycle](verified-annual-cycle-results-2026-12-06.json): 20 MW / 1000 kg/h kiinnostava; 1500 kg/h lisäys usein pieni | Ei optimi; eri loppuvarannot |
| ALK kustannusetu ja SOEC varantoetu | [Technology](verified-technology-economics-results-2026-12-06.json) | Oletetut CAPEX ja teknologiaparametrit, ei toimittajatarjouksia |
| Lyhyet keräysikkunat voivat täydentää varantoa | [Recovery](verified-winter-recovery-results-2026-12-06.json): 20 MW, 72h noin 724 MWh CH4 | Synteettinen 5.18 EUR/MWh ikkuna, ei havaittu 72h tapahtuma |
| Talteenotettu lämpö syrjäyttää muuta lämpötuotantoa | [Heat](verified-heat-economics-results-2026-12-06.json) | Toimitettu/lataukseen käytetty lämpö, ei suoraan polttoainesäästö |
| Reservimarkkinassa on historiallista päällekkäisyyttä | [Price screen](verified-reserve-price-results-2026-12-06.json): Satama20, 150 EUR/MWh ylössäätöraja 11.70 GWh ja 4.00 MEUR hintapainotettu mahdollisuus | Ei toteutunut kauppa; sama varanto voi esiintyä useassa riippumattomassa tunnissa |
| Kronologia pienentää tulkittavissa olevaa säätömahdollisuutta | [Replay](verified-reserve-replay-results-2026-12-06.json): 10% pyynnöllä Satama10/20/30 lisätuotanto 0.167/2.340/2.907 GWh | Lisätuotanto ei ole säätötoimitus; käynnistykset ja muu tuotanto muuttuvat |

## Uusin kaksisuuntainen koe
[12 tulosta](verified-reserve-combo-results-2026-12-06.json), [ajo 47693269541](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47693269541). 2024, ALK, 15 GWh, 3 moottoria, tyhjä alkuvaranto, +25% sähkökysyntä, ei synteettistä stressiä. Ylös >=150, alas <=20 EUR/MWh, 5% oletettu osuus valtakunnallisesta tarpeesta, ylöspyyntö etusijalla. Nämä eivät ole hyväksyttyjä tarjouksia.

Satama20:
| Tapaus | Moottorisähkö GWh | PtX GWh | Loppu-CH4 GWh | Ostosähkökustannus MEUR |
|---|---:|---:|---:|---:|
| Normaali |17.991|104.419|14.942|24.990|
| Ylös |19.595|109.998|14.544|25.047|
| Alas |18.141|105.007|14.940|25.060|
| Yhdistelmä |19.691|110.372|14.544|25.099|

Yhdistelmä vs normaali: +1.700 GWh moottorisähkö, +5.953 GWh PtX, +0.948 GWh talteenotettu lämpö, +109522 EUR ostosähkökustannus, -0.398 GWh loppuvaranto. Alassäädön lisäys ylössäätötapaukseen kasvattaa moottorisähköä vain 95.6 MWh ja ostosähkökustannusta 52178 EUR. Vastanäyttö yksinkertaiselle oletukselle, että alassäätö automaattisesti alentaa ostokustannusta tai täydentää loppuvarantoa. Normaali elektrolyysi käy jo halvoilla tunneilla; syyn tarkka erittely vaatii tuntiledgerin. Ei reservitilitystä eikä kannattavuuspäätelmää.

## Avoimet kysymykset ja seuraava laskenta
1. Erottele sitova perusajo, pyydetty ja toimitettu säätö sekä käynnistysten sivuvaikutus; käytä saman avaavan tilan vastetestiä ja säilytä todellinen sulkeva tila. Ei tuloutusta koko lisätuotannosta.
2. Tarkista hintasarjojen markkinamääritelmät ja tilitys, kapasiteettikorvaus, spot/imbalance-erotus; ei kaksinkertaista kirjausta. 2024 ei edusta sellaisenaan nykyistä markkinarakennetta.
3. Dynaaminen tarjoushinta varannon, lämpönielun, vaihtoehtoiskustannuksen ja käynnistyskulujen mukaan. Testaa myös tulevaisuuden säätötarpeen ja kilpailun herkkyydet, ei ennusteena.
4. Jäännösvajeen 35.17 MWh mekanismi, CHP:n todellinen sitoutuminen, lämpötilatasot, polttoaine- ja CO2-alkuperä, alueellinen saatavuus, ulkoiset lämmöt ja SMR.
5. Täysi elinkaaritalous, yhtäläinen palvelu ja loppuvaranto tai eksplisiittinen arvostus. Tuki nolla vertailussa. Kuopion Energia ja Mustakorven polttoainehankinta erillisinä.
6. Ei uusia kaupunkitapauksia ennen Kuopion tutkimuksen kypsymistä.

## Tallennusprotokolla
Jokaisen tutkimussarjan jälkeen säilytä onnistunut ajo, commit, syöteviitteet ja hashit kun saatavilla, parametrit, testinäyttö, numeeriset tulokset, epävarmuudet ja muuttunut hypoteesi. Päivitä tämä synteesi lähdeviitteineen myös negatiivisista tuloksista. verified-*.json käynnistää raportin muodostuksen. Tuntiledgerit ovat vielä vanhenevia Actions-artefakteja; pysyvä R2-arkisto ei ole toteutettu. Ei väitettä automaattisesta synteesin päivityksestä. Vanha [vahdinvaihto](TN025-S2-HANDOVER-2026-12-05.md) säilytetään historiallisena, ei nykytilan auktoriteettina.

## Päivitys v0.2 — saman lähtötilan säätövaste
[Arkisto](verified-reserve-response-results-2026-12-06.json), [ajo 47695754635](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47695754635), success, 12 tapausta. Ajo #2 epäonnistui base-muuttujan varjostuksen vuoksi; korjattu counterfactual-nimellä, commit 8e2a51bacb29c3e013e05c103c6626680a29224a. Sama koeasetelma kuin edellä. Vaste on Sataman moottorisähkö miinus PtX ja CO2-talteenoton sähkö, erotus saman avaavan tilan vertailuun, rajattuna pyydettyyn määrään. Ei koko verkon mitattu vaste eikä tilitys.
| Yhdistelmä | Ylös MWh | Alas MWh | Ylös toteutumisaste | Alas toteutumisaste | Ylös bruttoarvoproxy EUR |
|---|---:|---:|---:|---:|---:|
|10|693.82|650.44|15.16%|5.14%|324090|
|20|764.30|836.58|16.71%|5.09%|352614|
|30|829.62|732.16|18.13%|4.21%|368018|

Havainto: suurempi elektrolyyseri ei automaattisesti kasvata alassäätövastetta; 20 MW ylittää 30 MW tässä kokeessa. Ylössäädön bruttoarvoproxy kasvaa 20->30 vain 4.4%. Ei investointikoon optimia eikä nettotuloa. Toteutumisaste koskee hypoteettisia pyyntöjä, ei hyväksyttyjä tarjouksia. Seuraava koe: erottele sitovat fyysiset rajat, normaaliajoon sisältyvä jousto, varantoraja ja käynnistys; tutki dynaaminen tarjous ja markkinatilitys. [Vaiheen tavoitteet](PHASE-OBJECTIVES.md).

## Verkostojousto ja dynaaminen tarjous — 6.12.2026
[Verkostokoe](verified-network-flex-results-2026-12-06.json), ajo 47697513149, success, kuusi vuosikoetta. Satama20, 0/7.56/15.12/30.24/45.36/75.6 MWh, 10 MW, 0.2%/h häviö, talven latausraja 50%, spot<=20 lataus ja >=100 purku. Ostosähkön lisäkustannus 0/9404/18107/32689/40886/54034 EUR. Lämpövaje 0 kaikissa, CH4 loppu 14544.46 MWh ja Sataman vaste 785.16/836.09 MWh muuttumattomat. Suurin puskuri: lataus 3676.80, häviö 815.44, loppu 37.8 MWh. Vastanäyttö yksinkertaiselle hintarajaohjaukselle, ei verkostojouston kannattavuuden hylkäys. Vaste ei sisällä CHP:n ja sähkökattilan muutoksia; polttoainesäästö ja loppulämpö arvostamatta, hydraulinen validointi puuttuu. Talviraja koskee latausta, ei pakotettua purkua. Capture power sisältyy PtX:ään, kaksoisvähennys korjattu c6ea3f5e936f23377c45e826855c2b3224f65fdb.
[Dynaaminen tarjous](verified-reserve-dynamic-results-2026-12-06.json), ajo 47696533188, success, kuusi tapausta, ennen kaksoisvähennyksen korjausta. Ylös bruttoarvoproxy kiinteä/dynaaminen: 10 MW 324090/332767, 20 MW 352614/408998, 30 MW 368018/561334 EUR. Alassäätövaste pienenee kaikissa. Alustava, uusittava korjatulla laskennalla. Ei tilitystä. Seuraava: koko energiayhtiön nettosähkövaste, lämpötuotannon vaihtoehtoiskustannus ja korjattu tarjousvertailu.

### Recovery-aware heat control (2026-12-06)
Run 47702759616, [archive](verified-heat-control-results-2026-12-06.json). All three policies identical at 20 MW ALK, 30.24 MWh network buffer, no external heat: zero rejected high-grade Satama heat, 12.693 GWh direct preheat, 15.866 GWh potential electrolyser heat, 25.1642 MEUR import cost. This is a null contrast, not evidence against predictive control under competing heat supplies. Direct preheat is not chargeable; 3.173 GWh potential electrolyser heat not used. Recovered heat aggregate includes offered high-grade heat, not universally delivered heat. Next test must introduce competing external heat and quantify source-level displacement, rejection, fuel and electrical costs; verify policy activation explicitly.

## Päivitys 7.12.2026 — ulkoinen lämpö, K00 ja Satama Light
[Ulkoinen lämpö](verified-external-heat-control-results-2026-12-06.json), ajo 47705220504: 12 tapausta, kolme ohjausta identtisiä kussakin lämpötasossa; 10/35/60/110 MW tarjonnalla ostosähkökustannus 25.488/26.611/28.358/32.873 M€. Ei kokonaiskustannus, CHP-syrjäytyminen vielä eriteltävä.
[K00](verified-k00-annual-results-2026-12-07.json), ajo 47713219257: vertailu/Satama 540.026/632.972 GWh ostosähköä, 26.960/28.235 M€, loppuvaranto 0/14.942 GWh, lämpövaje nolla. Diagnostiikan on/off yhtäläisyys tässä kokeessa; 150 MW ei sitonut. K00 portti vielä osittainen.
[Satama Light testit](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47719191040): 8/8 onnistui. Pääomaseula ja ehdollinen investointigate toimivat testitapauksissa, ei vuosikytkentää eikä kannattavuusnäyttöä. [Järjestelmäraportti](SYSTEM-REPORT-2026-12-07.md) ja [protokolla v0.2](experimental-protocol-v0.2.md) kokoavat tilanteen. K00–K06 järjestys säilyy.
