# TN-025 K-TALVI v0.2 — havaittu tuontijakso ilman keinotekoista tuontirajaa

**Ennakkokirjaus v0.2** · 7.12.2026 · lukitaan yhdistämällä · ei ajettu · korvaa v0.1:n jatkokokeena, v0.1:n tulokset säilyvät

## 1. Miksi uusi koe

K-TALVI v0.1 (ja S2) käytti stressijaksolla paikallista 50 MW:n tuontirajaa. Raja on oletus, ei havaittu verkkoraja, ja se tuotti koko vajeen: ilman sitä Kuopio saa sähkönsä kantaverkosta, eikä vajetta synny. v0.1:n T1-tulos on siksi rajan tuote. Tässä kokeessa rajaa ei ole.

Fingridin sähköpulatila (DS 336) oli tarkistetuissa näytteissä 0 koko jakson 17.1.–17.2.2026. Tuontijakso oli hinta- ja siirtotapahtuma, ei pulatilanne. Koko jakson DS 336 haetaan ja kirjataan ennen ajoa.

## 2. Kysymys

Mitä Satama tekee havaitulla 753 tunnin tuontijaksolla: paljonko se vähentää Kuopion nettotuontia, kuinka monta tuntia polttoaine riittää, ja mitä se maksaa, kun moottorit voivat käyttää useaa varastoa?

## 3. Asetelma

- Jakso 17.1.2026 00 UTC + 753 h, havaittu sää ja FI-hinta; ei tuontirajaa, ei hintalattiaa.
- Sarja ja kysyntä kuten v0.1 (30.4.2025–1.5.2026, S2-kalibrointi), sähkönkulutus +25 % (S2).
- Moottorit 8 × 18,4 MW (S2). Kaksi moottorityyppiä: **SG** (vain kaasu) ja **DF** (kaasu ja kevyt polttoöljy, polttoöljyllä hyötysuhde rekisteristä).
- **Yhteisvarasto** stressin alussa:
  - oma CH₄ PtX-täytöstä: 0 / 15 / 50 GWh kapasiteetti
  - ostettu LNG tai bio-LNG (Gasum, St1/Lantakaasu): täydennys jakson aikana 0 / 1 / 3 rekkakuormaa vuorokaudessa (rekka noin 20 t LNG ≈ 0,28 GWh, rekisteri)
  - olemassa oleva kevyt polttoöljy, vain DF: 0 / 5 / 10 / 20 GWh, koska varastojen kokoa ei tunneta. Öljy lasketaan kerran: moottoreiden käyttämä öljy vähennetään varakattiloiden käytettävissä olevasta
  - Mustakorven LNG (noin 25 GWh) vain herkkyytenä, ei perustilassa
- Ohjaukset: hinta, varanto, vaje, ennakoiva (S2).

## 4. Mittarit

1. Moottoreiden sähkö jaksolla (MWh) ja Kuopion nettotuonnin vähennys (MWh, huippu MW).
2. Tunnit, jotka polttoaine riittää täydellä teholla.
3. Polttoaineen kulutus lähteittäin ja varakattiloille jäävä öljy.
4. Jakson kustannus: polttoaine (lähteittäin rekisterin hinnoin) ja käyttökulut miinus sähkön arvo havaitulla tuntihinnalla. Puuttuva hinta raportoidaan tasapainopisteenä.

## 5. Hypoteesit

**T3.** Varanto-ohjaus tuottaa jaksolla vähintään kolminkertaisesti moottorisähköä hintaohjaukseen verrattuna, kun oma CH₄-kapasiteetti on 50 GWh, SG-moottorit ja ei ostotäydennystä. Kumoutuu, jos suhde on alle 1,5. Väli raportoidaan ratkaisemattomana. (S2:n väitteen muoto ilman tuontirajaa: varanto säästää polttoaineen tuontijaksolle.)

**T4.** DF-moottoreilla ja 10 GWh:n öljyvarastolla tarvittava oma CH₄-kapasiteetti, jolla moottorit käyvät vähintään 80 % jakson tunneista varanto-ohjauksella, on enintään puolet SG-moottoreiden vastaavasta. Kumoutuu, jos se on yli puolet.

## 6. Rajaukset

Öljyvaraston koko ja LNG-toimitusten saatavuus kriisissä ovat oletuksia. DF-moottorin pääoma ja hyötysuhde rekisteristä. Kysyntä mallinnettu. Ajetaan vasta, kun mittarin 1 hintarekisteri (K-PÄÄTÖS poikkeama 2) on täytetty.
