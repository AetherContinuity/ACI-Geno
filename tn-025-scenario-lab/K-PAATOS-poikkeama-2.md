# K-PÄÄTÖS — poikkeama 2: mittarin 1 määritelmä

**7.12.2026** · kirjattu ennen kuin mittaria 1 on laskettu · koskee [K-PAATOS-ennakkokirjaus-v0.1.md](K-PAATOS-ennakkokirjaus-v0.1.md) § 4

Hypoteeseja H1–H4 ja niiden kumoamisehtoja ei muuteta. Ennakkokirjaus nimesi mittarin 1 ("lämmön vuosikustannus €/MWh: muuttuvat kulut ja pääoman annuiteetti") mutta ei kohdistusmenetelmää eikä hintalähteitä. Ne kiinnitetään tässä.

## 1. Määritelmä

Tuotantokustannus euroina verkkoon toimitettua lämmön megawattituntia kohden rakennevuonna. Mukana: pääoman annuiteetti, kiinteä käyttö ja kunnossapito, polttoaineet ja niiden verot, päästöoikeudet fossiilisille, ostosähkö (sähkökattila, elektrolyysi, apulaitteet) tuntihinnalla siirtomaksuineen ja veroineen, ostolämpö sopimushinnalla. Ei mukana: jakeluverkko, ALV, omistajan tuotto. Asiakashinta ei ole mittari 1.

Varmuutta ei hinnoitella; se on mittareissa 2 ja 3.

## 2. Kaksi kohdistusmenetelmää, molemmat raportoidaan

- **A, hyvitysmenetelmä.** CHP:n ja moottoreiden myyty sähkö vähennetään kustannuksista FI day-ahead -tuntihinnalla. Kaikki jäljelle jäävä kustannus on lämmön.
- **B, hyödynjakomenetelmä.** CHP:n ja moottoreiden polttoaine ja pääoma jaetaan lämmön ja sähkön kesken siinä suhteessa, jossa ne kuluttaisivat polttoainetta erillistuotannossa: lämpö Q/η_l, sähkö E/η_s, viitehyötysuhteet η_l = 0,90 ja η_s = 0,39 (rekisterissä H-luokka, lähde varmennetaan ennen ajoa). Sähkön myyntituloa ei vähennetä lämmön kustannuksesta.

H2:n ja H4:n mittari 1 ratkaistaan kummallakin menetelmällä erikseen. Jos ratkaisu eroaa menetelmien välillä, se raportoidaan menetelmäriippuvaisena eikä kumpaakaan valita jälkikäteen.

## 3. Hintalähteet

| Erä | Lähde | Skenaariot |
|---|---|---|
| Sähkö | ENTSO-E A44 FI day-ahead, tunti (aci-entsoe-proxy) | toteutunut 2024 ja toteutunut 2025, ei ennustetta |
| Sähkön siirto ja vero | Savon Voiman SJ-hinnasto 1.6.2026 (M010-021D); sähkövero rekisteristä | |
| Metsähake | Tilastokeskus 12gb (käyttäjähinnat energiantuotannossa, ei alv) | vuosien 2024 ja 2025 keskiarvo |
| Kevyt polttoöljy | Tilastokeskus 13p7 tai 12ge (ilman alv) | sama |
| Maakaasu / LNG | Tilastokeskus 12gw (siirtoverkkoasiakkaat, ei veroja) | sama |
| Biometaani ja bio-LNG | Gasum ja Suomen Lantakaasu (St1): julkinen hinta, jos löytyy | muuten tasapainopiste |
| Metanoli | ei julkista | tasapainopiste (poikkeama 1) |
| Päästöoikeus | julkinen EUA-hintasarja, vuosikeskiarvo | sama |
| Polttoaineverot | Verohallinnon energiaverotaulukko | voimassa oleva |

Puuttuva hinta on `?`, ja tulos raportoidaan osasummana tai tasapainopisteenä, ei nollana.

## 4. Laskenta

Tunneittainen ajojärjestys rakennevuonna kummallakin hintavuodella: ansiojärjestys muuttuvan kustannuksen mukaan (ei kiinteä järjestys kuten v0.1–v0.2), SMR ja ulkoinen lämpö ensin sopimusehtojen mukaan. Kysyntä v0.2:n huippusovituksella.
