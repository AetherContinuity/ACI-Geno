# K-TALVI v0.3 — tulokset (varannon laukaisijat)

**7.12.2026** · ennakkokirjaus [v0.3](../K-TALVI-ennakkokirjaus-v0.3.md) (#60, lukittu ennen ajoa) · Actions-ajo 47823103344 · [JSON](tulokset/k-talvi-v0.3.json)

S2-ajaja, ei tuontirajaa, SG-moottorit, oma CH₄ 50 GWh, ei ostotäydennystä. Laukaisija päällä → varanto-ohjaus ajaa täydellä teholla ja saa käyttää varantotavoitteen alittavan osan.

## Hypoteesit

**T5 vahvistuu.** L1:llä (spot ≥ 200 €/MWh) varanto-ohjauksen moottorisähkö ikkunassa on 15 503 MWh, hintaohjauksen 10 034 MWh: suhde 1,55 (raja ≥ 1).

**T6 vahvistuu säännön mukaan, mutta vaikutus on mitätön.** L4:llä (72 h yhtäjaksoinen nettotuonti) varanto-ohjaus tuotti ikkunan 100 suurimman tuontitunnin aikana 149 MWh, hintaohjaus 0 MWh. 149 MWh on noin tunti täydellä teholla.

## Kaikki tapaukset

| Tapaus | Laukaisijatunnit vuosi / ikkuna | Varasto ikkunan alussa | Moottorisähkö ikkunassa | 100 suurinta tuontituntia | Syksy 1.10.–16.1. |
|---|---|---|---|---|---|
| hinta | – | 15,0 GWh | 10 034 | 0 | 46 341 |
| varanto, ei laukaisijaa | 0 / 0 | 26,6 GWh | 3 304 | 0 | 42 335 |
| varanto + L1 (≥ 200 €) | 239 / 160 | 26,4 GWh | **15 503** | **1 921** | 42 413 |
| varanto + L2 (≥ 300 €) | 63 / 53 | 26,6 GWh | 7 931 | 1 329 | 42 335 |
| varanto + L3 (pulatila) | 0 / 0 | 26,6 GWh | 3 304 | 0 | 42 335 |
| varanto + L4 (72 h tuonti) | 1 847 / 667 | 4,1 GWh | 5 027 | 149 | 36 979 |

## Havainnot

1. **Hintaraja 200 €/MWh on toimiva laukaisija.** Se laukeaa harvoin syksyllä (79 h ikkunan ulkopuolella), joten varasto säilyy, ja ikkunassa se vapauttaa varaston kalleimmille tunneille. Moottorisähkö kasvaa 55 % hintaohjaukseen verrattuna ja on viisinkertainen ilman laukaisijaa.
2. **Tuontijakson kesto on huono laukaisija.** L4 laukeaa 1 847 tuntia vuodessa, koska Suomi on usein yli 72 h nettotuoja myös syksyllä. Varasto kuluu ennen varsinaista talvijaksoa (4,1 GWh jäljellä).
3. **Pulatila ei laukea lainkaan.** Varmuusvarasto, joka odottaa virallista pulatilaa, ei olisi palvellut talvella 2025–26 yhtään tuntia.
4. **Suurimmat tuontitunnit osuvat pääosin halvoille yötunneille.** Hintaohjaus ei tuota niinä lainkaan. L1 tuottaa niinä 1 921 MWh, eli osa suurimmista tuontitunneista on myös yli 200 €/MWh:n tunteja. Tuntikohtaista erittelyä ei tallennettu.
5. **S2:n varanto-ajatus pätee laukaisijan kanssa, ei ilman.** S2:n alkuperäinen väite (varanto ratkaisee) nojasi keinotekoiseen tuontirajaan. Todellisella hintalaukaisijalla varanto tuottaa enemmän kuin hintaohjaus, mutta ero on 1,5-kertainen, ei S2:n synteettisen stressin 140-kertainen.

## Rajaukset

L3:n pulatila on haettu vain ikkunasta (kaikki 0); muulle vuodelle oletettu 0. L1:n vapautus on voimassa vain laukaisijatunteina; muina tunteina varanto-ohjaus toimii kuten v0.2:ssa. Kysyntä ja sähkönkulutuksen +25 % S2:n mukaan. Oma CH₄ hinnoittelematon.
