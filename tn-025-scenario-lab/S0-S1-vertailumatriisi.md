# TN-025 — S0–S1: Yhteiset käyttötilanteet ja vertailumatriisi

**Tila:** kehitysluonnos 0.1  
**Päiväys:** 2026-12-02  
**Haara:** `s0-tarkistus`  
**Emodokumentti:** [TN-025 — Satama](https://aethercontinuity.org/supplements/tn-025-hiilenkierron-oppimisalusta.html)  
**Perusta:** [S0-baseline](S0-baseline.md), [S0-taseet](S0-balances.md), [S1-syötteet](S1-syotteet.md), [S1:n kolme testiä](S1-kolme-testiä.md).

## 1. Tarkoitus

Tämä tiedosto määrittelee ensimmäisen yhteisen vertailuasetelman. S0 kuvaa Kuopion nykyjärjestelmää ja S1 siihen lisättävää suunniteltua hankekokonaisuutta. Molemmat ajetaan samoilla ulkoisilla olosuhteilla, samalla aikajaksolla ja samoilla laskentasäännöillä.

Vertailukysymys ei ole, onko yksittäinen hanke hyvä tai huono. Kysymys on:

> Mitä sähkö-, lämpö- ja polttoainetaseissa muuttuu, kun S0-järjestelmään lisätään S1:n hankkeet, ja miten muutos käyttäytyy erilaisissa käyttö- ja häiriötilanteissa?

Tämä on mallin määrittely, ei vielä tuntisimulaation tulos. Tuntiprofiileja, verkon rajoja ja useita laitostietoja puuttuu. Puuttuvia arvoja ei korvata keksityillä lähtötiedoilla.

## 2. Vertailtavat kokoonpanot

### S0 — nykyjärjestelmän vertailutaso

S0:n järjestelmäraja on määritelty S0-baseline- ja S0-balances-tiedostoissa. Se sisältää Kuopion Energian nykyisen kaukolämpöjärjestelmän, Haapaniemen tuotannon, sähkökattilan, paikalliset tunnetut polttoainevirrat ja Pitkälahden nykyisen lämpökattilan.

Aikatasot pidetään erillään:

- Vuoden 2024 toteutuneet vuosienergiat ovat historiallinen vertailuaineisto.
- 2.12.2026 käyttötilan laitemuutokset kirjataan erikseen.
- Vuoden 2024 polttoainejakaumaa ei siirretä sellaisenaan vuoden 2026 polttoainekäytöksi. Turve on kevään 2026 jälkeen varapolttoaine.
- Sähköverkon vuoden 2024 huipputeho 121,17 MW on kontekstiarvo, ei kaikkien käyttäjien nykyinen kuormitusprofiili.

S0 ei ole koko Kuopion kaupungin täydellinen sähkö- tai lämpötase.

### S1 — S0 + suunnitellut Mustakorpi- ja VolagHy-kokonaisuudet

S1:n peruskokoonpanoon lisätään:

| Muuttuja | S1-arvo | Tietotila ja tulkinta |
|---|---:|---|
| Mustakorven datakeskus | noin 500 MW sähkötehoa | Suunniteltu nimellisteho; todellinen verkosta otettava tuntikuorma ja vaiheistus puuttuvat |
| VolagHy | noin 250 MW sähkötehoa | Suunniteltu nimellisteho |
| VolagHyn sähkönkulutus | 1 992 GWh/v | Suunniteltu vuosienergia; vastaa noin 227,4 MW vuosikeskitehoa |
| VolagHyn kaukolämpöön suunniteltu lämpö | 640 GWh/v | Suunniteltu vuosienergia; vastaa noin 73,1 MW vuosikeskitehoa |
| Mustakorven VE2-kaasumoottorit | 200 MW sähkötehoa | Suunniteltu tuotantokapasiteetti, polttoaineteho 465–515 MW |
| VE2:n LNG-varasto | noin 1 800 t | Suunniteltu määrä; laskennallinen täyden polttoainetehon kesto noin 49–54 h oletetulla lämpöarvolla |

S1:n 750 MW on Mustakorven ja VolagHyn nimellisten sähkökuormien summa. Se ei ole ennustettu samanaikainen tuntikuorma. VolagHyn 1 992 GWh/v vastaa noin 227,4 MW:n vuosikeskitehoa. Mustakorven 500 MW × 8 760 h = 4 380 GWh/v on vain jatkuvan nimelliskuorman teoreettinen yläraja.

VE2:n 200 MW on nimellistä sähköntuotantokapasiteettia, ei automaattinen tai jatkuva vähennys S1:n kuormasta. YVA-ohjelman alustava käyttöoletus on alle 500 tuntia vuodessa kolmen vuoden liukuvana keskiarvona. Jos 200 MW olisi nettoteho ja täysi teho saavutettaisiin kaikilla käyttötunneilla, vuotuinen sähköntuotanto jäisi alle 100 GWh:n. Käyttörajoite ja LNG-varaston yhtäjaksoinen kesto ovat eri asioita.

### S1:n ulkopuoliset lisävalinnat

Näitä ei sisällytetä S1:n perusvertailuun ilman erillistä kytkintä:

- Pienydinvoimala, enintään 150 MW lämpöä: erillinen lämpöjärjestelmän herkkyysvaihtoehto.
- Kasvihuone Mustakorven hukkalämmön vastaanottajana: käyttäjän esittämä hypoteettinen vaihtoehto (H), ei vahvistettu hanke.
- Sataman metanointi, elektrolyysi ja Kiuruveden CO₂: erillinen polttoaineketjun skenaariokokonaisuus; Kiuruveden CO₂:ta ei käsitellä vapaana syötteenä ilman ostaja- ja toimitusnäyttöä.
- Haapaniemi 2:n käyttöiän jatko: erillinen S0:n ja S1:n kanssa yhdisteltävä vaihtoehto, ei oletusarvoinen toteuma.

## 3. Yhteiset ulkoiset käyttötilanteet

Vertailu tehdään ensin neljällä käyttötilanteella. S0 ja S1 käyttävät kussakin tapauksessa samaa ulkoista sää-, kysyntä-, hinta- ja verkkotilannetta.

| ID | Käyttötilanne | Tarkastelujakso | Ulkoiset ehdot |
|---|---|---|---|
| E0 | Tavanomainen käyttövuosi | 8 760 tuntia | Tavanomaisen vuoden sähkökuorma, tuuli- ja muu tuotanto, kaukolämmön kysyntä, markkinahinnat ja polttoaineiden toimitukset |
| E1 | Kylmä ja vähätuulinen talvijakso | 168 tuntia (7 vrk) | Korkea sähkö- ja lämpökuorma, vähäinen tuulituotanto, kylmyyden vaikutus tuotantoon ja mahdollinen tuonnin niukkuus |
| E2 | Sähkön tuonnin häiriö | 168 tuntia (7 vrk) | Sähkön siirtoyhteyksien tuonti rajoittuu määriteltyyn tasoon; kotimaisen tuotannon, jouston ja kuormien vaikutus näkyy |
| E3 | Kesän sähköylijäämä ja pieni lämpökuorma | 168 tuntia (7 vrk) | Runsas sähköntuotanto / halvat tunnit, pieni kaukolämmön kysyntä ja mahdollinen lämmön tarjonnan ylitys |

168 tuntia on vertailujakson tekninen rajaus, ei väite häiriön tai säätilan tyypillisestä kestosta. E1–E3:n ajanjaksot valitaan mahdollisuuksien mukaan todellisista sää- ja käyttöaineistoista. Jos käytetään synteettistä jaksoa, se merkitään erikseen hypoteesiksi.

### E2:n kaksi alitapausta

Sähkön tuontihäiriötä ei yhdistetä automaattisesti LNG:n tai muun tuontipolttoaineen häiriöön.

- **E2a — sähköntuonnin häiriö:** sähkön tuonti rajoittuu, mutta polttoaineiden toimitusketjut toimivat normaalisti.
- **E2b — yhteishäiriö:** sähkön tuonti ja LNG:n täydennys/toimitus häiriintyvät samanaikaisesti.

E2b on erillinen ankarampi stressitesti. Sen todennäköisyyttä ei oleteta.

## 4. Laskennan yhteiset säännöt

1. **Sama ulkoinen aikasarja:** S0:n ja S1:n sää, peruskuorma, tuuli, aurinko, tuontiraja, hinnat ja kaukolämmön kysyntä ovat samat.
2. **Sama aikaleima:** kaikki tehoarvot kohdistetaan samoihin tunteihin. Vuosienergiaa ei käytetä tuntitehon korvikkeena.
3. **Sama järjestelmäraja:** paikallinen jakeluverkko, kantaverkko, kaukolämpöverkko ja hankkeiden omat liittymät erotetaan. Eri rajojen MW-lukuja ei summata suoraan.
4. **Nettoteho ennen vertailua:** tuotannon omakäyttö, apulaitteet, lämpöpumput ja muut lisäkuormat huomioidaan, kun tiedot ovat saatavilla.
5. **Käyttörajat näkyviin:** VE2:n alle 500 h/v YVA-oletus, käynnistysajat, minimikuormat ja käytettävyys ovat erillisiä parametreja.
6. **Lämpö on vastaanottajan rajoittamaa:** lämpöhyötyä ei synny pelkästä lähteen nimellistehosta. Talteenotto, lämpötilataso, lämpöpumput, siirto ja kysyntä on kaikki huomioitava.
7. **Polttoaineen varasto ei ole toimitusvarmuus:** alkuvarasto, käyttökelpoinen määrä, kulutus, toimitusaika ja täydennysreitti kirjataan erikseen.
8. **Ei kaksoislaskentaa:** sama sähkö, lämpö, biokaasu tai CO₂-virta ei voi esiintyä kahdessa käyttökohteessa samanaikaisesti.
9. **Tuntematon pysyy tuntemattomana:** puuttuva syöte tuottaa tulokseen tiedon “ei laskettavissa”, ei nollaa eikä oletettua keskiarvoa.
10. **Ei yhtä kokonaispistemäärää:** toimitusvarmuus, kustannukset, jousto, polttoaineiden kotimaisuus ja hiilen kierto raportoidaan erillisinä ulottuvuuksina.

## 5. Neljän käyttötilanteen vertailumatriisi

Jokaisessa solussa S0 ja S1 lasketaan sama suure. Erotus on S1 − S0. Jos lähtötieto puuttuu, tulos merkitään avoimeksi.

| Käyttötilanne | Sähkö | Lämpö | Polttoaine |
|---|---|---|---|
| E0 Tavanomainen vuosi | Vuotuinen sähkönkulutus ja -tuotanto; ostot/myynnit; huipputeho; VE2:n käyttö ja vuosienergia | Vuotuinen tuotanto ja vastaanotettu lämpö lähteittäin; syrjäytyvä tuotanto; kesäylijäämä | Polttoaineiden vuosikulutus ja alkuperä; VE2:n LNG-kulutus; varastojen loppusaldo |
| E1 Kylmä/vähätuulinen 7 vrk | Kriittisen tunnin teho; tuonnin tarve; käytettävissä oleva kotimainen nettoteho; mahdollinen kuormajousto | Tuntikohtainen huipputeho; Haapaniemen ja varalaitteiden käyttö; sähkökattilan käytön mahdollisuus; hukkalämmön talteenoton vaikutus | 7 vrk:n polttoainekulutus; puupolttoaineiden toimitus ja varastot; LNG:n kulutus ja jäljellä oleva käyttöaika |
| E2a Sähköntuonnin häiriö 7 vrk | Tuontirajan mukainen tehovaje/ylijäämä; kuormien leikkaustarve; VE2:n tosiasiallinen käytettävyys; VolagHyn jousto vain todennetuilla ehdoilla | Sähkökattilan sähköriippuvuus; lämpökuorman kattaminen polttoaineilla; lämpöakun todellinen purkukesto | Kotimaisen polttoaineen riittävyys; LNG-varaston käyttö ja toimitusketju; polttoaineen loppumisaika |
| E2b Sähkö + LNG -yhteishäiriö 7 vrk | E2a:n lisäksi VE2:n polttoainerajoitteen vaikutus; 200 MW ei ole käytettävissä ilman polttoainetta | Lämpöjärjestelmän riippuvuus sähköstä ja tuontipolttoaineista; varalämmön käyttö | LNG-varaston käyttökelpoinen määrä, kulutus ja täydennys; muut tuontipolttoaineet erikseen |
| E3 Kesäylijäämä 7 vrk | Halpojen tuntien määrä; VolagHyn todellinen joustopotentiaali; sähkökattilan ja muiden kuormien ajoitus; mahdollinen vienti | Kaukolämmön pieni kysyntä; VolagHyn ja Mustakorven tarjotun lämmön vastaanotto; syrjäytyvä tuotanto ja hylätty lämpö | Polttoaineen säästö tai kulutus, jos sähkö korvaa polttoainekäyttöä; varastojen lataus/ylläpito |

## 6. Tulostaulukon vakiomuoto

Jokainen ajo tuottaa saman taulukon. Ensimmäinen toteutus voi sisältää avoimia soluja.

| Mittari | S0 | S1 | Muutos S1−S0 | Tietotila |
|---|---:|---:|---:|---|
| Sähkön huipputeho, MW | | | | |
| Sähkön ostotarve / tuonti, MWh | | | | |
| Kattamatta jäävä sähköenergia, MWh | | | | |
| Käytettävissä oleva nettotuotanto kriittisellä tunnilla, MW | | | | |
| Kaukolämmön huipputeho, MWth | | | | |
| Toimitettu lämpö, MWhth | | | | |
| Hylätty / vastaanottamatta jäänyt lämpö, MWhth | | | | |
| Sähkökattilan kulutus, MWh | | | | |
| Polttoainekulutus energiana, MWh | | | | |
| LNG-varaston loppusaldo, t tai MWh | | | | |
| Polttoainevaraston kesto häiriötilanteessa, h/vrk | | | | |
| CO₂:n talteenotto ja käyttö, t | | | | |
| Käyttökustannus, € | | | | |
| Puuttuvat kriittiset syötteet, lukumäärä | | | | |

Mittarit lasketaan vain, kun järjestelmäraja ja lähtötiedot ovat riittävät. Muuten solu merkitään “ei laskettavissa” ja puuttuva tieto nimetään.

## 7. Mitä voidaan jo nyt laskea — ja mitä ei?

### 7.1 Jo laskettavat nimellis- ja vuosirajat

- S1:n Mustakorpi + VolagHy -nimelliskuorma: 750 MW.
- VolagHyn 1 992 GWh/v vastaa noin 227,4 MW:n vuosikeskitehoa.
- Mustakorven 500 MW jatkuvana kuormana vastaisi 4 380 GWh/v; tämä on teoreettinen yläraja.
- S1:n yhdistetty 6 372 GWh/v on ehdollinen summa, jossa Mustakorpi oletetaan jatkuvasti 500 MW:n kuormaksi ja VolagHyn ilmoitettu vuosienergia toteutuu. Se ei ole ennuste.
- VE2:n 200 MW × alle 500 h/v tarkoittaa alle 100 GWh/v, jos 200 MW olisi nettoteho ja täysi teho saavutettaisiin jokaisella käyttötunnilla.
- VE2:n 1 800 tonnin LNG-varasto vastaa oletuksella 13,9 MWh/t noin 25,0 GWh polttoaine-energiaa ja noin 49–54 tuntia täyden polttoainetehon käyttöä.
- VolagHyn 640 GWh/v lämpö vastaa noin 73,1 MW:n vuosikeskitehoa. Se ei osoita tuntikohtaista toimitusta.
- Mustakorven YVA:n 10–20 %:n ehdollinen lämmityskauden hyödyntämisoletus vastaisi 500 MW:n nimelliseen hukkalämpövirtaan sovellettuna 50–100 MWth herkkyysaluetta. Tämä ei ole luvattu toimitusteho.

### 7.2 Ei vielä laskettavissa

- E0:n todelliset tuntikohtaiset S0–S1-sähkötaseet.
- E1:n kylmän ja vähätuulisen jakson kattamaton sähköteho tai energia.
- E2:n tuontihäiriön kesto, jonka S0 tai S1 kestää ilman kuormien leikkaamista.
- E2b:n polttoaineketjujen yhteishäiriön vaikutus.
- E3:n hukkalämmön todellinen vastaanotto ja syrjäytyvä lämpötuotanto.
- S1:n todellinen liittymäteho ja paikallisen verkon pullonkaulat.
- VE2:n tosiasiallinen nettosähköteho, käynnistys- ja käyttöprofiili sekä polttoaineen toimitusvarmuus.
- VolagHyn todellinen sähkö- ja lämpökuorman tuntiprofiili sekä keskeytettävyys.
- Mustakorven hukkalämmön talteenoton sähköntarve, lämpötilataso, siirtokyky ja ulkopuolisen vastaanottajan toteutuminen.
- Polttoainevarastojen riittävyys, koska käyttökelpoisia varastomääriä ja toimitusrytmejä ei ole kattavasti koottu.

## 8. Seuraavat tarvittavat aineistot — tärkeysjärjestyksessä

1. **Kuopion Energian tuntiaineisto:** kaukolämmön kysyntä, Haapaniemen tuotanto yksiköittäin, sähkökattilan käyttö, lämpöakun lataus/purku ja polttoaineiden käyttö.
2. **Sähköjärjestelmän tuntiaineisto:** Kuopion alueen kuorma, tuotanto, tuonti/vienti, siirtorajat ja E1/E2:n todelliset esimerkkijaksot.
3. **Mustakorven sähköliittymä ja kuormaprofiili:** vaiheistus, IT- ja jäähdytyskuorman erottelu, liittymäteho sekä VE2:n oma käyttötarkoitus.
4. **VolagHyn prosessiprofiili:** sähkön minimikuorma, rampit, keskeytyksen sallittu kesto, uudelleenkäynnistys, lämpöprofiili ja sopimusperusteinen jousto.
5. **VE2:n laitos- ja LNG-tiedot:** nettoteho, polttoainekäyrä, käynnistysajat, käyttörajat, käyttökelpoinen varasto, toimitussopimus ja täydennysreitti.
6. **Mustakorven hukkalämmön talteenotto ja siirto:** lämpötilat, lämpöpumput, sähköteho, siirtomatka, liityntä ja vastaanottajan tuntikysyntä. YVA:n yleinen mahdollisuus ei yksilöi vastaanottajaa.
7. **Polttoaineiden toimitusketjut:** Haapaniemen puupolttoaineiden varastot, toimitusrytmit ja kuljetuskapasiteetti; LNG:n ja muiden tuontipolttoaineiden häiriötilanteet.

## 9. Ensimmäisen malliversion hyväksymistestit

Mallia ei pidetä vertailukelpoisena ennen kuin seuraavat testit läpäistään:

- [ ] S0 ja S1 käyttävät täsmälleen samaa E0–E3:n ulkoista aikasarjaa.
- [ ] Vuosienergiaa ei käsitellä kriittisen tunnin tehona.
- [ ] VE2:n alle 500 h/v YVA-oletus rajoittaa vuosikäyttöä, mutta ei poista sen mahdollista hetkellistä tehoa.
- [ ] VE2:n LNG-varaston kesto lasketaan erillään vuotuisesta käyttötuntirajasta.
- [ ] Datakeskuksen varavoimageneraattoreita ei lasketa normaalin markkinakäytön tuotannoksi.
- [ ] Sähkökattila on mukana sekä sähkökuormana että lämpöresurssina; se ei ole sähköntuotantoa.
- [ ] Lämpöhyötyä ei kirjata ilman lähdettä, siirtokykyä ja vastaanottajaa.
- [ ] Kasvihuone esiintyy vain valinnaisena H-luokan hypoteesina.
- [ ] CO₂- ja biokaasuvirtoja ei lasketa kahteen käyttöön.
- [ ] Puuttuva tieto näkyy tuloksessa eikä muutu hiljaisesti nollaksi.

## 10. Ensimmäinen päätelmä

Nykyisillä tiedoilla voidaan tehdä nimellistehojen, vuosienergioiden ja polttoainevaraston rajalaskelmia. Niillä voidaan tunnistaa mittakaava ja keskeiset riippuvuudet, mutta ei vielä ratkaista, miten S0 ja S1 selviytyvät kylmästä talvijaksosta tai pitkästä tuontihäiriöstä.

Ensimmäisen varsinaisen simulointiajon edellytys on tuntiaineiston ja liittymärajojen kokoaminen. Siihen asti tämän tiedoston tehtävä on lukita vertailun säännöt: samat ulkoiset olosuhteet, samat järjestelmärajat, erilliset sähkö-, lämpö- ja polttoainetaseet sekä näkyvä epävarmuus.

---

**Seuraava versio:** kun ensimmäinen yhteinen tuntiaineisto on saatavilla, lisätään E0–E3:n numeeriset aikasarjat ja lasketaan S0/S1-rinnakkaisajot. Tämän dokumentin taulukoita ei täytetä näennäisen tarkkuuden vuoksi.
