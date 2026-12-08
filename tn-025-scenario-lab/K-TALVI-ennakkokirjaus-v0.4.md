# TN-025 K-TALVI v0.4 — pitkä LNG-katko

**Ennakkokirjaus v0.4** · 8.12.2026 · lukitaan yhdistämällä · ei ajettu · jatkaa [v0.2](K-TALVI-ennakkokirjaus-v0.2.md)–[v0.3](K-TALVI-ennakkokirjaus-v0.3.md):ta

## 1. Miksi

K-TALVI v0.2 osoitti, että LNG-täydennys ratkaisee keston yhdellä 753 tunnin tuontijaksolla. K-PÄÄTÖS-poikkeamien 8–10 mukaan oma tai hankeyhtiön PtX maksaa ostokaasua enemmän, ja ainoa perustelu sille on varmuus. Varmuuden ero näkyy vasta, kun LNG:tä ei saa pitkään aikaan: ostokaasuratkaisu (P6c) tyhjenee eikä täyty, mutta PtX täyttää varaston tapahtumien välillä. Tätä tilannetta ei ole ajettu.

## 2. Asetelma

- Vuosi tunneittain: sää 2024, hinta 2024 ja 2025, kulmat low ja high. Kysyntä K-PÄÄTÖKSEN huippusovituksella, tila Mustakorpi ei ja VolagHy ei.
- Kuopion Energialla on kaikissa tapauksissa sama kalusto: HP3, hakekattila, yksi moottori (18,4 MWe) ja 5 GWh:n varasto, joka alkaa täytenä 1.1.
- Varaston tase ja ajosäännöt kuten poikkeamassa 8. Lisäksi K-TALVI v0.3:n L1-laukaisija: tunteina, joina spot on vähintään 200 €/MWh, pelkkä sähköajo saa käyttää myös 50 %:n varmuuspohjaa.
- **Tapaukset:**
  - **P6c:** täydennys vain LNG:llä.
  - **Oma 10 MW:** täydennys vain omalla PtX:llä.
  - **Hankeyhtiö 20 MW ja 50 MW:** täydennys hankeyhtiön tuotannosta, kun sillä on tilaa varastossa, ja lisäksi LNG:llä normaalitilassa.
  - PtX ajaa halvimpina 60 %:na vuoden tunneista.
- **Tilat:** LNG saatavilla (varasto täytetään joka tunti) / LNG poikki koko vuoden.

## 3. Mittarit

1. Moottorisähkö tunneilla, joina spot on vähintään 200 €/MWh (MWh), ja näistä tunneista se osuus, jolla moottori tuotti.
2. Varaston minimi, tunnit pohjan yläpuolella ja tunnit tyhjänä.
3. Moottorisähkö yhteensä, lämpövaje ja öljylämpö.

## 4. Hypoteesi

**T7.** Tilassa LNG poikki oman 10 MW:n moottorisähkö yli 200 €/MWh:n tunneilla on vähintään kaksinkertainen P6c:hen verrattuna, kummallakin hintavuodella ja kulmalla. Hypoteesi kumoutuu, jos suhde on jossain yhdistelmässä alle 1,5. Muut tulokset raportoidaan ratkaisemattomina. Hankeyhtiötapaukset raportoidaan ilman hypoteesia.

## 5. Rajaukset

Pitkä katko kuvataan koko vuoden pituisena, koska malli ajaa kalenterivuoden. Lämmityskauden alku ja loppu ovat siis samassa vuodessa, ja varasto alkaa täytenä tammikuussa. Hankeyhtiön tuotanto oletetaan Kuopion Energian käytettäväksi aina, kun varastossa on tilaa. Kustannuksia ei raportoida; ne ovat poikkeamissa 8–10. Testiajo (300 h) tarkisti vain toimivuuden. Koodi: `k_paatos/v12.py`.
