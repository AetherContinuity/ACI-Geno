# Iisveden jääsarja: jäätyminen, jäänlähtö ja jääkauden pituus

BEM-E:n ensimmäinen mitattu aineisto (17.12.2026). Ei muutoksia tuotantoinstrumentteihin, ei indeksiä.

## Aineisto

| | |
|---|---|
| Lähde | SYKE Hydrologiarajapinta, entiteetti `JaatJaanlahto` (CC BY 4.0) |
| Havaintopaikka | Paikka_Id 277, "Iisvesi", Suonenjoki, nro 1403300, järvi 14.722.1.001 |
| Haku | aci-nve-proxy `/syke`, 17.12.2026 16:18 UTC, 302 riviä, ks. `tieto/loki/haut.jsonl` |
| Raakadata | `data/syke_jaatjaanlahto_277.json` (sellaisenaan) |
| Johdettu sarja | `data/iisvesi_jaasarja.csv` (yksi rivi per talvi) |
| Skripti | `iisvesi_jaatrendit.py` (`--fetch` hakee uudelleen), vain standardikirjasto |

Talvi nimetään jäänlähtövuoden mukaan: talvi Y = jäätyminen syksyllä Y−1, lähtö keväällä Y.

## Havaintokoodit ja mittauskäytännön muutokset

| Lippu | Koodi | Merkitys | Käytössä |
|---|---|---|---|
| 30 | x7 | Koko näköpiiri pysyvästi jäässä | 1909–2025, 116 vuotta |
| 29 | x5 | Koko näköpiiri jäässä (ensijäätyminen) | 1939→, 65 vuotta, aukkoinen ennen 1961 |
| 28 | b4 | Jään katoaminen koko näköpiiristä | 1912–2026, 113 vuotta |
| 27 | b5 | Jään katoaminen ulkoselkävesiltä | vain 1991–1995 ja 1999 (6 vuotta) |

- **Jäätymisen pääsuure on x7**, koska se kattaa koko jakson yhtenäisesti. x5 lisättiin kirjauksiin 1939; se on herkkyystarkastelu.
- x5 ja x7 eroavat 8 talvena, eniten 2006 (5.11. vs 28.12.), 2019 (7.11. vs 26.12.; x5 kirjattu kolmesti, jää lähti välillä), 1972 (25.11. vs 19.12.). Ero on fysikaalinen (jäätyminen ja uudelleensulaminen), ei virhe. Lämpenevässä ilmastossa x5:n ja x7:n ero voi itsessään kasvaa, jolloin valittu määritelmä vaikuttaa trendiin.
- b5 on lyhyt kokeilujakso; 1994 se on b4:n jälkeen (b4 8.5., b5 10.5.), mikä viittaa kirjauskäytännön epäjohdonmukaisuuteen. Ei käytetä.
- **Rajapinta ei kerro havaitsijan, havaintopisteen tai näköpiirin muutoksista.** Yksi havaitsija arvioi näköpiirinsä silmämääräisesti. Havaitsijan vaihdos tai näkymän muutos voi tuottaa portaan sarjaan. Tätä ei voi tarkistaa ilman SYKE:n asemahistoriaa. Paikka 276 (Nilakka, Kolu, sama järvi 14.722.1.001) on erillinen paikka, havaintoja vain 1990–1994; ei käytetty.

## Katkokset

| Puuttuu | Talvi |
|---|---|
| Jäänlähtö | 1910, 1911 (sarja alkaa syksyllä 1909), 1919 |
| Jäätyminen ja lähtö | 1924 (talvet 1924–1925 vajaat) |
| Kesken | talvi 2027 (jäätyminen ei vielä 17.12.2026) |

Muuten sarja on yhtenäinen. Yhtään jäätön talvi ei ole kirjattu, eikä tammikuun jäätymisiä ole.

## Menetelmä

- Jäätyminen: päiviä 1.9. alusta. Jäänlähtö: vuodenpäivä (karkauspäivä poistettu). Jääkausi: x7 → b4, päiviä.
- Senin kulmakerroin, 95 %:n luottamusväli (Gilbert 1987) korjatulla varianssilla.
- Mann–Kendall, autokorrelaatiokorjaus Hamed & Rao (1998): Senin trendi poistetaan, residuaalien rankien autokorrelaatio, kaikki viiveet joiden |r_k| > 1,96/√n otetaan mukaan. Raportoitu myös korjaamaton z.
- Jaksot: koko havaintojakso ja 1995–2025 (jäätyminen syksyt 1995–2025, lähtö ja kausi talvet 1995–2025). Lisäksi lyhyen jakson alkuvuosi 1985–2000 (`tulokset/alkuvuosiherkkyys.csv`).

## Tulokset (`tulokset/iisvesi_jaatrendit.csv`)

| Suure | Jakso | n | Sen pv/10 v (95 % LV) | z (MK) | z (HR) | p (HR) |
|---|---|---|---|---|---|---|
| Jäätyminen x7 | 1909–2025 | 116 | **+1,1** (+0,3 … +2,0) | 2,67 | 2,61 | 0,009 |
| Jäätyminen x7 | 1995–2025 | 31 | +6,7 (0,0 … +12,2) | 1,96 | 1,96 | 0,050 |
| Jäätyminen x5 | 1939–2025 | 65 | +1,4 (0,0 … +3,0) | 1,79 | 1,79 | 0,073 |
| Jäätyminen x5 | 1995–2025 | 30 | +6,7 (0,0 … +12,5) | 1,95 | 1,95 | 0,051 |
| Jäänlähtö b4 | 1912–2026 | 113 | **−1,0** (−1,4 … −0,5) | −4,11 | −4,11 | <0,001 |
| Jäänlähtö b4 | 1995–2025 | 31 | −2,5 (−6,0 … +1,5) | −1,45 | −1,14 | 0,26 |
| Jääkausi | 1912–2026 | 112 | **−2,0** (−3,4 … −0,8) | −3,96 | −3,09 | 0,002 |
| Jääkausi | 1995–2025 | 31 | **−8,4** (−17,4 … −0,9) | −2,16 | −2,16 | 0,031 |

Mediaanit jaksoittain:

| Talvet | Jäätyminen (x7) | Jäänlähtö | Jääkausi |
|---|---|---|---|
| 1912–1960 | ~23.11. | ~13.5. | 174 pv |
| 1961–1990 | ~24.11. | ~13.5. | 170 pv |
| 1991–2025 | ~1.12. | ~6.5. | 156 pv |
| 2000–2025 | ~3.12. | ~4.5. | 151 pv |

Ääriarvot: aikaisin jäänlähtö 14.4.2026 (koko sarjan ennätys, seuraavat 22.4.2014 ja 23.4.1925). Lyhyimmät jääkaudet 2007 (119 pv), 2015 ja 2026 (121 pv); pisin 1942 (212 pv).

## Kriittinen arvio

1. **Pitkän jakson tulos on vankka.** Jääkausi on lyhentynyt noin 2 päivää vuosikymmenessä, eli noin 23 päivää 112 vuodessa. Molemmat päät liikkuvat: lähtö noin 1 pv/10 v aiemmin, jäätyminen noin 1 pv/10 v myöhemmin. Autokorrelaatiokorjaus heikentää kauden pituuden z-arvoa (3,96 → 3,09), mutta merkitsevyys säilyy.
2. **1995–2025-tulos riippuu alkuvuodesta.** Kauden lyheneminen on merkitsevä alkuvuosilla 1985–1995 (p < 0,05), mutta ei alkuvuodesta 1996 alkaen (1996: p = 0,07; 2000: −3,2 pv/10 v, p = 0,57). Merkitsevyyden katoaminen voi johtua muutoksen muodosta tai siitä, että lyhyempi jakso heikentää testin voimaa; herkkyystarkastelu ei erota näitä. Jaksolla 2000–2025 trendiä ei havaittu, mikä ei osoita, ettei trendiä ole. Lyhyen jakson −8,4 pv/10 v ei ole osoitettu jatkuvaksi muutosnopeudeksi, eikä sitä ekstrapoloida vuoteen 2050.
3. **Mahdollinen tasomuutos on hypoteesi.** Jaksomediaanien perusteella aineistossa saattaa olla tasomuutos noin 1990, mutta sen olemassaoloa, ajoitusta ja suuruutta ei ole estimoitu muutoskohtamenetelmällä. Jatkuvaa epälineaarista trendiä, useita tasomuutoksia tai monivuotista vaihtelua trendin päällä ei ole suljettu pois. Jos tasomuutos on, se voi olla ilmastoa tai havaintokäytäntöä (havaitsijan tai näköpiirin vaihdos); ilmastollinen alkuperä edellyttää riippumatonta vertailusarjaa, selittäviä muuttujia (ilman lämpötila, lumi, tuuli) ja asemahistorian tarkistusta.
4. **Jäänlähdön lyhyen jakson trendi ei ole merkitsevä** (p = 0,26), vaikka HEM:n kevään vedenkorkeus- ja virtaamatrendit ovat. Jääsarja ei siis yksin tue tulkintaa "aiempi kevät → suurempi kevätvirtaama" 1995–2025-jaksolla. Kevätvirtaamaa ohjaa lumen vesiarvo ja sulamisen ajoitus valuma-alueella, ei järven jäänlähtö.
5. **Hamed–Rao-korjaus on toteutukseltaan karkea.** Kaikki merkitsevät viiveet otetaan mukaan, ja noin sadasta viiveestä 5 % ylittää rajan sattumalta; jäätymisen viiveet 5, 18 ja 27 ovat todennäköisesti tätä. Autokorrelaatio lasketaan havaintojärjestyksessä, joten puuttuvat talvet (1910, 1911, 1919, 1924–1925) siirtävät vuosiviiveitä alkujaksolla. Korjauskertoimen alaraja on ohjelmallinen. Korjauskertoimet ovat pieniä (1,0–1,65), joten pitkän jakson johtopäätös ei muutu; vertailu lohkobootstrapiin puuttuu.
7. **x5- ja x7-jäätymistrendejä ei ole verrattu samoilla vuosilla.** x5-sarja on aukkoinen ja alkaa 1939; vertailu on tehtävä yhteisillä talvilla ennen kuin määritelmän vaikutuksesta trendiin päätellään.
6. **Yksi järvi, yksi havaintopiste.** Tämä on Iisveden jääpeite, ei Kymijoen vesistöalueen. Säännöstelysignaalin erottaminen on hypoteesi, jota tämä aineisto ei testaa: Iisvesi on säännöstelemätön, eikä vertailusarjaa säännöstellyltä järveltä ole vielä haettu.

Tarkastus: `README-TARKASTUS-CHATGPT-2026-12-17.md` (ChatGPT, alustava). Kohdat 2, 3, 5 ja 7 korjattu sen perusteella 17.12.2026.

## Seuraavat aineistot (ei vielä haettu)

- Jään paksuus, Iisvesi Suonenjoki (Paikka 450), 1912→ (`Jaanpaksuus`).
- Pintaveden lämpötila, Pielavesi Säviä (Paikka 1672), 1935–2026 (`LampoPintavesi`).
- Riippumaton jääsarja samalta alueelta mittauskäytäntöportaan tarkistamiseksi.

## Säviän vertailukoe (17.12.2026)

Menetelmä ja päätössäännöt lukittiin ennen datan hakua: `ENNAKKOKIRJAUS-SAVIA-2026-12-17.md` (commit a75a992).
Skripti `vertailu_savia.py`, tulokset `tulokset/savia_jaatrendit.csv` ja `tulokset/savia_vertailu_pettitt.csv`.

**Aineisto:** SYKE `JaatJaanlahto`, Paikka 275 Pielavesi Säviä (Nilakka). Talvet 1887–2027, puuttuu 1888–1890;
jäänlähtö puuttuu 1895, 1912, 1917, 1973; jäätyminen puuttuu 1887, 1891, 1918, 1974, 1999. x5 kirjattu 1926→, b5 satunnaisesti 1931–1999.

**Säviän trendit (Sen pv/10 v, Hamed–Rao):** jäätyminen +1,1 (p 0,0002), jäänlähtö −1,0 (p < 0,001), jääkausi −2,0 (p < 0,001) koko jaksolla.
Jaksolla 1995–2025 mikään ei merkitsevä (kausi −5,7, p 0,21). Pitkän jakson kulmakertoimet ovat käytännössä samat kuin Iisvedellä.

**Pettitt yhteisillä talvilla** (talvi = jäänlähtövuosi; "uusi taso" = ensimmäinen talvi muutoksen jälkeen):

| Suure | Iisvesi | Säviä | Erotus Iisvesi − Säviä |
|---|---|---|---|
| Jäätyminen (n 113) | 2004, p 0,010 | 2004, p 0,038 | 2002, p 0,25 |
| Jäänlähtö (n 110) | 1989, p 0,0002 | 1989, p < 0,001 | 1972, p 0,22 |
| Jääkausi (n 106) | 2000, p 0,0003 | 2000, p 0,0009 | 2002, p 0,87 |

**Päätös ennakkokirjauksen säännöillä:** molemmilla järvillä merkitsevä muutoskohta samana talvena, erotussarjassa ei merkitsevää muutoskohtaa →
*muutos on alueellinen eikä selity yhden havaintopaikan käytännöllä.* Ilmastollinen alkuperä on edelleen hypoteesi.

**Rajoitteet tulokselle:**
- Muutoskohdat eroavat suureittain (jäänlähtö 1989, kausi 2000, jäätyminen 2004). Yksi selvä porras ei sovi tähän; tulos on yhteensopiva myös
  vähittäisen muutoksen ja vaihtelun kanssa, jonka Pettitt pakottaa yhteen kohtaan. Tasomuutoksen muotoa ei tällä ole osoitettu.
- Koe sulkee pois vain *toisen paikan* havaintomuutoksen. Valtakunnallinen ohjeistuksen muutos koskisi molempia paikkoja samana vuonna eikä näkyisi erotuksessa.
- Paikat ovat 60 km päässä samalla reitillä; ne eivät ole riippumattomia säästä, mikä on tässä tarkoitus.
- Pettitt olettaa riippumattomat havainnot; autokorrelaatio voi liioitella merkitsevyyttä.
