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

## 4. Raportointi

- Taulukko: strategia × koko × vuosi × kulma × ETS-tapaus, €/MWh.
- Kääntöpiste s*, ketjun investointi kääntöpisteessä (M€) ja tarvittava avustusosuus, kukin kokoon, vuoteen, kulmaan ja ETS-tapaukseen erikseen. Jos s* jää vaihteluvälin [0, 1] ulkopuolelle, se raportoidaan sellaisenaan.
- Talteen otettu CO₂ (t/a) tiedoksi.

## 5. Mitä tämä ei muuta

Lukitut tulokset pysyvät. Jos herkkyysajo kääntää v0.4:n havainnon 5 ("PtX ei maksa itseään lämpönä"), käännön aiheuttava oletus (avustusosuus tai ETS-tapaus) nimetään.
