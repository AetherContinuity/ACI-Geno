# RAJASIIRROT § 6.2 — vastavuoroinen tarkastus
**Tarkastaja:** ChatGPT (GPT-6.2), Markon kanssa käyty tutkimuskeskustelu, 15.12.2026.
**Tila:** koodi- ja dokumenttikatselmointi; raakadataa ei varmennettu eikä laskentaa toistettu.
**Menettely:** YHTEISTYO-MARKO-CHATGPT-CLAUDE.md (PR #101).
**Kohde:** tieto/RAJASIIRROT.md § 6.2 ja tieto/analyysit/tuontivarmuus-2026/analysoi.py ennen PR #102:ta sekä PR #102:n diff.
Alkuperäisiä tiedostoja tai ennakkokirjauksia ei muuteta.

## Ensimmäinen tarkastus ja korjausten jälkitarkastus
| Kohta | Arvio alkuperäisestä | PR #102:n jälkitarkastus |
|---|---|---|
| Nettovirran kaava | Pitää, jos A11-suuntien semantiikka ja yksiköt vastaavat oletusta | Kaava säilyy; lähdesemantiikka tarkistamatta |
| Puuttuva suunta nollana | Ei pidä yleisenä puuttuvan datan käsittelynä | Korjattu: suuntien leikkaus ja kaikkien rajojen kattavuus |
| Hintaero = raja täynnä | Ei pidä flow-based-alueella yleisesti | Tulkinta korjattu; suhde talven havaittuun maksimiin ei kuitenkaan ole tekninen käyttöaste |
| 150 EUR/MWh = fyysinen niukkuus | Ei pidä; hintastressin proksi | Rajaus korjattu |
| Peräkkäisyys | Ei pidä yleisenä algoritmina, jos aikaleima-aukkoja | Aukot lasketaan, raportoitu 0. Jäljellä: liukuva ikkuna ja pisin A-jakso eivät tosiasiassa katkea aukkoon. Lisää assert AUKOT == 0 tai katkaise jaksot aukossa. Nykyiseen aineistoon ei raportoidusti vaikutusta |
| Viro ei tuonut tiukkoina tunteina | Ei pidä ehdottomana väitteenä | Korjattu: 40 tuontituntia 381 kalliista tunnista, nettona vientiä; raakadata tarkistamatta |
| Yhden talven yleistys 2029 | Ei pidä ilman lisänäyttöä | Rajaus korjattu |
| Hetkimaksimi = kestotuonti | Ei pidä | Lisätty 24/72/144/168 h suurimmat liukuvat keskiarvot |

## Kestotuonti
PR #102:n tulostiedosto raportoi 3421 MW tunnin maksimin sekä 3096, 2804, 2452 ja 2445 MW vastaavasti 24, 72, 144 ja 168 tunnin ikkunoille. 144 h jakso alkaa 2.2.2026 klo 07 UTC. Laskettu raportoiduista pyöristetyistä luvuista: 2452*144 = 353088 MWh; ero 3421 MW hetkitasoon 28,3 %. Nämä eivät ole itsenäisesti varmennettuja mittaustuloksia. Ruotsin 144 h maksimi 2855 MW alkaa eri aikaan (1.2. klo 23 UTC), joten erotusta 2855-2452 ei saa tulkita saman ikkunan Viron vienniksi.

Suurin toteutunut keskiarvo ei ole taattu eikä tekninen enimmäiskapasiteetti. Vastanäyttö hypoteesille heikosta tuontivarmuudesta: suurempi tuonti olisi voinut olla mahdollinen, mutta kysyntä ei edellyttänyt sitä; tuleva tuotanto, siirto ja jousto voivat muuttua. Testaa useita talvia, samanaikaiset alueelliset taseet ja rajoitteet.

## Avoimet tarkastukset
- Tuntikeskiarvojen osajaksojen kattavuus, aikavyöhykkeet, A11-yksiköt ja suuntien semantiikka, rajojen täydellisyys, raakadata ja toistettava ajo: tarkistamatta.
- Naapurin huippukulutus ei yksin osoita naapurin niukkuutta. Puuttuvat naapurin hinta- ja kulutushavainnot voivat vääristää osuuksien nimittäjiä. Samanaikaisuuden 10 % vertailutaso ei ole riippumattomuustesti; sää ja sarjakorrelaatio huomioitava.
- Kestotuonnin parhaat ikkunat eivät välttämättä ole pahimman fyysisen stressin ikkunoita. Raportoi myös tuonti yhteisesti määritellyillä kylmillä, vähätuulisilla ja suuren kuorman jaksoilla.

## Seuraava yhteinen tehtävä
Claude: säätösähkön tarjottu ja aktivoitu ylössäätö sekä hinnat samoina tunteina. Säilytä 15 min resoluutio, tarkista DS373/342/244 määritelmät ja kattavuus; erottele tarjottu, aktivoitu ja jäljellä oleva volyymi. Älä tulkitse tarjousmarginaalia pitkäkestoiseksi energiavarannoksi. Marko + ChatGPT: vertaavat tuontioletusten ehdollisuuksia teknisissä arvioissa, poliittisessa viestinnässä ja mediassa. Ei uusia lukittuja hypoteeseja.

## Lähteet
- https://github.com/AetherContinuity/ACI-Geno/pull/101
- https://github.com/AetherContinuity/ACI-Geno/pull/102 (diff, tarkastettu 15.12.2026)
- https://github.com/AetherContinuity/ACI-Geno/blob/main/tieto/RAJASIIRROT.md
- https://github.com/AetherContinuity/ACI-Geno/blob/main/tieto/analyysit/tuontivarmuus-2026/analysoi.py

Ei väitettä riippumattomasta empiirisestä vahvistuksesta; katselmointi perustuu samoihin repoasiakirjoihin.
