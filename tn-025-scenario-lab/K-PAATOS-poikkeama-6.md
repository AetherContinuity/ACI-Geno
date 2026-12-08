# K-PÄÄTÖS — poikkeama 6: PtX-ketjun kääntöpiste, EU-avustus ja biogeenisen CO₂:n päästöoikeus

**8.12.2026** · kirjattu ennen ajoa · lukitaan yhdistämällä · koskee v0.4:n strategioita P0, P1c, P6c ja P7

Hypoteeseja H1–H4, niiden kumoamisehtoja ja lukittuja ratkaisuja ei muuteta. Tämä poikkeama lisää **herkkyysajon**, joka raportoidaan erikseen. Se ei korvaa v0.4:n mittaria 1.

## 1. Syy

Satama Lightin investointi arvioidaan sivistyneellä arvauksella (rekisterin vaihteluvälit), koska tarjouksia ei saada. Arvauksen tarkkuudella on merkitystä vain, jos päätös kääntyy vaihteluvälin sisällä. Tämä ajo kertoo, missä PtX-ketjun investoinnin kohdalla Satama (P7) on yhtä halpa kuin paras polttava vaihtoehto, kuinka suuri EU-avustus siihen tarvitaan, ja mitä tapahtuu, jos puun polton CO₂ joutuu päästökauppaan.

## 2. Ajettavat

- **Strategiat:** P0, P1c, P6c, P7 (v0.4:n määrittelyin). P1a jätetään pois, koska sen pääoma on arvaus (poikkeama 5).
- **Koot:**
  - *Satama* = rekisterin koko: elektrolyysi 20 MW, metanointi 1 000 kg/h, 3 moottoria, varasto 15 GWh.
  - *Light 1* = elektrolyysi 10 MW, metanointi 500 kg/h, 1 moottori, varasto 5 GWh (S2:n SYSTEM-REPORT 7.12.2026). CO₂-talteenoton investointi skaalataan lineaarisesti metanoinnin koon mukaan (9–21,5 M€, luokka H). Lineaarinen skaalaus aliarvioi pienen laitoksen kustannusta.
  - P6c ajetaan samalla moottorimäärällä ja varastolla kuin P7, jotta ero on vain PtX-ketju.
- **Tila:** Mustakorpi ei, VolagHy ei. Näissä tiloissa kaikki strategiat ovat täysin hinnoiteltuja. VolagHy- ja Mustakorpi-tiloissa ostolämmön hinta puuttuu, joten niitä ei ajeta. SMR-tila ei vaikuta näihin strategioihin.
- **Hintavuodet** 2024 ja 2025, **kulmat** low ja high, **hake** perustaso, **menetelmä A**.

## 3. Herkkyydet

1. **PtX-ketjun kääntöpiste.** Ketju = elektrolyysi + metanointi + CO₂-talteenotto (`fixed_costs`, `chain`). Mittarin 1 kustannus on lineaarinen ketjun investoinnissa, koska investointi ei vaikuta ajojärjestykseen. Lasketaan P7 ketjun kertoimilla 0 ja 1, ja niistä kerroin s*, jolla P7 = min(P0, P1c, P6c) samassa kulmassa, vuodessa ja ETS-tapauksessa. Raportoidaan s* ja vastaava ketjun investointi M€.
2. **EU-avustus.** Avustusosuus g = 0, 20, 40 ja 60 % ketjun investoinnista. Moottoreihin ja varastoon ei anneta avustusta, koska ne ovat samat P6c:ssä. Tarvittava avustusosuus = 1 − s*. Jos s* ≥ 1, avustusta ei tarvita. Jos s* < 0, mikään avustus ei riitä, koska P7:n käyttökulut jo ylittävät vertailun.
3. **Biogeenisen CO₂:n päästöoikeus.** Tapaus 0: nykytila, puun CO₂:lla ei hintaa. Tapaus 1: kaikki poltettu puu maksaa päästöoikeuden, EUA kyseisen vuoden hinnalla × `wood_co2_t_per_mwh_fuel` (perusarvo 0,4032 t/MWh). Lisätään hakkeen hintaan, joten se vaikuttaa myös ajojärjestykseen.
   - P7:n talteen ottama CO₂ ei saa hyvitystä, koska e-metaani poltetaan omissa moottoreissa ja hiili päätyy ilmaan. Talteenotto siirtää päästön piipusta moottoriin. Hyvitys kuuluisi vain, jos polttoaine myydään järjestelmän ulkopuolelle tai CO₂ varastoidaan pysyvästi, eikä kumpaakaan ole P7:ssä.
   - Mallin oletus, että oma e-metaani syrjäyttää fossiilisen kaasun päästöoikeuksineen, pysyy v0.4:n mukaisena.
4. **Kaasun hintastressi.** Putkikaasun hinta (`natural_gas_eur_mwh_*`) korvataan kolmella tasolla: ajovuoden arvo, vuoden 2022 keskiarvo 96,78 €/MWh ja vuoden 2022 kallein kuukausi 153,23 €/MWh (lokakuu). Lähde: Tilastokeskus StatFin/ehi/12gw, kuluttajatyyppi E (277 778–1 111 111 MWh/v), haettu 8.12.2026, sama sarja kuin rekisterin 2024- ja 2025-arvoissa. LNG:n toimituslisä ja päästöoikeus pysyvät ennallaan. Stressi koskee kaikkia strategioita, myös P7:n syrjäyttämää ostokaasua. Sähkön hinta pysyy ajovuoden hintana, vaikka vuonna 2022 sekin oli korkea, joten stressi on vain kaasun hinnan herkkyys eikä vuoden 2022 jäljitelmä.
5. **Option hinta.** Light 1 on vaiheittaisen hankkeen ensimmäinen vaihe, eikä sitä arvioida lopputilana. Option hinta = (P7 − P6c) × toimitettu lämpö, M€/v, samalla koolla, kullakin avustusosuudella, ETS-tapauksella ja kaasutasolla. Se on se, mitä vaihe 1 maksaa vuodessa enemmän kuin sama varmuus ostokaasulla.
6. **Vaiheen 2 portti** (päätössääntö, ei laskentaa). Laajennus Light 1 → Light 2 on tarkastelukelpoinen (S2:n `investment_gate`: `eligible_for_review`) vain, jos vaiheen 1 havainnot kattavat sen, mihin laajennuksen kannattavuus nojaa. Vaiheesta 1 kirjataan vähintään kahden lämmityskauden ajalta:
   - elektrolyysin toteutuneet ajotunnit ja keskimääräinen sähkön hinta niillä tunneilla, verrattuna mallin `ptx_schedule`-valintaan
   - metanoinnin ja talteenoton käytettävyys (raja ≥ 95 %, S2) ja talteenoton energiankulutus per tonni CO₂
   - toimitettu PtX-lämpö kuukausittain ja hukattu osuus
   - VolagHyn toteutunut jousto, jos VolagHy on rakentunut.
   Jos jotakin näistä ei voida mitata vaiheessa 1, portti ei voi nojata siihen, ja laajennus on silloin uusi investointipäätös eikä vaiheistuksen jatko. Vaiheistuksen lisäkustannus (10 %:n laajennuslisä, S2) on perusteltu vain, jos pysähtyminen portilla on todellinen vaihtoehto.
7. **CO₂-puskuri ja moottorin pakokaasu: ei omaa varianttia.**
   - Rekisterin talteenotto (`co2_capture_capex_eur`, 10 kt/v) on vuosikapasiteetti. Se edellyttää puskuria: talteenotto käy tasaisesti, metanointi vain halvan sähkön tunteina. Puskurin pääoma puuttuu mallista, kuten v0.4:ssä (`capex.py`: "CO2 capture and buffer"), ja se kirjataan puuttuvaksi myös tässä.
   - Kun talteenotto on yhteinen, vuodessa talteen otettu määrä on metanoinnin tarve riippumatta siitä, mistä piipusta CO₂ tulee. P7:ssä hakekattila ja HP3 tuottavat CO₂:ta moninkertaisesti tarpeeseen nähden, joten moottorin pakokaasu ei lisää raaka-ainetta eikä vähennä ilmaan päätyvää kokonaismäärää.
   - Pakokaasulla on merkitystä vasta, kun puun poltto loppuu (SMR-strategiat P7s). Silloin moottorin pakokaasu ja puskuri ovat kierron ainoa oma hiilenlähde, ja vajaus täydennetään biokaasun CO₂:lla (poikkeama 3). Tämä kuuluu P7s:n ajoon, ei tähän poikkeamaan.

## 4. Raportointi

- Taulukko: strategia × koko × vuosi × kulma × ETS-tapaus × kaasutaso, €/MWh.
- Kääntöpiste s*, ketjun investointi kääntöpisteessä (M€) ja tarvittava avustusosuus, kukin kokoon, vuoteen, kulmaan, ETS-tapaukseen ja kaasutasoon erikseen. Jos s* jää vaihteluvälin [0, 1] ulkopuolelle, se raportoidaan sellaisenaan.
- Option hinta M€/v (P7 − P6c) jokaisella avustusosuudella.
- Talteen otettu CO₂ (t/a) tiedoksi.

## 5. Mitä tämä ei muuta

Lukitut tulokset pysyvät. Jos herkkyysajo kääntää v0.4:n havainnon 5 ("PtX ei maksa itseään lämpönä"), käännön aiheuttava oletus (avustusosuus tai ETS-tapaus) nimetään.
