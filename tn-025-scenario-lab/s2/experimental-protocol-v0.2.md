# TN-025 S2 Experimental Protocol v0.2
7.12.2026 | Kuopio | tutkimusprotokollan päivitys
Täydentää [v0.1](experimental-protocol-v0.1.md) ja [markkinakokeen v0.2](MARKET-ECONOMICS-EXPERIMENT-v0.2.md); niiden hyväksyntäehdot ja K00–K06 järjestys säilyvät. P00–P06 tutkimusperheet säilyvät. Ei uusia kaupunkeja. Ei automaattista investointilupaa.
## Muutokset
Normaalikoe M0 ilman sitovaa keinotekoista tuontikattoa; M1 herkkyys, M2 vahvistettu verkko. Häiriörajat eksplisiittisiä. K00 diagnostiikka osittainen: puuttuva arvo null; lähde-, varasto-, sähkö-, massa- ja taloustaseet sekä päätösaktivaatio täydennettävä. K00:n onnistunut ajo ei yksin läpäise koko porttia.
## K00–K06
K00 lähdekohtainen purku ja regressio; ennen K01 tuntitalous ja päätösmuuttujat. K01 72 h 5/200/10 EUR/MWh, lämpökilpailu, vaihtoehtoiset toteuttamiskelpoiset päätökset ja varantoarvo. K02 2024–2025 normaali historiallinen replay. K03 tuotantorakenne, elinkaari ja investointipolut. K04 tulevaisuus, sopimukset ja reservit. K05 häiriöt luonnollisista varannoista. K06 varautumisen marginaalikustannus ja maksaja. Ei ohiteta portteja.
## K03 Light-alikoe
Vertaa samaa palveluvelvoitetta: kertainvestointi, vaiheittainen, pysähtyminen, lykkäys ja sopimuspohjainen kapasiteetti. Light 1/2/3: elektrolyysi 10/20/30 MW, metanointi 500/1000/1500 kg/h, moottorit 1/2/3, CH4 5/10/15 GWh. Nämä eivät ole lukittuja optimeja. Yhteinen infrastruktuuri, laajennuslisät, rakennusaika, kapasiteettivaje, uusiminen ja jäännösarvo eksplisiittisiä. Ei pelkkää moottorihintaa koko SMR-hintaan. Nollatuki vertailuna; 60 vuoden reaalinen yhteinen horisontti, 30/40 herkkyys. Yritys, kaupunki ja yhteiskunta erikseen.
## Päätösportti
Kaksi positiivista vuosikassavirtaa, 95 % käytettävyys, positiivinen lisä-NPV ja riittävä rahoitus alustavina herkkyysparametreina. Puuttuva tieto lykkää. Ehdot täyttävä vaihtoehto vain arvioitavaksi. Käytetään vain päätöshetkellä saatavilla olevaa tietoa. Toteutunut kassavirta erotetaan ennusteesta; rahoituskyky ei ole sama kuin kannattavuus. Testaa myös pysähtyminen ja epäonnistunut laajennus. Sopimusriskit, vastapuoli ja yhteisviat eksplisiittisiä.
## Näyttö ja tallennus
[Investointitestit](https://github.com/AetherContinuity/ACI-Geno/actions/runs/47719191040): 8/8, ei vuosikytkentää. [Järjestelmäraportti](SYSTEM-REPORT-2026-12-07.md). Säilytä syötteet, hashit, commit, testit, tuntitaseet, epävarmuudet ja vastanäyttö. CI ei ole empiirinen validointi. Ei tulevaisuustiedon vuotoa, kaksinkertaista tuloutusta tai ilmaista polttoainetta. Puuttuva pysyvä tuntiarkisto merkitään avoimeksi. 
