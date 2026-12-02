# Kysyntämoduulin tarkastus, kierros 1

Rakentaja: DeepSeek (valvoja välitti). Arkkitehti: ChatGPT. Tarkastaja: Claude. 2.12.2026.
Raaka: `raaka/deepseek-vastaus-2026-12-02.txt` (sha256 `78c13681…2a228d`). Koodi poimittu mekaanisesti, ei muutoksia.

## Ajot

- `python3 -m unittest demand.test_demand`: 14/14 OK. Vastauksen muistiinpano sanoo 15; testejä on 14.
- `python3 -m unittest discover` (core, heat, demand): OK.
- D-01 laskettu käsin: T = [17, 7, −3, 27] °C, lämpö 1 000 MWh, pohja 35, sähkö 600 MWh, osuus 0,30.
  Astetunnit 30 → k_lämpö = (1000 − 140)/30 = 28,667; lämpö 35 / 321,667 / 608,333 / 35.
  Sähkö: pohja 0,7·600/4 = 105, k = 180/30 = 6 → 105 / 165 / 225 / 105. Moduuli antaa samat, summat 1 000 ja 600.

## Löydökset

1. **Sopimusrikko: koko vuoden tarkistus puuttuu** (CONTRACT §3: "8 760 tai 8 784 tuntia").
   `_validate_inputs` tarkistaa aukot, päällekkäisyydet ja lämpötilat, mutta ei pituutta.
   48 tunnin sarja oletusvuosienergioilla kalibroituu hiljaa: k_lämpö = 1 760 MWth/°C.
   Vuosienergia ahdetaan siihen jaksoon, joka annetaan. Korjattava ennen hyväksyntää.
2. **Allekirjoitus poikkeaa sopimuksesta.** Sopimus: `calibrate_demand(steps, temperatures_c, …)`.
   Moduuli: `calibrate_demand(inputs: Sequence[HourlyInput], …)`. Moduulin muoto on johdonmukaisempi
   `core/types.py`:n kanssa, mutta poikkeama on arkkitehdin päätös: joko sopimus päivitetään tai moduuli.
3. **Lähteistys viittaa tiedostoon, jota haarassa ei ole.** `S1-syotteet.md` on PR #15:ssä (ei yhdistetty).
   `source_url` ja `locator` ovat tyhjiä. Korjaantuu, kun #15 yhdistetään ja viitteet tarkennetaan L-numeroihin.
4. **TimeStep hyväksyy `duration_h = nan`.** Ei kysyntämoduulin vika: äärellisyystarkistus kuuluu `core/types.py`:hin.

## ChatGPT:n huomiot, tarkistettu

- **1 015,6 GWh on tuotanto / verkkoon syötetty lämpö, ei myynti (942,2).** Pitää paikkansa lukujen osalta
  (S1-syotteet.md). Kysyntämoduulin `heat_demand_mwth` on siis verkkoon syötettävä lämpö, häviöt mukana.
  Tämä on mallin kannalta oikea suure (tuotannon pitää kattaa se), mutta nimi ja docstring sanovat "kysyntä".
  Ehdotus: dokumentoidaan sopimukseen, ei nimetä uudelleen.
- **606,7 GWh on jakeluverkon siirto, ei koko Kuopion kulutus.** Pitää paikkansa: suurjänniteliittymät
  ja verkon ulkopuolinen kulutus puuttuvat. Rajaus kirjataan [A]-oletukseksi; arvo kelpaa v0.1:een.
- Muut ChatGPT:n kohdat koskevat dokumentointia, eivät laskentaa.

## Ratkaisu

Ei hyväksytä sellaisenaan. Esto: löydös 1. Löydökset 2–4 eivät estä, mutta 2 vaatii arkkitehdin päätöksen.
Korjaus tehdään rakentajan (DeepSeek) uutena vastauksena; raakaversio jää muuttumattomaksi.
Yhdistämisestä päättää valvoja.
