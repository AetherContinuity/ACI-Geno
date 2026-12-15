# TN-025 — Skenaariolaboratorio
## Rekisteri ja mallin kehityspohja

**Tila:** kehitysluonnos 0.1  
**Päiväys:** 2026-12-02  
**Emodokumentti:** [TN-025 — Satama](https://aethercontinuity.org/supplements/tn-025-hiilenkierron-oppimisalusta.html)  
**Tarkoitus:** koota TN-025:n nykyiset skenaariomaiset laskelmat ja vertailut yhteen auditoitavaan rakenteeseen. Tämä tiedosto ei ole ennuste eikä investointien kannattavuusarvio.

---

## 1. Periaate

Skenaariomalli vastaa kysymykseen:

> Mitä annetuista hankkeista, kapasiteeteista, käyttöehdoista ja ulkoisista olosuhteista seuraa sähkö-, lämpö-, polttoaine-, CO₂- ja kustannustaseisiin?

Malli ei ennusta hankkeiden toteutumista. Se ei anna hankkeille hyötypisteitä niiden olemassaolon perusteella. Hankkeen vaikutus riippuu sen käyttöehdoista, sijainnista, ajoituksesta, sopimuksista ja muiden järjestelmän osien tilasta.

Jokaisessa ajossa erotetaan:
- **teho** (MW): hetkellinen tuotanto, kulutus, lataus- tai purkukyky;
- **energia** (MWh/GWh): määrä valitulla aikavälillä;
- **kesto** (h/vrk): kuinka kauan tehoa voidaan ylläpitää;
- **käytettävyys ja toimitusvarmuus**: onko kapasiteetti todella käytettävissä tarkasteluhetkellä;
- **vuosienergia**: ei yksin osoita kykyä vastata talven kriittiseen tuntiin.

Kaikki tulokset ovat ehdollisia syötteille. Puuttuvaa tietoa ei korvata hiljaisella oletuksella.

## 2. Skenaarioiden tila- ja alkuperäluokat

Jokainen syöte merkitään yhdellä seuraavista luokista:

| Tunnus | Luokka | Merkitys |
|---|---|---|
| O | Toteutunut | Mitattu tai toiminnassa oleva arvo, aikaleima ja lähde kirjattu |
| P | Päätetty / sitova | Päätös tai sopimus on olemassa; toteutuminen voi silti olla kesken |
| S | Suunniteltu | Hankesuunnitelma, YVA tai julkistettu kapasiteetti |
| A | Arvio | Lähteistetty arvio tai laskennallinen johdannainen |
| H | Hypoteesi | Testattava oletus, ei näyttö |
| ? | Avoin | Tieto puuttuu tai lähteet ovat ristiriidassa |

Luokka kuvaa tiedon asemaa, ei sen todennäköisyyttä. Jokaisella numeerisella syötteellä on oltava yksikkö, aikaleima, lähde, luokka ja mahdollinen muunnoskaava.

## 3. Alustava skenaariorekisteri

Tunnukset ovat työskentelytunnuksia. Skenaariot eivät vielä ole laskennallisesti valmiita.

| ID | Kokoonpano / kysymys | Keskeinen testattava vaikutus | Tila |
|---|---|---|---|
| S0 | Nykyjärjestelmän vertailutaso | Lähtötilan sähkö- ja lämpötase sekä käytössä oleva kapasiteetti | Määriteltävä aikaleimattu baseline |
| S1 | Mustakorpi 500 MW; kaasumoottorivaihtoehto 200 MW | Datakeskuksen lisäkuorma suhteessa erikseen markkinaehtoiseen kaasutuotantoon | Hankesuunnitelman mukainen, ei toteutunut |
| S2 | Mustakorven hukkalämmön hyödyntämisvaihtoehdot | YVA:ssa kuvattu ulkopuolisen vastaanottajan mahdollisuus; talteenoton, lämpöpumppujen ja lämpönielujen yhteensopivuus | YVA:n yleinen mahdollisuus on lähteistetty; vastaanottajaa tai toimitusratkaisua ei ole tässä vahvistettu |
| S3 | Mustakorpi + VolagHy | Sähkön lisäkuorma, kuormajouston ehdot ja lämmön yhteisvaikutus | Molemmat suunniteltuja hankkeita |
| S4 | Mustakorpi + pienydinvoima | Tasaisen lämmöntuotannon vaikutus kaukolämpöön ja datakeskuksen hukkalämmön vastaanottoon | YVA-/hankeskenaario; lämpötehot erotettava sähkötehoista |
| S5 | Satama: biokaasu/CO₂, elektrolyysi, metanointi, varasto ja moottorit | Polttoaineketjun energia-, teho-, kesto- ja vaihtoehtoiskustannus | Osittain laskettu; lähteiden saatavuus ja sopimukset avoinna |
| S6 | Haapaniemi 2:n käyttöiän jatko | Voiko olemassa oleva CHP täyttää saman toimitusvelvoitteen halvemmalla kuin uusi ratkaisu? | TN-025 § 05:n vertailuvaihtoehto; kustannus- ja käytettävyystiedot puuttuvat |

Skenaarioita voi yhdistellä. Esimerkiksi S1+S4 ei ole uusi pysyvä skenaario-ID, vaan S1:n ja S4:n hankekytkimien yhdistelmä. Rekisteriin tallennetaan aina täsmällinen kokoonpano, ei vain otsikko.

### 3.1 Haapaniemi 2:n tila käsitellään erillisenä muuttujana

Vähintään seuraavat vaihtoehdot:
- HPN2-A: poistuu ilmoitetun aikataulun mukaisesti;
- HPN2-B: käyttöikää jatketaan määritellyllä ajalla ja kustannuksella;
- HPN2-C: käytettävissä vain rajatulla teholla tai rajatuilla käyttöjaksoilla.

Jatkamista ei oleteta mahdolliseksi ilman teknistä käyttöikäarviota, investointitarvetta, päästö- ja polttoaine-ehtoja sekä käytettävyyttä koskevaa lähdettä.

## 4. Ulkoiset olosuhteet

Sama hankekokoonpano ajetaan samoilla ulkoisilla olosuhteilla, jotta tulokset ovat vertailukelpoisia.

| ID | Olosuhde | Mallinnettava rasite |
|---|---|---|
| E0 | Tavanomainen vuosi | Tuntikohtainen kysyntä, tuotanto, hinnat ja lämpökuorma |
| E1 | Kylmä ja vähätuulinen talvijakso | Korkea sähkökuorma, vähäinen tuulituotanto, korkea lämmöntarve ja mahdollisesti rajoittunut tuonti |
| E2 | Pitkittynyt sähkön tuontihäiriö | Siirtoyhteyksien rajoitus sekä tuontipolttoaineiden saatavuus erikseen |
| E3 | Kesän sähköylijäämä | Halvan sähkön jaksot, pieni kaukolämmön tarve ja mahdollinen lämmön ylitarjonta |

E2:ssa sähköntuonnin häiriötä ja kaasun/LNG:n tuontihäiriötä ei niputeta automaattisesti yhdeksi tapahtumaksi. Niitä voidaan testata erikseen ja yhdessä.

## 5. Hankekytkimet ja muuttujat

Käyttöliittymän hankekytkimet eivät yksin riitä. Jokaisella hankkeella on oltava kapasiteetin lisäksi käyttöehtoja kuvaavat parametrit.

### 5.1 Sähkö

- Mustakorven verkosta ottama sähköteho (MW), IT-teho (MW) ja kuormaprofiili.
- VolagHyn sähköteho (MW), vähimmäiskuorma, ylös-/alasajo, sallittu keskeytys ja vuosittainen käyttöaika.
- Kaasumoottoreiden nettosähköteho (MW), käynnistysaika, käytettävyys, polttoaineen kulutus ja käyttörajoitteet.
- Elektrolyysin sähköteho (MW), hyötysuhde, kuormarajat ja käyttöikkuna.
- Sähkökattiloiden ja lämpöpumppujen sähköteho sekä lämpökerroin (COP) olosuhteittain.
- Liittymän tehoraja, mahdollinen joustosopimus ja aktivoinnin ehdot.

### 5.2 Lämpö

Lämpöä ei mallinneta yhtenä jakamattomana lukuna. Vähintään erotetaan:
1. datakeskuksen teknisesti talteen otettavissa oleva lämpö;
2. lämpöpumpun jälkeen kaukolämpöverkkoon toimitettavissa oleva lämpö;
3. erilliseen lämpönieluun toimitettava lämpö; mahdollinen kasvihuone on vain valinnainen hypoteettinen skenaariovaihtoehto;
4. verkon tai paikallisen nielun vastaanottokyky ja tuntikohtainen kysyntä.

Tarvittavat syötteet: lämpötilatasot, virtaamat, lämpöpumppujen COP ja sähköteho, siirtohäviöt, liityntäkapasiteetti, käyttöajat, varastot ja sopimukselliset vastaanottoehdot.

Mustakorven YVA kuvaa mahdollisuuden johtaa hukkalämpöä ulkopuoliselle vastaanottajalle. Se ei yksilöi vastaanottajaa eikä tässä osoita erillisen toimitussuunnitelman olemassaoloa. Kasvihuone on käyttäjän esittämä valinnainen hypoteesi, ei hanketieto. Yleinen tekninen mahdollisuus, erillisen suunnitelman olemassaolo ja laskennallisesti todennettavat arvot pidetään erillään.

### 5.3 Polttoaineet ja hiili

- Biometaanin toteutunut tuotanto, sopimuksilla sidottu määrä ja vapaa määrä erotetaan.
- Samaa biometaanierää ei saa laskea samanaikaisesti liikenteen polttoaineeksi ja sähköntuotannon syötteeksi.
- CO₂-lähteet erotetaan laitoksittain, talteenottokapasiteetin, toteutuneen talteenoton ja sidottujen toimitusten mukaan.
- Mondin CO₂ on VolagHyn suunniteltu raaka-ainevirta; sitä ei lasketa vapaaksi Sataman syötteeksi ilman uutta näyttöä ja sopimusketjua.
- Kiuruveden 17 500 t/v CO₂-talteenotto merkitään rahoitetuksi suunnitelluksi kapasiteetiksi, ei nykyiseksi toteutuneeksi virraksi.
- Metanoinnin sähköntarve, vedyn määrä, metaanisaanto, häviöt ja moottorin hyötysuhde kirjataan erillisinä muuttujina.

### 5.4 Varastot

Jokaisesta varastosta kirjataan:
- energiasisältö (MWh);
- latausteho ja purkuteho (MW);
- hyötysuhde ja häviöt;
- käyttökelpoinen minimi- ja maksimivaranto;
- polttoaineen tai sähkön saatavuus latausjakson aikana;
- varaston sijainti ja verkko-/kuljetusrajoitteet.

## 6. Jokaisen ajon tulosrakenne

Jokainen skenaariokierros tuottaa saman raportin:

1. **Sähkötase:** tuotanto, kulutus, tuonti/vienti, jousto ja kattamatta jäävä energia.
2. **Tehon riittävyys:** kriittisen tunnin teho, luotettava nettoteho, reservi ja mahdollinen tehovaje.
3. **Lämpötase:** lähteet, lämpönielut, lämpöpumppujen sähkö, verkon rajoitteet ja hukkalämpö.
4. **CO₂-tase:** lähteet, talteenotto, sidotut toimitukset, käyttö, vapautuminen ja varastointi.
5. **Polttoainetase:** alkuvarasto, tuotanto, tuonti, kulutus, loppuvarasto ja kesto.
6. **Kustannukset:** investoinnit, käyttö, polttoaine, sähkö, verkko, lämpötulot ja sopimukset; puuttuvat hinnat näytetään avoimina.
7. **Vastuut ja sopimukset:** kuka omistaa, käyttää, toimittaa, vastaanottaa, joustaa ja vastaa häiriötilanteessa.
8. **Herkkyydet ja puuttuva tieto:** mitkä syötteet muuttavat tulosta eniten ja mitkä ratkaisevat vielä tuloksen.

Tulosta ei tiivistetä yhdeksi kokonaispistemääräksi. Mahdolliset tavoitteet (toimitusvarmuus, kustannus, jousto, kotimaisuus ja hiilen kierto) esitetään rinnakkaisina mittareina, ellei painotuksille ole erikseen perusteltua päätössääntöä.

## 7. Nykyisten laskelmien siirto rekisteriin

Ensimmäinen aineistoinventaario TN-025:n v0.3-luonnoksesta:

| Laskelma / väite | Nykyinen tulos | Siirtotapa | Rajoite |
|---|---|---|---|
| 21 kt CO₂ → e-metaani | noin 105 GWh e-metaani | S5:n ylärajan herkkyystapaus | Teoreettinen hiilen hyödyntämisen yläraja |
| 17,5 kt CO₂ → e-metaani | noin 87,5 GWh e-metaani | S5:n rahoitetun suunnittelukapasiteetin tapaus | Ei nykyinen CO₂-virta; käyttötarkoitus ja ostaja avoinna |
| Biometaani ilman uutta CO₂-ketjua | noin 160 GWh polttoainetta; noin 72 GWh sähköä 45 % hyötysuhteella | S5:n perusvertailun syöte, jos tuotanto ja vapaa osuus vahvistetaan | Kapasiteetti ei ole sama kuin toteutunut tai vapaa tuotanto |
| 65 MW sähköä 45 % hyötysuhteella | noin 144 MW polttoainetehoa | S5:n moottorin polttoainetehon vaatimus | Ei sisällä apukulutuksia eikä käytettävyysalennusta |
| 30 MW elektrolyysi, 73 % käyttöaste | noin 192 GWh/v sähkönkulutus | S5:n jatkuvamman käytön tapaus | Käyttöaste oletus |
| 30 MW vain 36 % halvoista varttitunneista | noin 95 GWh/v | S5:n halpojen tuntien tapaus | Hintaraja ja yhden vuoden aineisto |
| 750 MW Mustakorpi + VolagHy | nimellistehojen summa | S1/S3:n nimelliskuorman tarkistus | Ei yhtä kuin toteutuva tai jatkuva kulutus |
| 6,57 TWh/v | 750 MW × 8 760 h | S1/S3:n teoreettinen täyden kuorman yläraja | Ei ennuste eikä kuormaprofiili |

Laskelmien oletukset ja kaavat on säilytettävä. Aiemmin julkaistua arvoa ei muuteta ilman muutosmerkintää ja syyn kirjaamista.

## 8. Kehitysjärjestys

**Vaihe 1 — inventaario**
- Kerätään TN-025:n ja siihen viitattujen ACI-dokumenttien aiemmat skenaariot ja laskelmat.
- Jokaiselle syötteelle lisätään lähde, luokka, aikaleima ja yksikkö.
- Ristiriitaisia arvoja ei yhdistetä keskiarvoksi ilman perustetta.

**Vaihe 2 — deterministinen laskenta**
- Rakennetaan ensin tunti-/jakso- ja vuositasot erikseen.
- Lasketaan sähkö-, lämpö-, polttoaine- ja CO₂-taseet.
- Laskentaketju on luettavissa ja toistettavissa; ei mustan laatikon ennustetta.

**Vaihe 3 — vertailu ja herkkyys**
- Ajetaan sama hankekokoonpano samoilla ulkoisilla olosuhteilla.
- Muutetaan yksi keskeinen oletus kerrallaan ja näytetään tuloksen herkkyys.
- Erotetaan tekninen rajoite, sopimusrajoite, taloudellinen rajoite ja tiedon puute.

**Vaihe 4 — käyttöliittymä ja agenttituki**
- Käyttöliittymässä valitaan hankkeet, niiden toteuma-/suunnittelutila, käyttöehdot ja ulkoiset olosuhteet.
- Jokainen ajo tallennetaan parametreineen ja lähdeversioineen.
- Agentti voi ehdottaa skenaarioita, etsiä ristiriitoja ja tunnistaa puuttuvia syötteitä, mutta ei saa muuttaa lähdearvoja tai oletuksia huomaamatta.

## 9. Ensimmäiset hyväksymistestit

1. **Yksikkötesti:** 750 MW jatkuva kuorma tuottaa 8 760 tunnissa 6 570 GWh energiaa.
2. **Teho/energia-erottelu:** 1 800 tuntia 65 MW:n teholla on 117 GWh, ei 65 MW:n jatkuva toimitus.
3. **Hyötysuhde:** 144 MW polttoainetehoa 45 %:n sähköhyötysuhteella tuottaa 64,8 MW sähköä ennen apukulutuksia.
4. **CO₂:n yksikäsitteisyys:** sama CO₂- tai biometaanivirta ei voi olla kahdessa käyttökohteessa samanaikaisesti.
5. **Varaston kesto:** varaston energiasisältö ei yksin riitä; purkutehon on oltava vähintään toimitusvelvoitteen suuruinen.
6. **Lämpönielu:** lämpöä ei kirjata hyödynnetyksi, jos vastaanottajan tuntikohtainen tarve, lämpötilataso tai liityntäkapasiteetti ei riitä.
7. **Puuttuva tieto:** tuntematon arvo pysyy tuntemattomana; laskenta näyttää vaikutuksen tai vaihteluvälin eikä täytä sitä hiljaisella oletuksella.
8. **Vertailukelpoisuus:** kahden skenaarion erot johtuvat vain niistä parametreista, joita niiden välillä muutettiin.

---

## 10. Avoimet täydennykset ennen ensimmäistä varsinaista ajoa

- Mustakorven hukkalämmön talteenoton ja siirron tekniset arvot: talteen otettava lämpö, lämpötilat, lämpöpumput, sähköteho, liityntä ja käyttöajat; vastaanottaja ei ole YVA:ssa yksilöity. Kasvihuone voidaan testata vain erillisenä hypoteettisena lämpönieluna.
- Mustakorven kaasumoottoreiden käyttörooli ja polttoaineen toimitus-/varastoehdot; nimellistehoa ei tulkita automaattisesti taatuksi nettotehoksi.
- VolagHyn tuntikohtainen tai vähintään kausittainen kuormajousto ja prosessin alasajo-/käynnistysrajat.
- Pienydinvoiman todellinen lämpöteho, lämpötilataso, vaiheistus ja kytkentä kaukolämpöverkkoon.
- Haapaniemi 2:n käyttöiän jatkon tekninen arvio, kustannukset, polttoaine ja käytettävyys.
- Biometaanin toteutunut tuotanto, liikenteeseen sidottu osuus ja Satamalle mahdollisesti vapaa osuus.
- Kiuruveden CO₂-talteenoton toteutusaikataulu, toimitusketju ja sitovat käyttökohteet.
- Tuntitason sähkö- ja lämpökuormat sekä käytettävissä olevat säävuodet.
- Varastojen sijainti, määrä, lataus- ja purkuteho sekä toimitusvarmuus.

**Seuraava konkreettinen työ:** täydennetään ensin nykyisten lähteiden mukainen S0-baseline ja S1 Mustakorpi-tapaus. Muita hankkeita ei lisätä laskentaan ennen kuin niiden syötteet ja käyttöehdot ovat riittävän hyvin määriteltyjä.


## 11. Yhteinen S0–S1-vertailu

Ensimmäinen yhteinen käyttötilanteiden vertailuasetelma on kirjattu tiedostoon [S0–S1: Yhteiset käyttötilanteet ja vertailumatriisi](S0-S1-vertailumatriisi.md). Se määrittelee E0–E3-olosuhteet, S0/S1-kokoonpanot, yhteiset laskentasäännöt, tulostaulukon ja puuttuvat syötteet. Dokumentti on vertailurakenne, ei vielä tuntisimulaation tulos.

## 12. S0–S1 lähtöaineistorekisteri

Julkiset sähkö-, sää- ja hintasarjat sekä Kuopion paikallisten lämpö- ja sähköaineistojen puutteet on koottu tiedostoon [S0–S1 lähtöaineistorekisteri](S0-S1-aineistorekisteri.md). Rekisteri erottaa julkiset aikasarjat, vuositasoiset tilastot ja julkisesta aineistosta puuttuvat paikalliset tuntitiedot.

## 13. Paikalliset aineistot

Tietopyyntöjä ei lähetetä. Puuttuvat paikalliset sarjat mallinnetaan julkisista lähteistä ja merkitään luokalla A tai ? (ks. aineistorekisterin § 5).


## 14. Rajasiirtojen markkina- ja verkkomekanismit

Rajasiirtojen kapasiteettilaskenta, kaupallinen markkinatulos, sopimusjärjestelyt, fyysinen virta ja tasapainotus erotetaan omiksi kerroksikseen. Tietomalli, yhteyskohtainen menetelmäinventaario ja ensimmäiset falsifioitavat testit on kuvattu dokumentissa [Rajasiirtojen markkina- ja verkkomekanismimatriisi v0.1](cross-border-market-mechanism-matrix-v0.1.md). Dokumentti on tutkimus- ja aineistorakenne, ei vielä empiirinen tulos.


## 15. Rajasiirtojen ensimmäinen aineistokeruu

Vuoden 2024 rajasiirtojen raw-aineistot, Fingridin dataset-tunnukset 60, 31, 55 ja 140, suuntakonventiot, resoluutioerot, normalisointisäännöt ja ENTSO-E-ristivarmistuksen rajat on määritelty dokumentissa [Rajasiirtojen aineistonkeruun suunnitelma v0.1](cross-border-acquisition-plan-v0.1.md). Suunnitelma ei ole aineiston lataus eikä analyysitulos.


## 16. Kuopion sähkömarkkinakytkentä

Kuopion sähkökattilan ja kaukolämpöjärjestelmän tuntitason kytkentä on rajattu dokumentissa [Kuopion sähkömarkkinakytkentä v0.1](S1-Kuopio-sahkomarkkinakytkenta-v0.1.md). Sähkömarkkina tuodaan S1:een ulkoisina hintaa ja saatavuutta kuvaavina syötteinä; dokumentti ei laajenna mallia Nord Poolin tai Euroopan sähkömarkkinan simulointiin.

## 17. Kuopion politiikka- ja talousskenaariot

Kuopion CHP:n sähköntuotannon taloudellinen käyttö, polttoaine- ja päästökustannukset sekä EED/RED-sääntelyn vaikutus kaukolämpöjärjestelmän pitkän aikavälin rakenteeseen on eroteltu dokumentissa [Kuopion politiikka- ja talousskenaariot v0.1](S1-Kuopio-politiikka-ja-talouden-skenaariot-v0.1.md). Sääntely käsitellään ulkoisena reunaehtona; sitä ei tulkita suoraan tekniseksi käyttörajoitteeksi tai automaattiseksi CHP:n sulkemispäätökseksi.

## 18. Kuopion Energian päätösvaihtoehdot (K-PÄÄTÖS)

Kysymys: mitä Kuopion kaupungin kannattaa tehdä Kuopion Energialle (HP2:n korvaus, SMR, VolagHy, Mustakorpi, Satama/PtX, omistus). Asetelma on ennakkokirjattu ([ennakkokirjaus v0.1](K-PAATOS-ennakkokirjaus-v0.1.md)), poikkeamat 1–5 lukittu ennen ajoja. Lukittuja tuloksia ei muuteta jälkikäteen.

**Lukitut tulokset.** [v0.4](K-PAATOS-tulokset-v0.4.md): M1:llä (€/MWh, menetelmät A ja B) H2 ja H4 jäävät ratkaisematta – yhdenkään strategian yläraja ei alita kaikkien muiden alarajaa. [v0.5](K-PAATOS-tulokset-v0.5.md): M2 (tuonti kylmimmän 168 h aikana) vahvistaa H2:n molemmilla ajojärjestyssäännöillä. Kolme moottoria (55 MWe) laskevat keskituonnin 60 MW:sta 15 MW:iin, mutta huippua vain 22–23 MW: 15 GWh polttoaine kattaa 136 h viikon 168 tunnista, ja huippu osuu tunneille, joilta polttoaine loppui. Varaston koko ratkaisee huipun, moottoriteho keskiarvon; koko viikon kattaminen vaatisi noin 18,5 GWh.

**Arvausskenaario (ei lukittu tulos).** [K-PAATOS-tulokset-arvaus](K-PAATOS-tulokset-arvaus.md) korvaa puuttuvat syötteet H-luokan arvioilla (poikkeama 5): VolagHyn lämpö 15 €/MWh (5–25), HP2:n käyttöiän jatko 30–80 M€ (perusarvo 50) kymmenen vuoden annuiteetilla ilman kiinteitä käyttökuluja, jotka puuttuvat ja siksi suosivat HP2:n jatkoa, kahden toimittajan O&M-katto 35 €/MWh, kysynnän eroosio 0/10/20 % ja ilmastovariantti 10 %. Lähes poltottomaan lämmöntuotantoon siirtymisen laskennallinen lisäkustannus (kolmen moduulin SMR, polttoa 1–4 % lämmöstä) on peruskysynnällä ilman VolagHyta +7,5…+54 €/MWh (8–55 M€/v). Koko skenaarion alue on +7,5…+87 €/MWh: kustannus kasvaa kysynnän eroosion ja VolagHyn myötä (maalämpö −20 % ja VolagHy: +34…+87). Luvut ovat suuntaa, eivät johtopäätöksiä.

**Tutkiva sarja 8.12.2026 (poikkeamat 6–11, ei lukittu tulos).** Jokainen ajo ennakkokirjattiin ja lukittiin ennen ajoa, mutta sarja suunniteltiin askel kerrallaan edellisen tuloksen perusteella. Sarja on siksi tutkiva, ei vahvistava (haarautuvien polkujen riski). Kaikki ajot ovat tilassa Mustakorpi ei ja menetelmällä A.
- Satama (P7) ei saavuta P0:aa eikä hakekattilaa (P1c) edes nollahintaisella PtX-ketjulla. Erotus syntyy moottoreista ja varastosta eli varmuudesta, ei PtX:stä ([p6](K-PAATOS-tulokset-p6.md), [p8](K-PAATOS-tulokset-p8.md)).
- Kuopion Energian oma Light 1 maksaa ostokaasuratkaisuun (P6c) nähden 1,5–4,7 M€/v ilman avustusta ja 0–2,1 M€/v 60 %:n avustuksella. Rajoitteena on metaanin määrä: varaston sähköperustainen kirjanpitoarvo on 11–38 €/MWh CH₄ ilman ketjun pääomaa ja ilman PtX-ketjun FOM/VOM-kuluja, jotka puuttuvat mallista. Puute suosii P7:ää ([p8](K-PAATOS-tulokset-p8.md), [p9](K-PAATOS-tulokset-p9.md)).
- Paras oma mitoitus on 10 MW, varmuuspohja 25 % ja ajo 60 %:lla vuoden tunneista; nämä ovat ruudukon reunoilla. PtX-kynnys muuttaa samalla alkuvaraston arvon ja moottorien ajon, joten tulos kuvaa ajosäännön kokonaisvaikutusta, ei pelkkien lisätuntien vaikutusta. Halpojen tuntien kato ei muuta tulosta ([p9](K-PAATOS-tulokset-p9.md)).
- Hankeyhtiörakenne (Ren-Gas–Tampere Energia -malli) kääntää merkin: sama varmuus on 0–4 M€/v halvempi kuin P6c, ja Kuopion Energian lämmön kääntöhinta on 25–62 €/MWh. Yli 25 €/MWh on lineaarista ekstrapolaatiota, joka pätee mallin sisällä, koska h ei vaikuta ajoon ([p10](K-PAATOS-tulokset-p10.md)).
- Ekosysteemin pudotustestissä lämpövajetta ei syntynyt missään tilassa. VolagHyn poisjäänti maksaa Kuopion Energialle 5–31 M€/v (lämmön hinta 5–15 €/MWh), hankeyhtiön poisjäänti enintään 1,7 M€/v. Kesällä lämpöä on liikaa. Kun VolagHyn lämpö otetaan verkkoon ensin, hankeyhtiö menettää 37–48 % toimituksestaan. Tämä on vastaanottojärjestyksen tuottama allokaatio, ei fyysinen kilpailutulos, ja sen vaikutus KE:n kustannukseen on enintään noin 0,9 M€/v ([p11](K-PAATOS-tulokset-p11.md)).
- Puun polton siirtyminen päästökauppaan nostaisi polttavien strategioiden hintaa 19–25 €/MWh, mutta järjestys ei muutu ([p6](K-PAATOS-tulokset-p6.md)).

**Mallin viat, jotka sarja paljasti.** (1) v0.4:n ajojärjestys hinnoittelee P7:n moottorien polttoaineen ostokaasulla, ja (2) v0.4:ltä puuttuu varaston tase. Siksi v0.4:n ja poikkeaman 6 P7-luvut sekä poikkeaman 6 kaasustressi ovat vääristyneitä. Korjausyritys [p7](K-PAATOS-tulokset-p7.md) jäi ratkaisemattomaksi, ja [p8](K-PAATOS-tulokset-p8.md) lisäsi tunnittaisen varastotaseen. (3) Ulkoinen lämpö otetaan verkkoon ennen PtX-lämpöä (`v04.simulate`). Järjestys on koodin oletus, ei sopimus, ja se kallistaa p11:n tulosta hankeyhtiötä vastaan. (4) VolagHyn lämpö on mallissa vakioteho. Jos VolagHy ajaa ilman PPA:ta sähkön hinnan mukaan, sen lämpö painottuu kesään, jolloin talven hyöty on yliarvioitu ja kesän kilpailu aliarvioitu.

**CO₂-riippuvuus** ([S1-CO2-lahteet-Sorsasalo](S1-CO2-lahteet-Sorsasalo.md)): VolagHy tarvitsee 250 kt/v CO₂:ta ja aikoo ottaa sen vain Mondilta. Mondin biogeeninen CO₂ oli 2017–2024 E-PRTR:n mukaan 153–204 kt/v, ja tehdas seisoi noin seitsemän viikkoa 2024. Haapaniemi (noin 410 kt/v biogeenistä) on ainoa paikallinen täydennys. Jos täydennys tulee Haapaniemestä, riippuvuus on kaksisuuntainen. [A], vastatesti VolagHyn YVA-selostus.

**Avoimet syötteet,** joiden tarkentaminen voi muuttaa tulosta: Mustakorven lämmön hinta, HP2:n kiinteä O&M ja käyttöiän jatkon hinta, Calogenan capex, VolagHyn ajoprofiili ja CO₂-ratkaisu (YVA-selostus), nesteytyksen hinta, hankeyhtiön lämmön ja kaasun sopimushinnat. Varmuuden arvoa on testattu K-TALVI v0.1–v0.3:ssa yhdellä havaitulla tuontijaksolla (17.1.2026 + 753 h). LNG-täydennys (0/1/3 rekkaa/vrk) ratkaisee keston, ja hintaraja 200 €/MWh toimii varannon laukaisijana. Testaamatta on pitkä tuontikatko: LNG ei saatavilla koko lämmityskautena, jolloin P6c ei voi täydentää varastoaan tapahtumien välillä mutta oma tai hankeyhtiön PtX voi. Tämä ajettiin [K-TALVI v0.4](k_talvi/K-TALVI-tulokset-v0.4.md):ssä. Hypoteesi T7 kumoutui (suhde 1,47–1,79, raja 1,5). LNG-katkossa P6c palvelee 56–68 % yli 200 €/MWh:n tunneista ja oma PtX ja hankeyhtiö kaikki. Lämpövajetta ei synny missään, koska lämmön varmuus tulee puusta.

**Riippumaton katselmointi** (Kimi K3.1 Pro, 8.12.2026; ogas3 `katselmoinnit/k-paatos-p8-12-kasittely-2026-12-08.md`): A-luokan löydöksiä ei tullut. Kaksi B-luokan kirjanpitohuomiota tarkistettiin diagnoosiajoilla. Niiden vaikutus on enintään 0,012 M€/v, eikä T7 muutu. Edellä olevat sanamuodot on korjattu katselmoinnin perusteella.

**Omistuskonteksti** (ei mallin tulos): [energiaomistus 4.12.](S1-energiaomistus-2026-12-04.md) ja [7.12.](S1-energiaomistus-2026-12-07.md). Puoluepoliittiset kannanotot on merkitty ajamiseksi, ei lähdetiedoksi.

**Kysymykset selvittäjälle:** millä M1-alueella SMR-150 voittaa polton jatkon; kuka kantaa polton lopettamisen hinnan; miten kysynnän eroosio hinnoitellaan pitkissä investoinneissa; mikä on kylmimmän viikon varmistuksen hyväksytty tuontitaso.

## 19. Avoimet kysymykset mitatusta tuontivarmuudesta (15.12.2026)

Kirjattu ideoiksi, ei kokeiksi. Lukittuihin K-TALVI- ja K-PÄÄTÖS-asetelmiin ei muutoksia.

1. **Valtakunnallinen vaje ja Kuopion osuus.** RAJASIIRROT § 6.2–6.3: talvella 2025–2026 suurin liukuva nettotuonti oli
   144 h:n jaksolla 2 452 MW (24 h: 3 096 MW), Viro toi vähän (enintään 356 MW), ja tarjottu mFRR-ylössäätö oli kalliina
   tunteina 29 % pienempi kuin keskimäärin. K-TALVI v0.2:sta lähtien Kuopiolla ei ole paikallista tuontirajaa, koska kantaverkko
   kattaa sen kulutuksen; mitattu kestotuonti koskee koko maan tasetta, ei Kuopion yhteyttä. Kuopioon valtakunnallinen vaje
   vaikuttaisi kiertävinä kulutuksen rajoituksina, joita mallissa ei ole. Kysymys: kattaako Satama (moottorit, LNG noin 49–54 h)
   Kuopion osuuden, jos valtakunnallinen vaje kestää 144 h? Vaatisi uuden ennakkokirjauksen (K-TALVI v0.5): vajeen
   määritelmä, Kuopion osuuden sääntö (esim. kulutuksen suhteessa), jakso. Päätös Markolla.
2. **Uusi asuntokanta kysyntätekijänä.** Kuopion vakinaisesti asutut asunnot +6 673 (2017–2024; `tieto/analyysit/pohjois-savo-asunnot/`,
   tarkastettu). K-PÄÄTÖKSEN `heat_demand_erosion_share` (poikkeama 5) kuvaa nykyasiakkaiden siirtymää maalämpöön; asuntoaineisto
   ei mittaa sitä eikä kumoa oletusta. Uusi kanta on erillinen, vastakkainen tekijä, jolle mallissa ei ole muuttujaa, ja uudet
   rakennukset voivat nekin valita maalämmön. Ei käytetä ennen kuin liittymätieto (kaukolämpö vs muu) on saatavilla.
