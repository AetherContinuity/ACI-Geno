# K-PÄÄTÖS — poikkeama 8: P7 varaston tunnittaisella taseella

**8.12.2026** · kirjattu ennen ajoa · lukitaan yhdistämällä · korvaa [poikkeaman 7](K-PAATOS-poikkeama-7.md) korjauksen, joka jäi ratkaisemattomaksi ([tulokset](K-PAATOS-tulokset-p7.md))

Hypoteeseja H1–H4 ja lukittuja tuloksia ei muuteta. Herkkyysajo, raportoidaan erikseen. Tarkoituksella yksinkertainen ensimmäinen versio ("mäkistartti"): sääntöpohjainen, kausaalinen ajo, ei optimointia. Korjaukset tehdään myöhemmin uusina poikkeamina.

## 1. Muutos

P7 (Satama- ja Light 1 -koko) ajetaan uudella simuloinnilla `k_paatos/v08.py: simulate_storage`, joka on v0.4:n `simulate` täydennettynä varaston taseella. S2:n `chronology.py` on lämpövaraston kehys eikä sovellu suoraan, joten tase toteutetaan tässä samalla periaatteella: tunnin päätöksen tekee vain sillä hetkellä tiedossa oleva tila.

- **Varasto:** kapasiteetti `satama_storage_mwh` (Satama 15 GWh, Light 1 5 GWh). Alkaa täytenä 1.1. Alkuvaraston arvo on vuoden PtX-tuntien keskimääräinen jälleenhankintahinta.
- **PtX:** ajaa, kun spot ≤ vuoden hintakvantiili q ja varastossa on tilaa tunnin tuotannolle. Tuotanto = min(elektrolyysi × ketjun hyötysuhde, metanoinnin kapasiteetti). q = 10 %, 25 % ja 40 % (pyyhkäisy). Kynnys lasketaan koko vuoden hinnoista. Tämä on ainoa tulevaisuustieto, ja se vastaa vuosisuunnitelman kynnystä.
- **Varaston keskihinta:** painotettu, päivittyy jokaisella tuotantotunnilla (sähkö + verkkomaksu + vero lk 2) / hyötysuhde.
- **Moottorit:** polttavat vain varastossa olevaa kaasua. Ansiojärjestyksessä polttoaineen hinta on varaston keskihinta + lämmöntuotannon kaasuvero. Ei LNG-lisää eikä päästöoikeutta.
- **Varmuuspohja:** taloudellinen ajo, sekä lämpö että pelkkä sähkö, vain pohjan yläpuolelta (pohja 50 % kapasiteetista, luokka H). Pohjan alapuolinen kaasu käytetään vain, jos lämpöä ei muuten saada, eli kaikkien muiden yksiköiden ja varakattiloiden jälkeen. Pohja on varmuusvarasto, ei kaupankäyntivarasto.
- **Kassavirta:** PtX-sähkö maksetaan ostohetkellä. Loppuvaraston muutos (loppu − alku) arvostetaan loppuhetken keskihintaan: ylijäämä hyvitetään, vaje veloitetaan.
- **Pääoma:** v0.4:n `fixed_costs` ilman PtX-tunteja (ketjun ja varaston pääoma, moottorit). Sähkökulu lisätään simuloinnista.

P0, P1c ja P6c kuten poikkeamassa 6. Ruudukko: koot × vuodet 2024 ja 2025 × kulmat × biogeeninen ETS 0/1 × kaasutasot × q. Kääntöpiste, avustusosuudet ja option hinta kuten poikkeamassa 6.

## 2. Mitä raportoidaan lisäksi

PtX-tunnit, varaston keskihinta, moottorien polttoaine, pelkkä sähköajo, varaston alku, loppu ja minimi, pohjan alapuolinen käyttö sekä öljylämpö. Jos jossain tapauksessa on lämpövajetta, se raportoidaan.

## 3. Tunnetut rajaukset

Sääntöpohjainen ajo ei ole optimaalinen. Kynnys q on vuositason, ei kausittainen. Varmuuspohja 50 % on valinta, ei johdettu. Nesteytyksen, vastaanoton ja CO₂-puskurin pääoma puuttuu edelleen. Kaasuvero oletetaan e-metaanille.

## 4. Testiajon vaikutus määrittelyyn

Toteutus tarkistettiin 400 tunnin testiajolla (tammikuu 2024). Testin tulosteesta korjattiin kaksi virhettä ennen kirjausta: (1) alkuvarasto oli hinnoiteltu nollaksi ennen ensimmäistä tuotantotuntia, jolloin moottorit polttivat sen ilmaisena; (2) varmuuspohja koski vain pelkkää sähköajoa, jolloin lämpöajo tyhjensi varmuusvaraston tammikuussa. Vuositason tuloksia ei katsottu.
