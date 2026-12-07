# K-PÄÄTÖS — poikkeama 4: mittarin 2 ajojärjestys kylmimmällä viikolla

**7.12.2026** · kirjattu ennen v0.5-ajoa · koskee [ennakkokirjauksen](K-PAATOS-ennakkokirjaus-v0.1.md) § 4 mittaria 2 ja [v0.4-tuloksia](K-PAATOS-tulokset-v0.4.md) § 4

Hypoteeseja H1–H4 ja niiden kumoamisehtoja ei muuteta. Mittarin 1 (lämmön hinta) tunneittainen ajo pysyy ennallaan. Muutos koskee vain mittarin 2 ikkunaa, kylmintä 168 tuntia.

## 1. Syy

Mittarin 2 ikkunassa yksiköt ajetaan kiinteässä järjestyksessä lämmön tarpeen mukaan (`run_k_paatos.dispatch`, ORDER). Tämä tuottaa kaksi virhettä, jotka vääristävät samaa mittaria:

1. **Moottorit eivät aja.** Polttoaine kohdistetaan tunneille, joilla tuonti on suurin (v0.2), mutta moottorit ovat järjestyksessä hakekattilan jälkeen. Kun P1c:n, P6c:n, P7:n tai P7s:n 200 MWth:n kattila kattaa lämmön, moottorit tuottavat nolla megawattia. v0.4:ssä P6c:n ja P7:n tuontihuippu on siksi sama kuin P1c:n (86 MW vuoden 2024 säällä, 74 MW talvella 2025–26), vaikka niillä on 55 MWe ohjattavaa sähköä.
2. **Sähkökattila ajaa ennen öljykattiloita.** Niukimmillakin tunneilla sähkökattila (60 MW) ajaa ennen varakattiloita, ja sen kulutus lasketaan tuontiin. Tämä nostaa tuontihuippua niissä strategioissa, joissa lämpöteho ei muuten riitä: P0, P2-50 ja P6. Todellisuudessa sähkökattilaa ei ajeta, kun tuonti on kireimmillään.

Kumpikin virhe heikentää näiden vaihtoehtojen sähkötulosta P1c:hen verrattuna. Mittarin 2 vertailu on siksi vino P1c:n hyväksi.

## 2. Korjattu ajojärjestys mittarin 2 ikkunassa

1. **Moottorit ajavat sähkön tarpeen mukaan polttoainetunneillaan.** Tunneilla, joille polttoaine on kohdistettu (kohdistussääntö v0.2 ennallaan), moottorit ajavat täydellä teholla riippumatta lämmön tarpeesta.
2. **Moottorien lämpö syrjäyttää ensin ei-sähköä tuottavat yksiköt** järjestyksessä varakattilat, sähkökattila ja hakekattila. CHP-yksiköitä (HP2, HP3) se ei syrjäytä, koska se pienentäisi niiden sähköä (v0.1:n virhe). Lämpö, jolle ei ole tilaa, hukataan. Hukattu lämpö ja hukkajäähdyttimen huipputeho raportoidaan.
3. **Sähkökattila ajaa ikkunassa viimeisenä**, varakattiloiden jälkeen. Ikkuna on määritelmän mukaan vuoden niukin viikko, joten erillistä niukkuusmerkkiä ei tarvita.
4. **Uusi järjestys ikkunassa:** SMR, ulkoinen lämpö, kausittainen ulkoinen lämpö, CHP, moottorit (polttoainetunneilla pakotettuina), hakekattila, varakattilat ja viimeisenä sähkökattila.

Vikatilanteen mittari (mittari 3) käyttää yhä v0.4:n järjestystä, koska se mittaa lämpövajetta eikä tuontia.

## 3. Raportointi

- Mittari 2 raportoidaan **molemmilla säännöillä rinnakkain**: v0.4 (kiinteä lämpöjärjestys) ja v0.5 (tämä poikkeama). Kumpaakaan ei valita jälkikäteen.
- Raportoitavat suureet: tuontihuippu, keskimääräinen tuonti, ikkunassa hukattu lämpö, moottorien ajotunnit ja ikkunan lämpövaje. Lämpövajeen pitää pysyä ennallaan. Jos uusi järjestys tuottaa lämpövajetta, se on virhe, ja se raportoidaan.
- H2 arvioidaan mittarilla 2 kummallakin säännöllä. Jos tulos eroaa sääntöjen välillä, se raportoidaan sääntöriippuvaisena.

## 4. Mitä tämä ei muuta

- Moottorien polttoainemäärä ikkunassa pysyy ennallaan (`satama_storage_mwh`, P6o:lle sama oletus).
- Moottorien sähköajon talous kuuluu mittariin 1, ja se lasketaan siellä jo v0.4:n mukaisesti.
- Tuonnin laskentatapa pysyy ennallaan: kuorma plus sähkökattila miinus CHP:n ja moottorien tuotanto.
