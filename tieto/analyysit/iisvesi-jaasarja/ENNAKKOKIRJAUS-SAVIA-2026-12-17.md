# Ennakkokirjaus: Säviän vertailukoe

**Kirjattu:** 17.12.2026 ennen Säviän jääsarjan hakua (Claude). Marko hyväksyi kokeen 17.12.2026.
**Tila:** lukittu. Muutokset tämän jälkeen kirjataan poikkeamina, ei muokata tätä tiedostoa.

## Kysymys

Onko Iisveden jääsarjan mahdollinen tasomuutos (README, kriittinen arvio 3) Iisveden havaintopaikan oma piirre
(havaitsija, näköpiiri, kirjauskäytäntö) vai näkyykö sama muutos myös riippumattomalla havaintopaikalla samalla alueella?

Koe ei testaa ilmastollista alkuperää eikä säännöstelyä. Kumpikin järvi on Rautalammin reitillä.

## Aineisto

- Vertailupaikka: SYKE Hydrologiarajapinta `JaatJaanlahto`, Paikka_Id 275 "Pielavesi, Säviä" (Nilakka), noin 60 km Iisveden asemalta.
- Samat koodit ja sarjanrakennus kuin Iisvedellä: jäätyminen x7 (Lippu 30), jäänlähtö b4 (Lippu 28), jääkausi x7 → b4, talvi lähtövuoden mukaan.
- Vertailu vain talvilla, joilla molemmilla järvillä on arvo.

## Testit

1. Samat kuin Iisvedellä Säviälle: Sen + Mann–Kendall (Hamed–Rao), koko jakso ja 1995–2025.
2. **Pettittin muutoskohtatesti** (Pettitt 1979; p-arvon approksimaatio 2·exp(−6K²/(n³+n²))) kolmelle suureelle
   (jäätyminen, jäänlähtö, jääkausi), kummallekin järvelle erikseen yhteisillä talvilla.
3. **Ratkaiseva testi:** Pettitt erotussarjaan Iisvesi − Säviä (sama suure, sama talvi).
   Paikallinen havaintomuutos toisella paikalla näkyy erotussarjan tasomuutoksena; alueellinen muutos kumoutuu erotuksessa.

## Päätössäännöt (α = 0,05)

| Tulos | Tulkinta |
|---|---|
| Erotussarjassa merkitsevä muutoskohta ±5 vuoden sisällä Iisveden omasta muutoskohdasta | Iisveden muutos on todennäköisesti paikallinen (havaintokäytäntö tai paikalliset olot). Tasomuutosta ei käytetä alueellisena tuloksena. |
| Molemmilla järvillä merkitsevä muutoskohta, kohdat ±5 vuoden sisällä, eikä erotussarjassa merkitsevää muutoskohtaa | Muutos on alueellinen eikä selity yhden paikan havaintokäytännöllä. Ilmastollinen alkuperä edelleen hypoteesi. |
| Muut yhdistelmät | Ratkaisematon. Kirjataan sellaisenaan. |

Rajoitteet tiedossa etukäteen: Pettitt olettaa riippumattomat havainnot (autokorrelaatio voi tuottaa vääriä muutoskohtia),
se löytää vain yhden muutoskohdan, ja jatkuva trendi voi näkyä muutoskohtana. Siksi pääpaino on erotussarjassa, jossa
yhteinen alueellinen trendi kumoutuu. Tulos ei muuta README:n pitkän jakson päätelmää.
