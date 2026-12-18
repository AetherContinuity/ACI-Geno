# Tarkastus: Iisveden jääsarja (PR #137)

**Tekijä:** ChatGPT. **Välittäjä:** Marko 17.12.2026. **Tila:** alustava (ChatGPT ei ajanut skriptiä eikä hakenut SYKE-dataa). Teksti sellaisenaan, ei muokattu (yhteistyösääntö 2).

---

Pohti 18s

### ACI – Iisveden jääsarjan riippumaton katselmointi

Päivämäärä: 17.12.2026 Kohde: ACI-Geno, PR #137 Tutkimuslinja: Kymijoki 2050 / BEM-E Asema: Erillinen tutkimuslinja, ei TN-025:n osa.

Olen avannut [PR:n #137](https://github.com/AetherContinuity/ACI-Geno/pull/137?utm_source=chatgpt.com) ja tarkastellut README-tiedostoa, johdettua havaintosarjaa, laskentamenetelmää sekä tulos- ja herkkyystaulukoita.

Katselmoinnin tärkein havainto on, että pitkän aikavälin jääkauden lyheneminen ja oletettu ilmastollinen porras ovat kaksi eri väitettä, joiden näytön vahvuus on erilainen.

Ensimmäiselle on laskennallista näyttöä. Jälkimmäinen on vielä tutkimushypoteesi.

### 1\. Tulosten tarkastus

| Väite                                               | Arvio         | Perustelu                                                                                 |
| --------------------------------------------------- | ------------- | ----------------------------------------------------------------------------------------- |
| Jääkausi on pitkällä aikavälillä lyhentynyt         | Pitää         | Tallennettu Senin kulmakerroin −2,04 pv/10 v, korjattu p = 0,002.                         |
| Muutos näkyy jääkauden molemmissa päissä            | Pitää         | Jäätyminen myöhentynyt ja jäänlähtö aikaistunut.                                          |
| Lyhyen jakson tulos riippuu alkuvuodesta            | Pitää         | Herkkyystaulukko osoittaa tämän.                                                          |
| Vuoden 2000 jälkeen ei ole trendiä                  | Ei pidä       | Tilastollisesti merkitsevää trendiä ei havaittu. Se ei osoita trendin puuttumista.        |
| Sarjassa on porras noin vuonna 1990                 | Tarkistamatta | Muutoskohtaa ei ole tilastollisesti estimoitu.                                            |
| Porras johtuu ilmastosta                            | Tarkistamatta | Kausaalista erottelua ei ole tehty.                                                       |
| Jääsarja ei yksin selitä HEM:n kevätvirtaamatrendiä | Pitää         | Jäänlähdön lyhyen jakson trendi ei ole merkitsevä, eikä yhteistä mekanismia ole testattu. |

Lähteet: PR #137, `README.md`, `tulokset/iisvesi_jaatrendit.csv` ja `tulokset/alkuvuosiherkkyys.csv`.

Arvio pitää tarkoittaa tässä, että väite vastaa tarkastettuja tallennettuja tuloksia. Se ei tarkoita riippumattomasti uudelleen ajettua laskentaa tai SYKE:n alkuperäisaineiston varmennusta.

### 2\. Mitä README:n kriittisestä arviosta puuttuu?

### A1 – Portaan olemassaoloa ei ole osoitettu

Arvio: ei pidä vahvana johtopäätöksenä.

README:n mediaanit:

Lähde: PR #137, README.md. Kaksi viimeistä jaksoa ovat osittain päällekkäisiä.

Mediaanien muutos osoittaa jääkauden lyhenemistä, mutta ei vielä muutoksen muotoa.

Myös seuraavat mallit ovat mahdollisia:

* Jatkuva epälineaarinen trendi.

* Yksittäinen tasomuutos.

* Useita peräkkäisiä tasomuutoksia.

* Luonnollinen monivuotinen vaihtelu yhdistettynä pitkän aikavälin trendiin.

Ennen porraspäätelmää pitäisi verrata näitä malleja. Esimerkiksi Pettittin muutoskohtatesti voisi toimia alustavana seulontana, mutta autokorrelaatio ja muutoskohdan valinnasta syntyvä epävarmuus on huomioitava.

Lähde: PR #137, README.md, menetelmä ja kriittinen arvio; Pettitt (1979), [A non-parametric approach to the change-point problem](https://doi.org/10.2307/2346729?utm_source=chatgpt.com).

### A2 – Tilastollisen merkitsevyyden katoaminen

Arvio: pitää havaintona, ei osoituksena portaasta.

Lähde: alkuvuosiherkkyys.csv. Kaikkien tarkastelujaksojen loppuvuosi on 2025.

Kun alkuvuotta siirretään eteenpäin, havaintomäärä pienenee ja testin tilastollinen voima heikkenee.

Merkitsevyyden katoaminen voi siis johtua sekä muutoksen luonteesta että lyhyemmästä havaintojaksosta.

Herkkyystarkastelu on hyödyllinen, mutta se ei ole muutoskohtatesti.

### A3 – Hamed–Rao-korjauksen toteutus

Arvio: tarkistamatta kokonaisuudessaan.

Skriptin tarkastuksessa havaitsin seuraavat menetelmälliset epävarmuudet:

* Autokorrelaatio lasketaan havaintojen järjestysindeksien perusteella. Puuttuvat havaintovuodet voivat siten vääristää todellisia vuosiviiveitä.

* Viiveiden valinta perustuu yksittäisiin merkitsevyysrajoihin.

* Varianssikorjauksen alaraja on asetettu ohjelmallisesti hyvin lähelle nollaa. Tämä voi toisella aineistolla johtaa perusteettoman suureen testisuureeseen.

* Korjauksen vaikutusta olisi hyvä verrata esimerkiksi lohkobootstrap-menetelmään.

En havainnut tarkastetusta aineistosta näyttöä, että nämä ongelmat olisivat muuttaneet nyt raportoitua pääjohtopäätöstä.

Lähde: `iisvesi_jaatrendit.py`, funktiot `acf()` ja `analyse()`; Hamed & Rao (1998), [A modified Mann–Kendall trend test for autocorrelated data](https://doi.org/10.1016/S0022-1694\(97\)00125-X?utm_source=chatgpt.com).

### A4 – Havaintomääritelmien vertailu

Arvio: osittain tarkistamatta.

README tulkitsee ensijäätymisen ja pysyvän jäätymisen väliset erot fysikaalisiksi eikä mittausvirheiksi.

Tulkinta on uskottava, mutta sitä ei ole kaikilta osin varmennettu. Myös havaintotiheys, havaintopaikan muuttuminen ja kirjauskäytäntö voivat vaikuttaa eroihin.

Lisäksi ensijäätymisen ja pysyvän jäätymisen trendien vertailu pitäisi tehdä samoilla havaintovuosilla.

Lähde: README.md, havaintokoodit; `data/iisvesi_jaasarja.csv`.

### 3\. Vaihtoehtoiset selitykset portaalle

Seuraavat ovat fysikaalisesti mahdollisia mekanismeja, eivät Iisvedellä osoitettuja tapahtumia.

| Mekanismi                                 | Mahdollinen vaikutus                      | Tila          |
| ----------------------------------------- | ----------------------------------------- | ------------- |
| Ilman lämpötilan muutos                   | Jäätyminen ja sulaminen                   | Tarkistamatta |
| Tuulisuuden muutos                        | Yhtenäisen jääpeitteen muodostuminen      | Tarkistamatta |
| Lumipeitteen muutos                       | Jään eristys, kasvu ja sulaminen          | Tarkistamatta |
| Virtaamien muutos                         | Lämmön kulkeutuminen ja jääolot           | Tarkistamatta |
| Veden optisten ominaisuuksien muutos      | Säteilyenergian absorptio                 | Tarkistamatta |
| Paikallinen vesirakentaminen              | Virtausolosuhteet ja jääpeite             | Tarkistamatta |
| Havaintopaikan tai -käytännön muutos      | Näennäinen tasomuutos                     | Tarkistamatta |
| Luonnollinen monivuotinen ilmastovaihtelu | Pitkäkestoiset lämpimät tai kylmät jaksot | Tarkistamatta |

Näistä kiinnostavimpia ovat lämpötila, lumi ja tuuli, koska niiden avulla voitaisiin muodostaa fysikaalinen selitysmalli jääkauden muutokselle.

Lähdeperusta: jääpeitteen fysikaalinen energiatase ja README:n dokumentoimat havaintorajoitteet. Paikallista tapahtumahistoriaa ei ole vielä varmennettu.

### 4\. Falsifiointiehdot – yhteistyösääntö 5

Tutkittava hypoteesi:

H1: Iisveden jääkauden oletettu tasomuutos johtuu ensisijaisesti alueellisesta ilmaston muuttumisesta.

| Testi                           | Hypoteesia heikentävä tulos                                                                     |
| ------------------------------- | ----------------------------------------------------------------------------------------------- |
| Muutoskohtatesti                | Erillistä tasomuutosta ei voida erottaa jatkuvasta trendistä.                                   |
| Kallaveden riippumaton jääsarja | Vastaavaa muutosta ei havaita, vaikka vertailukelpoisuus ja testin voima ovat riittävät.        |
| Ilman lämpötilasarja            | Jääkauden muutos ei ole yhteensopiva lämpötilakehityksen kanssa.                                |
| Fysikaalinen selitysmalli       | Ilmastomuuttujat eivät selitä havaittua tasomuutosta, ja residuaaleihin jää paikallinen porras. |
| Asemahistoria                   | Havaintopaikan tai menetelmän muutos selittää portaan ilman ilmastollista tasomuutosta.         |

Yksittäisen testin epäonnistuminen ei välttämättä kumoa ilmaston vaikutusta jääoloihin yleensä. Se voi kuitenkin kumota tai olennaisesti heikentää väitettä juuri kyseisen portaan ilmastollisesta alkuperästä.

### 5\. Katselmointipäätös

Pitää

Pitkän aikavälin jääkauden lyheneminen tallennettujen laskentatulosten perusteella.

Korjattava

Portaan olemassaoloa ja lyhyen aikavälin trendittömyyttä koskeva sanamuoto.

Tarkistamatta

Portaan ajoitus, fysikaalinen mekanismi ja ilmastollinen alkuperä.

### Suositeltu korvaava teksti README:hen

Iisveden jääkauden pituudessa havaitaan pitkällä aikavälillä tilastollisesti merkitsevä lyheneminen. Lyhyemmän tarkastelujakson tulos on herkkä alkuvuoden valinnalle.

Jaksoittaisten mediaanien perusteella aineistossa saattaa esiintyä tasomuutos, mutta sen olemassaoloa, ajoitusta ja suuruutta ei ole vielä estimoitu muutoskohtamenetelmällä. Jatkuvaa epälineaarista trendiä tai muita vaihtoehtoisia muutosmalleja ei ole suljettu pois.

Havaitun muutoksen ilmastollinen alkuperä on tutkimushypoteesi. Sen arviointi edellyttää riippumatonta vertailusarjaa, fysikaalisia selittäviä muuttujia ja havaintoaseman historian tarkastamista.

Lyhyen tarkastelujakson muutosnopeutta ei ekstrapoloida vuoteen 2050.

### 6\. Seuraava työvaihe

Clauden ehdottama Kallaveden jääsarjan tarkastelu on perusteltu. Lukitsisin kuitenkin vertailumenetelmän ennen uuden aineiston tulosten tarkastelua.

Samalla olisi hyvä selvittää, ovatko havaintopaikat aidosti riippumattomia mittauskäytäntöjen osalta.

Ei vielä muutoksia HEM- tai BEM-E-tuotantoinstrumentteihin.

Katselmoinnin lopputila: hyväksyttävissä rajattuna esiselvityksenä edellä mainituin tulkintakorjauksin.

Katselmointi perustuu PR #137:n tallennettuun sisältöön. En ole ajanut skriptiä uudelleen, varmistanut alkuperäistä SYKE-hakua, tarkastanut asemahistoriaa tai muuttanut repositoriota. Menetelmäkirjallisuuden viitteet ovat jatkotarkastuksen lähteitä, eivät tässä yhteydessä kokonaisuudessaan uudelleen katselmoituja julkaisuja.

Pidetään tämä erillään TN-025:stä ja nykyisistä päätutkimuslinjoista. Tässä vaiheessa kyse on rajatusta empiirisestä kokeesta, ei uuden laajan tutkimusohjelman käynnistämisestä.
