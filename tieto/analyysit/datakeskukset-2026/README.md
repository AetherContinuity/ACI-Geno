# Datakeskushankkeet, kaasuinfrastruktuuri ja kapasiteettisitoumus (HE 354/2026)

Tutkiva sarja, ei Q-mittaus. Kysymys: miten sisämaan ja kaasu-/LNG-infrastruktuurin lähellä olevien datakeskushankkeiden
asema eroaa, kun yli 10 MW:n datakeskus nousee etusijaryhmään 2 vain 80 %:n kapasiteettisitoumuksella (HE 354/2026 vp, 20 e §)?
Yhteistyötiedoston tehtävä 2:n rinnakkaissarja (`tn-025-scenario-lab/YHTEISTYO-MARKO-CHATGPT-CLAUDE.md`).

- `yva-suodatus-raaka.json`: aci-yva-proxy `?filter=datakesk`, 15.12.2026 06:21 UTC, 19 hanketta / 804 (suodatus nimestä).
- `taulukko.json`: hanke, kunta, kaasuluokka (K verkon alue / L LNG-terminaalin seutu / S ei kaasua), MW, tila, kehittäjä.

| Luokka | Hankkeita | MW ilmoitettu | MW puuttuu |
|---|---|---|---|
| K kaasuverkon alue (pääkaupunkiseutu–Kaakkois-Suomi, Valkeakoski) | 7 | 2 255 | 0 |
| L LNG-terminaalin seutu ilman siirtoverkkoa (Tornio, Pori/Rauma) | 4 | 1 050 | 2 |
| S ei kaasua (Kuopio, Iisalmi, Jyväskylä, Pohjois-Pohjanmaa ym.) | 8 | 1 634–2 030 | 4 |

Ei rakenteilla (todennäköisesti ilman liittymissopimusta, jolloin laki koskee): 14 hanketta, 3 716 MW ilmoitettu,
80 %:n sitoumus olisi noin 2 970 MW.

## Vertailuluvut (tarkistettu 15.12.2026)

| Luku | Lähde | Taso |
|---|---|---|
| Tarve noin 1 000 MW säävarmaa kapasiteettia vuosikymmenen vaihteeseen | Fingrid, johdon katsaus 1.1.–30.9.2026; Fingrid-lehti | ensisijainen |
| Aiempi arvio noin 800 MW uutta säätövoimaa vuoteen 2030 | Fingrid, kehitysnäkymät Q3/2026, s. 13, alaviite 19 → TEM:n fossiilittoman jouston työryhmän loppuraportti | ensisijainen |
| **Toteutuvaksi arvioitu uusi säätövoima vuoteen 2030: "vain muutamia satoja megawatteja"**; joustavaa kapasiteettia rakennetaan sääntelyn tukemana 2030-luvulla | Fingrid, kehitysnäkymät Q3/2026, s. 13 | ensisijainen (ennuste) |
| "Investointipäätöksiä on tehty alle sadasta megawatista" | Keskisuomalainen, pääkirjoitus 27.11.2026 | **toissijainen, ei lähdettä**; ei käytetä |
| Datakeskusten liittymissopimukset lähes 5 GW (nimellisteho), elokuun puoliväli 2026 | Fingrid, kehitysnäkymät Q3/2026 | ensisijainen |

- Aiempi lause "investointipäätöksiä alle 100 MW" (istunto 2.12.2026) palautuu pääkirjoitukseen, ei Fingridiin. Korvattu Fingridin
  omalla ennusteella: muutamia satoja MW vuoteen 2030.
- Lähes 5 GW:n solmitut liittymissopimukset jäävät HE 354/2026:n ulkopuolelle (siirtymäsäännös koskee vain tarjouspyyntöjä ilman
  sopimusta). Sitoumuskysyntä (noin 2 970 MW) koskee siis vain uusia hankkeita, ja se on edelleen moninkertainen Fingridin
  ennustamaan uuteen säätövoimaan (muutamia satoja MW) nähden. [P]

## Rajaukset

- **MW, tila ja kehittäjä ovat datakeskusrekisteri.fi:stä** (yksityinen harrastusrekisteri, alustava). Vain indeksi; jokainen
  luku tarkistettava YVA-asiakirjasta ennen käyttöä. Kuusi hanketta ilman MW-lukua.
- **Kaasuluokka on karkea.** Gasgrid kuvaa verkon ulottuvan pääkaupunkiseudulta Kaakkois-Suomeen; kuntatason ulottuvuus
  merkitty '?' (Nurmijärvi, Vihti, Tuusula, Tervola). Pori ja Tornio ovat verkon ulkopuolisia teollisuusterminaaleja.
- **Kapasiteettisitoumuksen voi täyttää missä tahansa Suomessa** (HE 354/2026: sama tarjousalue). Kaasuluokka ratkaisee vain
  oman tai lähellä sijaitsevan voimalaitoksen edellytykset, ei kelpoisuutta.
- Liittymissopimusten olemassaolo tarkistamatta; "rakenteilla" on oletus.
- Fingridin aluejako (julkaistaan kuukauden kuluessa lain voimaantulosta) puuttuu. Kun se julkaistaan, taulukkoon lisätään
  alue ja pullonkaula.
