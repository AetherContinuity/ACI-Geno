# TN-025 S1 — Kuopion kaukolämmön tuotantorekisteri

**Versio:** luonnos 0.1  
**Päiväys:** 2026-12-03  
**Tila:** katselmointiin; ei vielä S1:n aktiivinen laskentasyöte  
**Rajaus:** Kuopion Energian tuotanto ja varastointi. Rekisteri ei ole laitosten käyttövarmuustodistus eikä tuntikohtainen käytettävyysarvio.

## 1. Mallinnusperiaate

S1 erottaa toisistaan:

1. fyysiset tuotantoyksiköt ja niiden nimelliset lämpötehot (MWth);
2. yksikön käyttöroolin (perustuotanto, säädettävä tuotanto, huippu-/varalämpö, sähkökattila);
3. sähkötehon ja lämpötehon — niitä ei saa yhdistää samaan tehosarakkeeseen;
4. kaukolämpöverkko- tai aluelämpöverkkoryhmän;
5. lämpövaraston energiasisällön (MWh), lataus-/purkaustehon (MW) ja varaustilan;
6. lähteen varmuuden, ajantasaisuuden ja mahdolliset päällekkäisyydet.

Nimellisteho ei ole sama asia kuin kullakin tunnilla käytettävissä oleva teho. Käytettävissä oleva teho tarvitsee erillisen käyttötila-/saatavuustiedon. Puuttuva tieto merkitään tuntemattomaksi; sitä ei korvata oletusarvolla.

## 2. Tuotantorekisteri — varmennetut tai lähteistetyt rivit

| Tunnus | Laitos / yksikkö | Lukumäärä × yksikköteho | Yhteensä MWth | Polttoaine / energialähde | Rooli ja tila | Verkkoryhmä | Näyttö / huomio |
|---|---|---:|---:|---|---|---|---|
| KE-HC-ILOH | Iloharjun lämpökeskus | 2 × 40 | 80 | kevyt polttoöljy | huippu-/varalämpö; käytettävyys tunneittain tuntematon | keskusverkko | O, operaattorin nykyinen laitossivu |
| KE-HC-JYNK | Jynkän lämpökeskus | 2 × 12 | 24 | kevyt polttoöljy | huippu-/varalämpö; käytettävyys tuntematon | keskusverkko | O, operaattorin nykyinen laitossivu |
| KE-HC-NIIR | Niiralan lämpökeskus | 2 × 40 | 80 | kevyt polttoöljy | huippu-/varalämpö; käytettävyys tuntematon | keskusverkko | O, operaattorin nykyinen laitossivu |
| KE-HC-PITK-LFG | Pitkälahden lämpökeskuksen kaatopaikkakaasukattila | 1 × 3 | 3 | kaatopaikkakaasu | lämpökeskuksen yksikkö; tuntikäytettävyys tuntematon | keskusverkko | O, operaattorin nykyinen laitossivu |
| KE-HC-PÄIV | Päivärannan lämpökeskus | 2 × 12 | 24 | kevyt polttoöljy | huippu-/varalämpö; käytettävyys tuntematon | keskusverkko | O, operaattorin nykyinen laitossivu |
| KE-HC-RAUT | Rautaniemen lämpökeskus | 1 × 40 | 40 | kevyt polttoöljy | huippu-/varalämpö; käytettävyys tuntematon | keskusverkko | O, operaattorin nykyinen laitossivu |
| KE-HC-SAAR | Saarijärven lämpökeskus | 1 × 40 | 40 | kevyt polttoöljy | huippu-/varalämpö; käytettävyys tuntematon | keskusverkko | O, operaattorin nykyinen laitossivu |
| KE-MOB-KELL | Kelloniemen siirrettävä lämpökeskus | 2 × 3,7 | 7,4 | kevyt polttoöljy | siirrettävä varayksikkö; sijoitus/kytkentä ja saatavuus tuntikohtaisesti tuntematon | keskusverkko (operaattorin luokitus tarkistettava) | O, operaattorin nykyinen laitossivu |
| KE-MOB-NEUL | Neulamäen siirrettävä lämpökeskus | 1 × 3,7 | 3,7 | kevyt polttoöljy | siirrettävä varayksikkö; sijoitus/kytkentä ja saatavuus tuntikohtaisesti tuntematon | keskusverkko (operaattorin luokitus tarkistettava) | O, operaattorin nykyinen laitossivu |
| KE-PITK-BIO | Pitkälahden uusi biokaasukattila | ilmoitettu 3–4 MW | 3–4 | Gasumin toimittama biokaasu | moottorivoimalaitoksen sähköntuotanto päättyi 31.5.2026; uusi kattilalaitos hankittu/asennus ilmoitettu kesäkuulle 2026; käyttöönoton toteutunut tila tarkistettava | keskusverkko | O hankintaa ja suunniteltua tehoa koskevalle tiedolle; käyttöönotto ei vahvistu tiedotteesta |
| KE-HAAP-EB | Haapaniemen sähkökattila | 1 × 60 | 60 | sähkö | sähkökattila; vastaanotettu 10.6.2026; kaupallisen/teknisen käyttöönoton tila tarkistettava | keskusverkko | O vastaanotolle ja nimellisteholle S1-syötteissä [L38][L39] |

**Lämpökeskusten summa:** 362,1 MWth (Iloharju, Jynkkä, Niirala, Pitkälahden 3 MW kaatopaikkakaasukattila, Päiväranta, Rautaniemi, Saarijärvi sekä kaksi siirrettävää keskusta). Summa on operaattorin sivulla lueteltujen yksikkötehojen aritmeettinen summa; se ei ole yhden tunnin taattu käytettävissä oleva kapasiteetti.

**Erilliset lisäykset:** Pitkälahden uusi 3–4 MW biokaasukattila ja Haapaniemen 60 MW sähkökattila eivät sisälly yllä olevaan 362,1 MW:n lämpökeskussummaan. Niiden lisääminen järjestelmän nimellistehojen summaksi ei silti kerro samanaikaisesti käytettävissä olevaa tuotantotehoa.

## 3. Haapaniemen CHP — laitoskohtaiset arvot ja laitosalueen huipputeho erotettava

Kuopion Energian vuoden 2025 vastuullisuusraportin mukaan noin 98 % yhtiön lämmöntuotannosta tulee Haapaniemestä. Operaattori ilmoittaa 12.3.2025 julkaistussa tiedotteessaan Haapaniemen voimalaitoksen nykyiseksi kaukolämmön huipputehoksi **300 MW**. Tämä on nyt lähteistetty laitosalueen huipputeholuku, ei mielivaltainen S1:n vertailuraja. Se ei kuitenkaan yksin kerro kummankaan yksikön tuntikohtaista käytettävissä olevaa tehoa, minimikuormaa tai käytettävyyttä.

Julkisissa vanhemmissa aineistoissa yksikkökohtaiset luvut poikkeavat toisistaan ja niiden määrittelyt vaihtelevat. Kuopion kaupungin energiankäytön selvityksessä Haapaniemi 2:lle ilmoitetaan 200 MW lämpötehoa ja savukaasupesurin lämmöntalteenotolle lisäksi 50 MW; Haapaniemi 3:lle ilmoitetaan 110 MW lämpötehoa. Vuoden 2018 ympäristölupalausunnossa yksiköiden polttoainetehoiksi ilmoitetaan HP2 245 MW ja HP3 159 MW. Nämä ovat historiallisia lähdetietoja, eivät sellaisenaan vuoden 2026 käyttöarvoja. Niitä ei pidä summata eikä rinnastaa suoraan operaattorin vuonna 2025 ilmoittamaan 300 MW:n laitosalueen huipputehoon.

S1:n aiempi `chp_mw=250.0` ei siten ole automaattisesti Haapaniemen koko CHP-tuotannon kapasiteetti. Sen alkuperä ja fysikaalinen tulkinta on tarkistettava. Rekisteriin kirjataan erikseen operaattorin ilmoittama laitosalueen 300 MW huipputeho sekä historialliset yksikköarvot lähteineen; aktiiviset yksikkökohtaiset dispatch-rajat jäävät avoimiksi, kunnes operaattorin ajantasainen tieto saadaan.

Tarvittavat erilliset kentät Haapaniemen kummallekin yksikölle:
- sähköteho MW_e;
- lämpöteho MW_th;
- polttoaineteho MW_fuel;
- tekninen minimi- ja maksimikuorma;
- lämpö-/sähkö-suhde kuormitusalueen funktiona;
- käynnistys- ja alasajoajat;
- polttoainekohtaiset rajoitteet;
- huolto- ja vikatilojen saatavuus.

## 4. Pitkälahden päällekkäisyystarkastus

Pitkälahdessa on erotettava vähintään kaksi fyysistä tuotantokokonaisuutta:

- lämpökeskuksen 3 MW kaatopaikkakaasukattila, joka sisältyy operaattorin lämpökeskusluettelon 362,1 MW:n summaan;
- erillisen moottorivoimalaitoksen biokaasun hyödyntämistä jatkava uusi 3–4 MW kattilalaitos, josta Kuopion Energia tiedotti 1.6.2026 moottorivoimalaitoksen sähköntuotannon päättyessä.

Operaattorin lähteet kuvaavat nämä eri laitoksina ja eri kaasulähteinä. Siksi uusi 3–4 MW yksikkö kirjataan erilliseksi riviksi eikä sitä sulauteta 3 MW:n kaatopaikkakaasukattilaan. Sen sijaan käyttöönoton toteutunut päivämäärä ja tekninen kytkentä on vielä vahvistettava. Jos myöhempi dokumentaatio osoittaa laitosidentiteetin tai kapasiteettitiedon päällekkäiseksi, rekisteri korjataan lähteen perusteella.

## 5. Verkostotopologia

| Verkkoryhmä | Tämän rekisterin käsittely | Tietotaso |
|---|---|---|
| Kuopion keskeinen kaukolämpöverkko | Haapaniemi, Pitkälahti ja kaupungin lämpökeskukset mallinnetaan samaan verkostoryhmään, mutta yksikkökohtaiset siirtorajoitteet jätetään avoimiksi | operaattorin mukaan yli 500 km; yksityiskohtaisia hydraulisia rajoja ei ole käytettävissä |
| Vehmersalmen aluelämpöverkko | erillinen verkkoryhmä; ei yhdistetä keskusverkon tuotantoon ilman siirtoyhteyden näyttöä | vanha Kuopion kaupungin selvitys tunnistaa erilliseksi |
| Riistaveden aluelämpöverkko | erillinen verkkoryhmä; ei yhdistetä keskusverkon tuotantoon ilman siirtoyhteyden näyttöä | vanha Kuopion kaupungin selvitys tunnistaa erilliseksi |
| Melalahti | historiallinen erillisen aluelämpöverkon maininta; nykyinen tila ja omistaja/tuottaja tarkistettava ennen mallinnusta | vanha opinnäytetyö, ei nykytilan vahvistus |

Keskusverkon yli 500 km pituus ei todista, että jokainen tuotantoyksikkö voisi syöttää jokaista kuormitussolmua rajattomasti. S1:n ensimmäisessä vaiheessa voidaan käyttää yhtä keskusverkon tasetta, mutta paikallisverkot pidetään erillisinä. Myöhemmässä vaiheessa tarvitaan alue-/solmukohtainen kuorma ja tuotannon siirtokyky.

## 6. Kaukolämpöakku

| Parametri | Arvo | Luokka | Huomio |
|---|---:|---|---|
| Tilavuus | 15 000 m³ | S | toissijainen tekninen lähde |
| Ilmoitettu energiasisältö | 800 MWh | S | lähde ei yksin riitä vahvistamaan käytettävissä olevaa nettoenergiaa kaikissa käyttötiloissa |
| Latausteho | 85 MW | S | varmennettava operaattorilta |
| Purkausteho | 85 MW | S | varmennettava operaattorilta |
| Varaustila S1-ajon alussa | tuntematon | ? | ei saa asettaa automaattisesti täydeksi |
| Lataus-/purkaushyötysuhde | tuntematon | ? | ei oletusarvoa ilman lähdettä |
| Seisontahäviö | tuntematon | ? | ei oletusarvoa ilman lähdettä |
| Varaajan lämpötilarajat ja käyttökelpoinen lämpötilaero | osittain raportoitu, ei vielä malliparametri | S/? | ensisijainen vahvistus tarvitaan |

800 MWh / 85 MW = noin 9,4 tuntia on vain teoreettinen täyden energiasisällön purkausaika nimellisteholla. Se ei ole käyttövarmuuslupaus: todellinen kesto riippuu varaustilasta, lämpötilarajoista, tehorajoista ja häviöistä.

Tuntitaseeseen lisätään myöhemmin varaston tila:
`E[t+1] = E[t] + eta_charge * P_charge[t] * dt - P_discharge[t] * dt / eta_discharge - loss[t]`
ja rajoitteet `0 <= E[t] <= E_max`, `0 <= P_charge[t] <= P_charge_max`, `0 <= P_discharge[t] <= P_discharge_max`. Tuntemattomia hyötysuhteita tai häviöitä ei kovakoodata; ne pysyvät parametreina, joiden arvot vaativat lähteen tai erikseen merkityn herkkyystarkastelun.

## 7. S1:n korjausvaatimukset ennen tuotantokapasiteettia koskevia johtopäätöksiä

1. Säilytä `300 MW` Haapaniemen voimalaitoksen operaattorin ilmoittamana nykyisenä kaukolämmön huipputehona (tiedote 12.3.2025). Älä kuitenkaan käsittele sitä jokaisen tunnin käytettävissä olevana tuotantotehona tai yksittäisen kattilan teholukuna.
2. Älä tulkitse 374,7 MW:n mallinnettua kysyntähuippua mitatuksi huipuksi tai suoraan kapasiteettivaatimukseksi. Se on mallin lämpötilapohjaisen kysyntäkäyrän tulos. Sen 74,7 MW:n ero Haapaniemen ilmoitettuun 300 MW:n huipputehoon on kuitenkin selvitettävä järjestelmärajojen, muiden lämpökeskusten, varaston, kuormaprofiilin ja kysyntäkäyrän kalibroinnin kautta — eroa ei saa kuitata eikä nimetä kapasiteettivajeeksi ilman tuntitasetta.
3. Älä vertaa kysyntähuippua suoraan 362,1 MW:n lämpökeskussummaan: summa sisältää huippu-/varayksiköitä eikä Haapaniemen CHP:tä tai uutta Pitkälahden biokaasukattilaa.
4. Älä lisää lämpövarastoa tuotantotehoon. Varasto siirtää lämpöä ajassa; se ei ole primäärinen energialähde.
5. Älä anna varastolle täyttä alkutilaa ilman eksplisiittistä skenaario-oletusta.
6. Kuopion Energia ilmoittaa sähkökattilan sähkötehoksi enintään 60 MW ja vastaavaksi lämpötehoksi 60 MW. S1 voi käyttää tätä nimellistä 1:1-muunnosta lähteistettynä arvona, mutta tuntikäyttö riippuu sähköverkon ja laitoksen käyttörajoista.
7. Lisää lähde- ja aikaleimakentät jokaiseen yksikköön. Kapasiteettia, polttoainetta, verkkoryhmää tai käyttötilaa koskeva muutos ei saa ylikirjoittaa aiempaa tietoa jälkiä jättämättä.

## 8. Lähteet

1. Kuopion Energia, [Voimalaitokset ja lämpökeskukset](https://www.kuopionenergia.fi/yritys/tuotanto-ja-jakelu/voimalaitokset-ja-lampokeskukset/) — nykyinen laitosten luettelo, yksikkömäärät, tehot ja polttoaineet.
2. Kuopion Energia, [Pitkälahden sähköntuotanto päättyy – biokaasun hyödyntäminen jatkuu kaukolämmössä](https://www.kuopionenergia.fi/ajankohtaista/pitkalahden-sahkontuotanto-paattyy-biokaasun-hyodyntaminen-jatkuu-kaukolammossa/), 1.6.2026 — moottorivoimalaitoksen sähköntuotannon päättyminen ja uuden 3–4 MW biokaasukattilan hankinta.
3. Kuopion Energia, [Vastuullisuusraportti 2025](https://www.kuopionenergia.fi/wp-content/uploads/2026/05/KuopionEnergia-vastuullisuusraportti_2025.pdf) — Haapaniemen noin 98 % osuus lämmöntuotannosta sekä Pitkälahden laitosten erottelu.
4. Kuopion Energia, [Kaukolämpöverkosto](https://www.kuopionenergia.fi/yritys/tuotanto-ja-jakelu/kaukolampoverkosto/) — keskusverkon yli 500 km laajuus.
5. Kuopion kaupunki, [Energiatehokkuussopimuksen raportointi / Kuopion energiankäyttö](https://www.kuopio.fi/uploads/2023/06/uekk_kuopio_2018.pdf) — historiallinen kuvaus keskusverkosta ja erillisistä Vehmersalmen ja Riistaveden aluelämpöverkoista; ei nykytilan kapasiteettilähde.
6. Heikkinen, Savonia-opinnäytetyö (2019), [Kaukolämmitys Kuopiossa](https://www.theseus.fi/bitstream/handle/10024/315108/Heikkinen_Kaisa.pdf?sequence=2) — historiallinen maininta Vehmersalmen ja Melalahden erillisistä alueverkoista; nykytila tarkistettava.
7. Lämpö kiertoon, [Kuopion Energia varastoi lämpöä veteen](https://lampokiertoon.fi/kuopion-energia-varastoi-lampoa-veteen/) — toissijainen lähde kaukolämpöakun 15 000 m³, 800 MWh, 85 MW lataus-/purkaustehon, keskimääräisen 13 500 m³ vesimäärän, 75–98 °C veden ja enintään 500 l/s virtauksen tiedoille; operaattorin ensisijainen vahvistus puuttuu.
8. Kuopion Energia, [Kaukolämpöä sähköllä ensi vuonna – joustavasti polttoaineita säästäen](https://www.kuopionenergia.fi/ajankohtaista/kaukolampoa-sahkolla-ensi-vuonna-joustavasti-polttoaineita-saastaen/), 12.3.2025 — Haapaniemen voimalaitoksen nykyiseksi kaukolämmön huipputehoksi ilmoitetaan 300 MW; sähkökattilan enimmäisteho 60 MW sähköä ja 60 MW lämpöä.
9. Kuopion kaupunki, [Energiatehokkuussopimuksen raportointi / Kuopion energiankäyttö](https://www.kuopio.fi/uploads/2023/06/uekk_kuopio_2018.pdf) — historialliset Haapaniemi 2/3 -lämpötehot; eivät ole vuoden 2026 käyttöarvoja.
10. Kuopion kaupunki, [Ympäristö- ja rakennuslautakunnan lausunto Haapaniemen ympäristöluvasta](https://publish.kuopio.fi/kokous/2018523479-3.PDF), 15.11.2018 — HP2:n ja HP3:n tuolloin ilmoitetut polttoainetehot; historiallinen lupatieto.

## 9. Avoimet tarkistukset

- Haapaniemi 2:n ja 3:n nykyiset erilliset MWth/MWe/MWfuel-arvot, minimi-/maksimikuormat ja CHP-käyrät; erityisesti 300 MW laitosalueen huipputehon ja historiallisten yksikköarvojen suhde.
- Haapaniemen 60 MW sähkökattilan käyttöönotto, hyötysuhde ja sähköverkon tehorajoite.
- Pitkälahden uuden biokaasukattilan käyttöönoton toteutunut päivämäärä, teho ja verkkokytkentä.
- Kaukolämpöakun tekniset rajat ja varaustilan mittaus-/ohjauslogiikka ensisijaisesta lähteestä.
- Keskusverkon lämpökeskusten todelliset tuntikohtaiset käytettävyydet, polttoainevarastot ja käynnistysrajoitteet.
- Vehmersalmen, Riistaveden ja mahdollisen Melalahden aluelämpöverkkojen nykytila ja tuotantoyksiköt.

**Päätössääntö:** tätä rekisteriä ei oteta S1:n laskennan aktiiviseksi tuotantokapasiteetiksi ennen kuin avoimet kentät on joko lähteistetty tai merkitty eksplisiittisesti tuntemattomiksi ja mallin rajaukset hyväksytty.
