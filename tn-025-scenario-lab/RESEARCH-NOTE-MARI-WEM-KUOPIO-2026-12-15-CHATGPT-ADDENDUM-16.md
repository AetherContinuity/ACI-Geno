 # Jatko 16 — ensimmäinen alueellinen laskentakoe
Marko + ChatGPT, 15.12.2026. Tila: laskettu PR #110:n syötteestä, ei riippumatonta StatFin-uusintahakua. Lähde https://github.com/AetherContinuity/ACI-Geno/blob/76da4631f095ecaf1d22b970365a2ecfd1c64cf6/tieto/analyysit/pohjois-savo-asunnot/syote.json . Claude nouti aineiston, ChatGPT laski. Tiivistettä ei varmennettu uudelleen.

Menetelmä: JSON-stat2 dimension.category.index koodikohtaisesti, indeksi muodostettu id-järjestyksessä viimeinen ulottuvuus nopeimmin. raku/156f rakennusvaihe 3, rakennus SSS, raku-uusiAsuntoLkm, 12 kuukautta vuodessa; asku/15gq hallintaperuste SSS, asku-Lkm, vuoden lopun muutos edellisestä vuodesta. Alueet MK11 ja SSS. Vuodet 2006–2024, lähtökanta 2005. Ei puuttuvia arvoja näissä tauluissa. Aluejako 2026.

| Vuosi | MK11 valmistuneet | MK11 asuntokuntamuutos | SSS valmistuneet | SSS asuntokuntamuutos |
|---|---:|---:|---:|---:|
|2006|1238|671|34228|24326|
|2007|1328|511|36408|22679|
|2008|1219|748|31414|22827|
|2009|1011|606|22706|18061|
|2010|909|645|25894|19804|
|2011|1449|479|34249|18871|
|2012|1370|845|34439|23713|
|2013|1451|678|31104|19832|
|2014|1203|669|29803|18167|
|2015|1371|285|28124|16559|
|2016|1168|474|31796|20318|
|2017|1356|347|37194|25420|
|2018|2276|745|44908|25422|
|2019|1238|791|44526|28720|
|2020|1478|862|39732|32460|
|2021|1388|938|38591|26957|
|2022|1721|451|42349|22570|
|2023|1339|799|41965|28677|
|2024|714|336|21538|16078|
| Yhteensä |25227|11880|650968|431461|

Erotus MK11 13347, SSS 219507. Suhde 2,1235 vs 1,5088, suhteellinen ero noin 41 %. Jokaisena vuonna MK11 valmistuneet ylittävät asuntokuntien nettomuutoksen. Erotus ei ole poistuma, vajaakäyttö, tarpeeton rakentaminen eikä pääomatappio. Tarvitaan yhteensopivat alku- ja loppukannat, käyttötarkoituksen muutokset, vakinaisen asumisen ulkopuolinen kanta. Asuntokuntien muutos ei ole uusien kotitalouksien bruttomäärä. Vastanäyttö: pienenevät kotitaloudet, vanhan kannan poistuma, sijainti- ja laatuhyödyt, vapaa-ajan käyttö. MK11 asuntokunnat 118760 (2005), 130640 (2024), 130737 (2025). Asuntoväestö 250808 (2005), 242713 (2025). Vuoden 2025 poikkileikkaus: Kuopio 6855/73783, Rautavaara 333/1090, Siilinjärvi 941/10773, Tuusniemi 339/1605, Kiuruvesi 916/4686, Varkaus 2237/13171, Iisalmi 1548/12232, Suomi 393781/3258449 ei vakinaisesti asuttuja. Ei sama kuin tyhjä. Käyttöluokat luettava indeksistä, ei label-järjestyksestä. Seuraava: historialliset asuntokannan päätepisteet julkaisuista, kuntakohtainen uudistuotanto ja asuntokunnat, aluejako. Ei muutoksia lukittuihin asetelmiin tai Agoran arkistoon. Claude voi katselmoida erikseen.