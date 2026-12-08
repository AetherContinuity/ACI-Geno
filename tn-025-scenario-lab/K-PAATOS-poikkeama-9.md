# K-PÄÄTÖS — poikkeama 9: Light-mitoitus ja halpojen tuntien kato

**8.12.2026** · kirjattu ennen ajoa · lukitaan yhdistämällä · jatkaa [poikkeamaa 8](K-PAATOS-poikkeama-8.md) ([tulokset](K-PAATOS-tulokset-p8.md))

Hypoteeseja H1–H4 ja lukittuja tuloksia ei muuteta. Herkkyysajo, raportoidaan erikseen. Varastosimulointi on poikkeaman 8 `simulate_storage` sellaisenaan.

## 1. Kysymys

Poikkeaman 8 mukaan Light 1:n rajoite on tuotetun metaanin määrä, ei hinta, ja korkein PtX-kynnys oli aina paras. Kuinka suuri elektrolyysi yhden moottorin (18,4 MW) ja 5 GWh:n varaston rinnalle kannattaa, ja mikä on varmuuspohjan hinta? Lisäksi: kestääkö tulos sen, että halpoja tunteja on tulevaisuudessa vähemmän, kun joustavaa kulutusta (VolagHy, datakeskukset, muu elektrolyysi) tulee lisää?

## 2. Ruudukko

- Elektrolyysi 10, 20 ja 30 MW. Metanointi 50 kg/h per MW (Light 1:n suhde). Talteenoton pääoma skaalataan metanoinnin mukaan (poikkeama 6).
- Moottori 1 kpl, varasto 5 GWh, kuten Light 1:ssä. P6c samalla moottorilla ja varastolla.
- Varmuuspohja 25, 50 ja 75 %.
- PtX-kynnys q 25, 40 ja 60 %.
- Halpojen tuntien kato: "ei" ja "P25-lattia", jossa vuoden alimman neljänneksen tuntihinnat nostetaan vuoden 25 %:n kvantiiliin. Lattia koskee kaikkia strategioita (sähkökattila, CHP:n sähkötulo, PtX). Se on karkea kuva kadosta, ei hintaennuste.
- Vuodet 2024 ja 2025, kulmat low ja high, biogeeninen ETS 0/1. Kaasu ajovuoden hinnalla.

## 3. Raportointi

- Kullekin solulle P7, P6c, kääntöpiste s* parasta vertailukohtaa vastaan ja option hinta P7 − P6c (M€/v) avustuksilla 0–60 %.
- Paras mitoitus (pienin option hinta 60 %:n avustuksella) kussakin vuosi × kulma × ETS × kato -yhdistelmässä, sekä kuinka usein kukin elektrolyysikoko, pohja ja kynnys on paras.
- Varmuuspohjan hinta: option hinnan ero pohjien 25 % ja 75 % välillä samassa solussa.
- Vaje, pohjan käyttö ja öljylämpö raportoidaan, jos niitä esiintyy.

## 4. Rajaukset

Kuten poikkeamassa 8. Lisäksi: metanoinnin ja elektrolyysin suhde on kiinteä, moottorin kokoa ja varaston kokoa ei vaihdella, ja kadon kuva on yksinkertainen lattia. Testiajo (200 h) tarkisti vain toimivuuden.
