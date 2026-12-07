# K-PÄÄTÖS v0.3 — mittari 1 (lämmön tuotantokustannus)

**7.12.2026** · [poikkeama 2](../K-PAATOS-poikkeama-2.md) · `k_paatos/m1.py` · parametrikuva SHA256 `ba3f4a0b…8e2d` · [JSON](tulokset/k-paatos-v0.3-m1.json)

24 hanketilaa × 8 strategiaa × 2 hintavuotta (2024, 2025) × 2 menetelmää. Kysyntä 2024-säällä huippusovituksella (v0.2). Tulos €/MWh verkkoon toimitettua lämpöä vaihteluvälinä (parametrien ala- ja yläkulma). Mittarit 2–4 ennallaan v0.2:sta.

## H2 ja H4 mittarilla 1: ratkaisemattomat

| | Menetelmä A (hyvitys) | Menetelmä B (hyödynjako) |
|---|---|---|
| H2: tiloja, joissa paras strategia määräytyy | 0 / 48 | 0 / 48 |
| H4: P5a vs. P5b | sama 32, määrittämätön 16 | sama 32, määrittämätön 16 |

Syy on sama kummallakin menetelmällä: lähes jokaiselta strategialta puuttuu vähintään yksi kustannuserä, jolloin sen tulos on vain alaraja. Puuttuvat erät:

- P1: HP2:n modernisointi
- P2: SMR:n käyttö- ja polttoainekulut
- P3, P5a, P5b: HaaS-hinnasta vain myyjän pääoman alaraja
- P4: nesteytyslaitos
- P4b: metanolin hinta
- kaikki tilat, joissa VolagHy tai Mustakorpi: ostolämmön hinta

Ratkaisusääntö (paras = yläraja alittaa kaikkien muiden alarajan) kirjoitettiin ennen tulosten näkemistä, eikä sitä muuteta. Mittari 1 ei siis ratkaise H2:ta eikä H4:ää tällä tietopohjalla, eikä tulos riipu kohdistusmenetelmästä.

## Havainnot (eivät ennakkokirjattuja)

**1. HP2:n modernisoinnin tasapainopiste riippuu SMR:n toteutumisesta.** Ilman hankkeita (ei Mustakorpea, ei VolagHyta):

| SMR | Hintavuosi | P1 €/MWh (A / B) | Halvin muu, alaraja (A / B) | P1:n modernisointi saa maksaa enintään (A / B) |
|---|---|---|---|---|
| myöhässä tai ei | 2024 | 20,0 / 24,8 | 34,8 / 33,6 | 187 / 112 M€ |
| myöhässä tai ei | 2025 | 25,9 / 25,3 | 37,3 / 32,4 | 145 / 89 M€ |
| ajallaan | 2024–2025 | 20,0–25,9 | 10,1–12,4 (P5b) | ei tasapainopistettä |

Tasapainopiste lasketaan 5 %:lla ja 20 vuodella. Kun SMR on ajallaan, halvin muu on P5b:n alaraja, josta puuttuvat SMR:n käyttökulut; ilman niitä P1 ei voita edes nollamodernisoinnilla. Kun SMR myöhästyy, HP2:n modernisointi on halvin lämpö, jos se maksaa alle 89–187 M€. Vertailun vuoksi P2:n FOAK on 200–360 M€.

**2. SMR:n epäonnistuminen nostaa lämmön kustannusta noin 70–80 %** samoissa strategioissa (P2, P3, P5): ilman SMR:ää ja HP2:ta 36,4–37,3 €/MWh (A), koska varakattilat (öljy) ja sähkökattila paikkaavat.

**3. Kulmittain verrattuna P5b on P5a:ta halvempi kaikissa 32 SMR-tilassa** kummallakin menetelmällä ja muissa sama. Tämä on jälkikäteinen vertailu samoilla parametriarvoilla, ei H4:n ratkaisu.

**4. Menetelmän vaikutus on suurin moottoristrategioissa.** Esimerkiksi P6 ilman hankkeita ja SMR:ää: A 37,7–47,8, B 35,3–39,6 €/MWh. Hyvitysmenetelmä tekee moottoreista kalliimpia lämmöntuottajia, koska ne käyvät lämpöjohtoisesti myös halvan sähkön tunteina; hyödynjako siirtää osan kustannuksesta sähkölle.

## Rajaukset

Lämpöjohtoinen ajo (moottorit eivät aja pelkän sähkön takia). Olemassa olevan CHP:n ja varakattiloiden kiinteät kulut ja pääoma puuttuvat kaikista strategioista samalla tavalla. PtX:n lämmöntalteenotto ei ole mukana. Hintavuosi 2025 käyttää 2024-säätä. LNG:n toimituslisä 0–20 €/MWh on hypoteesi. Hyödynjaon viitehyötysuhteet 0,90 / 0,39 ovat hypoteeseja.

## Mitä mittari 1 tarvitsee ratkaistakseen H2:n

Kolme lukua ratkaisee eniten: SMR:n käyttö- ja polttoainekulut (€/MWh), VolagHyn hukkalämmön hinta ja HP2:n modernisoinnin kustannus. Kaksi ensimmäistä ovat sopimuskysymyksiä, joihin julkista lähdettä ei ole; kolmannen voi tarkistaa yhdellä toimittajakyselyllä.
