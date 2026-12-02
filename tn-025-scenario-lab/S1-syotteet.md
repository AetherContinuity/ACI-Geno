# TN-025 — S1: Tarkistetut syötteet

**Tila:** työluonnos 0.1  
**Päiväys:** 2026-12-02  
**Tarkoitus:** S1:n hankesyötteet, jotka on tarkistettu ensisijaisista lähteistä TN-025 v0.3.3:n yhteydessä. Lähdeviitteet ovat TN-025:n L-numeroita, jotta laboratorio ja muistio eivät erkane. Luokat kuten README:ssä (O, P, S, A, H, ?).

| Syöte | Arvo | Luokka | Lähde |
|---|---|---|---|
| Mustakorven datakeskus, kokonaissähköteho | noin 500 MW | S | [L44] lautakunta 26.11.2026 § 72 / YVA-ohjelma |
| Mustakorven datakeskus, IT-teho | noin 385 MW | S | [L44] |
| Mustakorven varavoimageneraattorit | noin 1 700 MW polttoainetehoa, enintään noin 250 kpl | S | [L44] |
| Mustakorven kaasumoottorivoimala (VE2) | 200 MW sähköä, polttoaineteho 465–515 MW, säätösähkömarkkinoille | S | [L44] |
| VE2:n LNG-varasto | noin 1 800 t | S | [L44] |
| VE2:n varaston kesto täydellä teholla | noin 2 vrk (1 800 t × 13,9 MWh/t ≈ 25 GWh / 490 MW) | A | johdettu |
| Mustakorven rakentamisen alku | syksy 2027 (suunniteltu) | S | [L44] |
| Mustakorven hukkalämmön hyödyntämissuunnitelma | Suunnitelman olemassaolo käyttäjän vahvistama; tekniset parametrit, lämpömäärä, lämpötilataso, kasvihuoneen vastaanottokyky ja lähdeviite avoimia | H (olemassaolo); ? (parametrit) | käyttäjän vahvistus; tekninen lähde lisättävä |
| Pienydinvoimala (Hepomäki tai Sorsasalo) | enintään noin 150 MW lämpöä, enintään 4 reaktoria, ei sähköä | S | [L43] TEM 17.7.2026 |
| Yksi LDR-50-moduuli | 50 MW lämpöä, noin 400 GWh/v | A | TN-025 [A] |
| VolagHy, sähköteho | noin 250 MW | S | [L23] |
| VolagHy, sähkönkulutus täydellä teholla | 1 992 GWh/v | S | Kuopion ympäristö- ja rakennuslautakunta, eSAF YVA-ohjelma |
| VolagHy, hukkalämpö kaukolämpöön | 640 GWh/v | S | [L23] |
| VolagHy, CO₂ | Mondin savukaasuista; VolagHyn raaka-aine, ei vapaata Satamalle | S | [L5] |
| Kiuruveden CO₂-talteenotto | 17 500 t/v; tuki 2,8 M€ (9/2026); käynnistyttävä viimeistään 2030, käytössä vähintään 2035 loppuun; e-polttoaineisiin, ostajaa ei julkistettu | P | [L41] |
| Sähkökattila, Haapaniemi | 60 MW sähköä → 60 MW lämpöä; vastaanotettu 10.6.2026 | O | [L38][L39] |
| Pitkälahti | sähköntuotanto päättyi 31.5.2026; biokaasu 3–4 MW lämpökattilaan; Gasumin sopimus 31.5.2029 asti | O | [L42] |
| Turve | kevään 2026 jälkeen vain varapolttoaine | O | [L40] |
| Haapaniemi 2 | käyttöikä päättyy noin 2035 | S | [L22] |

## Ristikkäisvaikutukset, jotka S1:n on näytettävä

1. Pienydinvoimala 150 MW, VolagHyn 640 GWh/v ja Mustakorven hukkalämpö voivat kilpailla samasta kaukolämmön kesäkuormasta. Mustakorven kasvihuonesuunnitelma muodostaa mahdollisen erillisen lämpönielun; sen kokoa ja käyttöprofiilia ei vielä tunneta. Summaus ilman tuntitasetta ja lämpöverkkojen erottelua antaa väärän kuvan.
2. Mustakorpi 500 MW ja VolagHy 250 MW muodostavat noin 750 MW:n suunnitellun uuden hankekuorman nimellistehoilla. Sähkökattilan 60 MW on erillinen, jo käytössä oleva ehdollinen kuorma; jos kaikki kolme käyvät täydellä teholla samanaikaisesti, niiden yhteiskuorma on noin 810 MW. Haapaniemi 2:n sähköntuotanto poistuu noin 2035, ellei käyttöikää jatketa. Tässä S1-kokoonpanossa ainoa tunnistettu uusi normaalikäytön ohjattava sähköntuotanto on VE2:n kaasumoottorivoimala. Datakeskuksen noin 1 700 MW:n varavoimageneraattorit ovat häiriö-/varavoimaa, eivät normaalisti markkinoille tarjolla olevaa tuotantoa. LNG-varaston arvioitu noin kahden vuorokauden kesto koskee oletettua täyden tehon käyttöä ja on laskennallinen, ei ilmoitettu käyttöaika.
3. Kiuruveden CO₂ ei ole Sataman syöte ennen kuin ostaja ja sopimus tiedetään.
