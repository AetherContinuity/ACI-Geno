# Lämpövaraston kokoiterointi, Kuopio 2024 (22.12.2026)

Työtila-ajo, commit a4908ba + tämä PR, `malli/run_buffer_size_2024.py` (71 s, 48 ajoa). Tulos
`S1-buffer-size-2024-result.json` (sha256 `89f534d773df516d67aef32ed081b4f902390961a29ccb3275303625a511e622`), sisältää parametri- ja säädösrekisterin snapshotit.

**Kysymys.** Kuopiossa ei tunneta valmista luolaa, johon 15 GWh:n varasto mahtuisi (Savilahden varikkoluola on
Luola-liikuntakeskus ja väestönsuoja; Verotoimiston luola on noin 0,1–0,2 GWh ja pohjaveden täyttämä). Mikä koko
kannattaa, kun investointi otetaan mukaan?

**Menetelmä.** Jokainen koko ajetaan kuten kokosarjassa (hintaohjaus, kausitavoite, tasapainotila), säädöstermit
mukana. Vuosikäyttökulu = CHP-polttoaine (hake 36,2 €/MWh) + lämpökeskusten öljy (141,5 €/MWh lämpöä: kevyt polttoöljy
110,05 €/MWh + EUA 64,8 × 0,2668 t/MWh, hyötysuhde 0,9) + sähkökattilan sähkö (spot + vero + verkkomaksu) − CHP-sähkön
arvo. Säästö verrataan nykyiseen 0,8 GWh:n akkuun. Lisäkapasiteetin investointi `cavern_tes_capex_eur_per_gwh`:
low 1,29 M€/GWh (Mustikkamaa, vanhat öljyluolat, toteutunut 2018) ja high 3,33 M€/GWh (Varanto, uusi louhinta, arvio);
annuiteetti 40 v [H], korko 3 / 5 / 8 % [H]. Häviö 1e-5/h ja 5e-5/h [H].

## Tulokset ilman SMR:ää, häviö 1e-5/h, korko 5 %

| Koko GWh | Säästö M€/v | Netto, vanha luola M€/v | Netto, uusi louhinta M€/v | Lämpökeskukset GWh |
|---|---|---|---|---|
| 1,5 | 0,26 | 0,21 | 0,13 | 5,1 |
| 2,5 | 0,45 | 0,32 | 0,12 | 4,9 |
| 6 | 0,86 | 0,47 | −0,15 | 4,7 |
| 12,5 | 1,41 | 0,53 | −0,86 | 1,6 |
| 15 | 1,48 | 0,41 | −1,28 | 1,1 |
| 20 | 1,54 | 0,10 | −2,19 | 0,5 |
| 30 | 1,62 | −0,57 | −4,04 | 0,5 |

Paras koko (kaikki korot ja häviöt):

| Tapaus | Vanha luola | Uusi louhinta |
|---|---|---|
| Ei SMR:ää | 6–12,5 GWh (netto ≤ 0,5 M€/v) | 1,5–2,5 GWh (netto ≤ 0,13 M€/v) |
| SMR 95 MW | 1,5–2,5 GWh (netto ≤ 0,08 M€/v) | 0,8 GWh eli nykyinen akku |

Lämpövajetta ei synny; kaikki ajot konvergoivat.

## Havainnot

1. Säästö kasvaa noin 1,5 M€:on vuodessa 12,5–15 GWh:iin asti ja tasaantuu sen jälkeen. Säästöstä valtaosa tulee
   lämpökeskusten öljystä ja CHP-sähkön ajoituksesta.
2. Uudella louhinnalla investointi ylittää säästön jo noin 4 GWh:sta alkaen. Nettohyöty jää alle 0,15 M€:n vuodessa
   kaikilla koilla. Valmiin luolan hinnalla 6–12,5 GWh on kannattava, mutta nettohyöty on enintään noin 0,5 M€ vuodessa
   ja käyrä on loiva.
3. SMR:n kanssa varaston arvo pienenee, koska SMR kattaa jo talven huipun ilman lämpökeskuksia. Kesän SMR-ylijäämän
   siirtäminen talveen ei maksa investointia takaisin millään tutkitulla koolla.
4. Häviöarvo ei muuta parasta kokoa.

## Rajat

Yksi vuosi (2024, ei kylmää tyyntä stressijaksoa), idealisoitu ajojärjestys, varaston käyttö- ja kunnossapitokulu
puuttuu, investointi skaalataan lineaarisesti (pieni luola on todellisuudessa kalliimpi per GWh, mikä siirtää parasta
kokoa ylöspäin tai tekee pienistä kannattamattomia), lataus- ja purkuteho kiinteät (120 / 200 MW) ja sähkökattila
60 MW. Huipputehon arvoa (vältetyt lämpökeskusinvestoinnit tai niiden korvaaminen) ei lasketa: Kuopiossa on
362 MW lämpökeskuksia, joten arvo syntyy vasta, jos niitä poistetaan. Toimitusvarmuuden arvo kylmäjaksolla puuttuu.
