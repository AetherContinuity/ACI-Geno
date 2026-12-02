# TN-025 — S1: Mustakorven hukkalämmön lähdearvio

**Tila:** lähdearvio 0.1  
**Päiväys:** 2026-12-02  
**Haara:** `s0-tarkistus`  
**Kohde:** Polarnode Kuopio Oy:n Mustakorven datakeskuksen hukkalämpö  
**Ensisijainen lähde:** [YVA-ohjelma, 14.10.2026, versio B (PDF)](https://www.ymparisto.fi/sites/default/files/documents/Polarnode%20Kuopio%20-%20YVA-ohjelma%20-%2020261014%20-%20lopullinen%20versio_0.pdf)

## 1. Mitä YVA-ohjelma todella sanoo

YVA-ohjelman sivun 32 (PDF-sivunumerointi, § 4.1.8) mukaan:

- Datakeskuksessa syntyvän hukkalämmön määrä on erittäin suuri.
- Ohjelma arvioi hukkalämmön määrän olevan suunnilleen sähkönkulutuksen suuruinen. Tämä on energiataseen yleistasoinen arvio, ei talteen otettavan tai myytävän lämmön määrä.
- Osa lämmöstä hyödynnetään rakennusten lämmityksessä.
- Datakeskus varustellaan mahdollisuudella johtaa hukkalämpöä laitoksen ulkopuoliselle vastaanottajalle.
- Vastaanottaja voi olla esimerkiksi kaukolämpöverkko ja/tai lähistöllä sijaitseva teollinen toimija.

YVA-ohjelman sivulla 34 (PDF-sivu, § 5.3) todetaan lisäksi, että jos lämmityskaudella voitaisiin hyödyntää 10–20 % hukkalämmöstä kaukolämpönä tai muuten, pääosa jäähdytystarpeesta katettaisiin silti ilmajäähdytykseen perustuvalla järjestelmällä.

Tämä on konkreettisempi lähdetieto kuin pelkkä yleinen väite hukkalämmön mahdollisuudesta: ulkopuoliseen vastaanottajaan johtamisen mahdollisuus sisältyy hankkeen tekniseen kuvaukseen, ja 10–20 %:n hyödyntämisosuus esiintyy YVA-ohjelmassa ehdollisena tarkasteluoletuksena.

## 2. Mitä lähde ei vahvista

YVA-ohjelma ei tässä vaiheessa yksilöi:
- kasvihuoneen nimeä, sijaintia, pinta-alaa tai omistajaa;
- kasvihuoneen lämmönkulutusta tai tuntiprofiilia;
- ulkopuolisen vastaanottajan sitovaa toimitussopimusta;
- talteen otettavaa MWth-tehoa tai vuosittaista GWh-määrää;
- datakeskuksesta lähtevän lämmön lämpötilaa tai lämpötilan vaihtelua;
- lämmönvaihtimien, lämpöpumppujen tai putkiston mitoitusta;
- lämpöpumppujen COP-arvoa ja sähkötehon tarvetta;
- toimitusreittiä, etäisyyttä, siirtokapasiteettia tai varalämmön järjestelyä.

YVA-ohjelman maininta ulkopuolisesta vastaanottajasta ei yksin osoita, että vastaanottaja olisi kasvihuone. Käyttäjä on erikseen vahvistanut, että Mustakorven hukkalämmölle on olemassa kasvihuoneeseen liittyvä suunnitelma. Tämä olemassaolotieto säilytetään luokassa H (käyttäjän vahvistama), mutta suunnitelman oma asiakirja ja tekniset arvot ovat edelleen haettavia.

## 3. Ehdollinen teholaskelma — ei hankkeen mitoitusarvo

YVA-ohjelma arvioi hukkalämmön kokonaismäärän olevan suunnilleen sähkönkulutuksen suuruinen. Jos datakeskuksen sähkökuorma olisi 500 MW ja se muuttuisi pääosin lämmöksi, karkea lämpövirran yläraja olisi noin 500 MWth.

Jos YVA-ohjelman 10–20 %:n ehdollista hyödyntämisosuutta sovelletaan tähän 500 MW:n nimellistilanteeseen:

| Osuus kokonaislämmöstä | Laskennallinen lämpöteho |
|---:|---:|
| 10 % | noin 50 MWth |
| 20 % | noin 100 MWth |

Tämä 50–100 MWth ei ole ilmoitettu kasvihuoneen kapasiteetti, sitova lämpötoimitus eikä teknisesti varmennettu talteenottoteho. Se on kahden YVA:ssa mainitun oletuksen (500 MW:n datakeskuksen nimelliskuorma ja 10–20 %:n ehdollinen hyödyntämisosuus) yhdistelmä. Todellinen määrä riippuu käyttöasteesta, jäähdytyksen lämpötilatasosta, talteenoton teknisestä ratkaisusta ja vastaanottajan kysynnästä.

Lämpöteho ja vuosienergia on pidettävä erillään. Esimerkiksi 50 MWth:n jatkuva toimitus 8 760 tuntia olisi 438 GWh/v, mutta YVA:n 10–20 %:n maininta koskee lämmityskauden hyödyntämismahdollisuutta eikä oikeuta käyttämään tätä vuosienergiaa.

## 4. Jäähdytysjärjestelmän tulkinta

YVA-ohjelman yhteenvedossa todetaan ilmajäähdytyksen olevan hankkeen ainoa toteuttamiskelpoinen jäähdytysvaihtoehto, koska lähellä ei ole vesijäähdytykseen soveltuvia vesistöjä. Tekninen kuvaus käsittelee lisäksi konesalien sisäistä ilma- tai nestejäähdytystä ja primääri-/sekundäärikiertoja.

Näitä ei pidä sekoittaa:
- palvelinräkin lämpö voidaan siirtää jäähdytysnesteeseen myös suljetussa nestejäähdytyskierrossa;
- ulkoisen jäähdytyksen ratkaisu ei tämän YVA:n mukaan perustu vesistöstä otettavaan läpivirtausveteen tai jäähdytystornien vesikiertoon;
- hukkalämmön ulosjohtamisen mahdollisuus on erillinen lämmön hyödyntämisratkaisu, joka edellyttää vastaanottajaa ja lämpötilatasoon sopivaa siirtoketjua.

YVA:n tekninen kuvaus (s. 30) toteaa, että lämpö siirtyy konesaleilta jäähdytysjärjestelmään ilma- tai nestejäähdytyksellä ja lämmin primäärikierron vesi johdetaan lämmönvaihtimille, joissa sitä jäähdytetään sekundäärikierron avulla. Tämä antaa yleisen teknisen arkkitehtuurin, mutta ei Mustakorven toteutuksen mitoitusta.

## 5. S1-malliin tehtävät muutokset

1. Mustakorven hukkalämmön olemassaolo ei ole enää pelkästään abstrakti mahdollisuus: YVA-ohjelma sisältää mahdollisuuden johtaa lämpöä ulkopuoliselle vastaanottajalle. Merkitään tämä hankkeen suunnitteluratkaisuksi (S).
2. Kasvihuonesuunnitelman olemassaolo säilyy käyttäjän vahvistamana tietona (H), kunnes sen oma asiakirja tai hankkeen virallinen lähde saadaan.
3. YVA:n 10–20 % merkitään ehdolliseksi lämmityskauden hyödyntämisoletukseksi (A/S-asiakirjassa esitetty oletus), ei toteutuvaksi kapasiteetiksi.
4. S1:n lämpöherkkyystesteihin lisätään alustavat 50 MWth ja 100 MWth tapaukset, mutta ne nimetään herkkyysarvoiksi, ei perusskenaarion tuotannoksi.
5. Kasvihuone ja kaukolämpöverkko pidetään erillisinä lämpönieluina. YVA:n mainitsema ulkopuolinen vastaanottaja ei yksin yksilöi kumpaakaan.
6. Talteenoton sähköntarve, lämpötilataso, COP, putkisto, varalämpö ja tuntiprofiili pysyvät avoimina.

## 6. Erillinen havainto VE2:n käyttöajasta

Saman YVA-ohjelman sivulla 32 todetaan, että kaasumoottorivoimalaa käytettäisiin alle 500 tuntia vuodessa kolmen vuoden liukuvana keskiarvona. Tämä on olennainen lisäys aiempaan LNG-keston stressilaskelmaan:

- 49–54 tunnin varastokesto kuvaa edelleen täydellä polttoaineteholla ajettavaa yhtäjaksoista jaksoa oletetulla 1 800 tonnin varastolla.
- Alle 500 h/v on YVA-ohjelman alustava käyttöoletus, ei sitova käyttöraja eikä lupapäätös.
- Näitä ei pidä sekoittaa: lyhyt varastokesto ei tarkoita 500 tunnin yhtäjaksoista käyttöä; alle 500 h/v ei myöskään kerro yksittäisen käyntijakson pituutta.

## 7. Lähdeviitteet

- YVA-ohjelma 14.10.2026, versio B, s. 9–10 (PDF): hukkalämmön hyödyntämisen yleinen mahdollisuus, jos vastaanottaja on olemassa.
- YVA-ohjelma, s. 30 (PDF): jäähdytyksen primääri- ja sekundäärikierrot sekä lämmönsiirron yleinen tekninen kuvaus.
- YVA-ohjelma, s. 32 (PDF): hukkalämmön määrä suhteessa sähkönkulutukseen; rakennusten lämmitys; mahdollisuus johtaa lämpöä ulkopuoliselle vastaanottajalle; VE2:n alle 500 h/v käyttöoletus.
- YVA-ohjelma, s. 34 (PDF): lämmityskauden 10–20 %:n ehdollinen hyödyntämisosuus sekä ilmajäähdytyksen päärooli.

**Lähderajaus:** YVA-ohjelma on hankkeesta vastaavan laatima arviointiohjelma, ei lopullinen tekninen toteutussuunnitelma, ympäristölupa eikä sitova lämpötoimitussopimus.
