# Päijänne (säännöstelty) vs Iisvesi (säännöstelemätön), 1929–2025

Kymijoki 2050, ideointivaihe. Menetelmä lukittu ennen dataa: `ENNAKKOKIRJAUS-2026-12-21.md` (lukittu commit edafac3, 14:20);
data haettu 14:20–14:30; poikkeamat kirjattu ennen analyysia: `POIKKEAMAT.md` (commit eff481d, 14:31).

Skriptit: `hae.py` (SYKE Hydrologiarajapinta, aci-nve-proxy `/syke`, 8 sarjaa), `analyysi.py`. Tulokset `tulokset/`.

**Säännöstelemättömyys:** Pohjois-Savon ELY-keskuksen vesitilannekatsaukset kuvaavat Rautalammin reittiä (Iisvesi, Niinivesi–Nokisenkoski) säännöstelemättömäksi (esim. 28.3.2024, 31.12.2024).

## Tulokset

Erotussarja = Päijänne − Iisvesi, kumpikin oman jakson A (1929–1963) tasoon suhteutettuna. W cm, Q suhteena jakson A keskivirtaamaan.

| Muuttuja | Mediaani A → B → C | B vs A p (Holm) | C vs B p (Holm) | Pettitt (uusi taso, p) | Ennakkosääntö |
|---|---|---|---|---|---|
| W kevät | +0,4 → −21,4 → −2,5 cm | < 0,001 | < 0,001 | 1964, < 0,001 | **säännöstely 1964 ✓, muutos 2005 ✓** |
| W kevätminimi (maalis–huhti) | −0,6 → −24,6 → −3,6 cm | < 0,001 | < 0,001 | 1964, < 0,001 | **säännöstely 1964 ✓, muutos 2005 ✓** |
| Q talvi | +0,00 → +0,13 → +0,09 | < 0,001 | 0,34 | 1960, < 0,001 | **säännöstely ✓** |
| Q kesä | +0,03 → −0,12 → −0,05 | < 0,001 | 0,07 | 1965, 0,001 | **säännöstely ✓** |
| W kesä | −1,4 → +2,4 → +15,4 cm | 1,0 | < 0,001 | 1985, < 0,001 | **muutos 2005 ✓** |
| W syksy | −0,6 → +7,1 → +17,0 cm | 0,10 | 0,03 | 1977, < 0,001 | **muutos 2005 ✓**; B vs A ei |
| W talvi | −0,2 → −0,9 → +7,6 cm | 1,0 | 0,03 | 1980, 0,003 | muutos 2005 ✓, ei kestä herkkyystarkastelua (p 0,11) |
| W vuosiamplitudi | −2,5 → +5,9 → −5,2 cm | 0,12 | 0,06 | 2001, 0,46 | ei merkitsevää eroa |

Herkkyys (talvi edellisen vuoden joulukuulla): Q talvi säilyy (B vs A p 0,0004, Pettitt 1960); W talven C vs B -ero ei säily.

Kuvaileva (Sen, Hamed–Rao, 1964–2025, ei päätöstä, `tulokset/trendit_1964_2025.csv`): Päijänteen kevättaso nousee +6,8 cm/10 v ja kevätminimi +6,7 cm/10 v (p < 0,001);
Iisvedellä kevätminimi +1,7 cm/10 v (p 0,01) ja syksyn taso −2,2 cm/10 v (p 0,008).

## Tulkinta ennakkosääntöjen mukaan

1. **Vuoden 1964 muutos näkyy neljässä muuttujassa** ja ajoittuu säännöstelyn alkuun: Päijänteen kevät painui noin 20–25 cm alemmaksi suhteessa Iisveteen
   (kevätkuoppa). Talvivirtaama nousi Iisveteen verrattuna noin 13 ja kesävirtaama laski noin 15 prosenttiyksikköä (osuutena oman jakson A keskivirtaamasta). Tämä on yhteensopiva säännöstelyn kanssa: vettä juoksutetaan talvella ja kerätään kesäksi.
2. **Vuoden 2005 tienoilla muutos näkyy vedenkorkeuksissa:** kevätkuoppa lähes poistui (−21 → −2,5 cm) ja kesä- ja syystaso nousivat 10–15 cm. Yhteensopiva
   käytäntömuutoksen kanssa, jonka lähteet ajoittavat vuoteen 2005. Virtaamissa vastaavaa eroa ei ole.
3. **Vuoden 2005 muutos on osin trendiä, ei vain porrasta.** Kesän, syksyn ja talven Pettitt-kohdat ovat 1977–1985, eli ero kasvoi jo ennen 2005.

## Rajoitteet

- **Ajoitus ei ole kausaalisuus.** Säännöstely on todennäköisin selitys vuoden 1964 portaalle, mutta valuma-alueiden muut muutokset samaan aikaan (yläpuolisten järvien säännöstely, ojitukset) eivät erotu tällä asetelmalla.
- **Päijänteen "säännöstelyvaikutus" sisältää yläpuolisen säännöstelyn** ja Päijänteen oman suuren viipymän.
- **Päijännetunnelin vedenotto** sisältyy Kalkkisten lähtövirtaamaan jaksoilla B ja C; sen osuutta ei ole vähennetty.
- **Monta muuttujaa ja kaksi vertailua.** Holm korjaa muuttujien määrän kummassakin vertailussa, mutta Pettitt-testejä ei korjattu.
- **Pettitt olettaa riippumattomuuden.** Vuosittaiset vedenkorkeudet ovat autokorreloituneita, mikä liioittelee Pettittin merkitsevyyttä.
