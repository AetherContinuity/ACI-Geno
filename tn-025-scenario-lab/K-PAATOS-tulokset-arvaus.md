# K-PÄÄTÖS — arvausskenaario (poikkeama 5)

**7.12.2026** · [poikkeama 5](K-PAATOS-poikkeama-5.md), lukittu yhdistämällä #67 ennen ajoa · ajo `k_paatos/arvaus.py` · tulokset `k_paatos/tulokset/k-paatos-arvaus.json` · parametrien SHA256 `4b1e8fac…d9df`

**Tämä on arvaus, ei lukittu tulos.** Lukitut ratkaisut ovat v0.4:ssä (mittari 1) ja v0.5:ssä (mittari 2).

Arvaukset:
- VolagHyn lämpö 5–25 €/MWh, perusarvo 15.
- HP2:n jatko 30–80 M€, kymmenen vuoden annuiteetilla.
- SMR:n käyttökulun yläraja kahden toimittajan kilpailussa 35 €/MWh.
- Kysyntä: maalämpö vähentää 10 % tai 20 %, ilmasto vähentää energiaa 10 %, mutta huippu säilyy.

Mustakorven lämmön hinta ja HP2:n kiinteät käyttökulut puuttuvat edelleen. Jälkimmäinen puute suosii P1a:ta.

Luvut ovat mittaria 1, menetelmä A, hintavuosi 2025, €/MWh, väli [halpa kulma, kallis kulma].

## 1. Ilman VolagHyta ja Mustakorpea, SMR ajallaan

| Strategia | Perus | Maalämpö −10 % | Maalämpö −20 % | Ilmasto −10 % | Polttoa osuus |
|---|---|---|---|---|---|
| P0 ei uutta | 39,1 | 35,1 | 31,0 | 37,8 | 61 % |
| P1a HP2:n jatko (arvaus) | 29,7–36,1 | 29,0–36,1 | 28,3–36,3 | 29,6–36,7 | 68 % |
| P1c hakekattila | 34,3–43,0 | 34,5–43,1 | 34,8–43,4 | 35,1–44,0 | 70 % |
| P2-50 SMR 1 moduuli, oma | 28,9–47,1 | 26,9–47,2 | 25,7–48,5 | 29,1–49,4 | 33 % |
| P3-50 SMR 1 moduuli, palvelu | 30,0–50,1 | 28,2–50,4 | 26,9–51,5 | 30,0–51,5 | 33 % |
| P2-150 / P3-150 SMR 3 moduulia | 37,2–90,2 | 40,4–99,2 | 44,8–111,0 | 41,1–100,0 | 4 % |
| P7s-50 kattila, PtX ja SMR-50 | 42,5–81,8 | 44,6–87,5 | 47,4–94,7 | 45,0–87,4 | 35 % |

Polttoa osuus tarkoittaa sitä osaa lämmöstä, joka tuotetaan polttamalla CHP:llä, kattiloilla tai moottoreilla.

Kun SMR:n käyttökulun yläraja on 35 €/MWh eikä 50, kalliin kulman luvut laskevat seuraavasti:

| Strategia | Yläraja 50 €/MWh | Yläraja 35 €/MWh |
|---|---|---|
| SMR-150 | 90 | 72 |
| P2-50 | 44 | 38 |

Luvut ovat VolagHy-tilasta. Muissa tiloissa suhde on sama.

## 2. Havainnot

1. **HP2:n jatko on arvatulla hinnalla halvin polttava vaihtoehto perus- ja ilmastovariantissa.** Sen väli 29–37 €/MWh on P0:n (38–39) ja hakekattilan alapuolella. Maalämpövarianteissa P0 (35 ja 31 €/MWh) osuu P1a:n välin sisään. P1a:sta puuttuvat lisäksi HP2:n kiinteät käyttökulut, joten sen etu on todellisuudessa pienempi.
2. **Kysynnän lasku kääntää P0:n ja hakekattilan järjestyksen.** Kun maalämpö vie 20 % kysynnästä, P0 putoaa 31 €/MWh:iin, koska ensimmäisenä poistuu kallis öljylämpö. Hakekattila taas nousee 35–43 €/MWh:iin, koska sen pääoma jakautuu pienemmälle lämpömäärälle. Ilman uutta investointia kaupunki kestää asiakaskadon parhaiten.
3. **Kolmen moduulin take-or-pay-SMR on herkin kysynnän laskulle.** Halvan kulman hinta nousee 37:stä 45 €/MWh:iin ja kalliin 90:stä 111 €/MWh:iin, kun maalämpö vie 20 %. Ilmastovariantti nostaa hintaa lähes yhtä paljon (41–100 €/MWh), koska kesän ja välikausien kulutus laskee eniten ja kiinteä ostovelvoite osuu niihin.
4. **Yksi moduuli kestää kysynnän laskun.** P2-50:n halpa kulma jopa laskee (25,7 €/MWh maalämpö −20 %:lla), koska 50 MW mahtuu verkon kesäkuormaan vielä supistuneenakin.
5. **Kilpailu painaa SMR:n hintaa.** Kahden toimittajan kilpailu laskisi kolmen moduulin kalliin kulman 90:stä 72 €/MWh:iin. Se ei silti tuo kolmea moduulia polttavien vaihtoehtojen tasolle.

## 3. Polttamisesta luopumisen hinta

Luvut ovat erotus halvemman kolmen moduulin SMR:n (P2-150 tai P3-150) ja halvimman polttavan vaihtoehdon (P0, P1a tai P1c) välillä, €/MWh, menetelmä A, hintavuosi 2025. Kolmen moduulin SMR tuottaa polttamalla 1–4 % lämmöstä, polttavat vaihtoehdot 61–70 %.

| Kysyntä | Ei VolagHyta | VolagHy rakentuu (15 €/MWh) |
|---|---|---|
| Perus | +7,5 … +54 | +22 … +64 |
| Maalämpö −10 % | +11 … +64 | +28 … +75 |
| Maalämpö −20 % | +16 … +80 | +34 … +87 |
| Ilmasto −10 % | +12 … +63 | +26 … +74 |

Kaupungin tasolla 7,5–54 €/MWh tarkoittaa noin 8–55 M€ vuodessa, kun lämpöä myydään noin 1 000 GWh. Tämä on polttamisesta luopumisen hinta, jos kysyntä pysyy ennallaan. Kysynnän lasku ja VolagHy kasvattavat sitä, koska ne vievät SMR:ltä myyntiä.

## 4. Hypoteesit arvausskenaariossa

H2 ja H4 jäävät ratkaisemattomiksi kaikissa neljässä kysyntävariantissa ja molemmilla strategiajoukoilla. Arvaukset eivät poista välien päällekkäisyyttä.

## 5. Kokonaiskuva

- **Halvin reitti, jos polttaminen sallitaan:** HP2:n jatko tai P0. Kumpikaan ei sitoudu suureen investointiin ennen kuin asiakaskadon suunta näkyy.
- **Halvin reitti ilman polttamista:** yksi SMR-moduuli joustavalla ostolla. Se kestää kysynnän laskun, mutta kattaa vain kolmanneksen lämmöstä. Loput ovat yhä polttoa.
- **Kolme moduulia ja take-or-pay** on polttamisen lopettava vaihtoehto, ja sen hinta nousee jokaisessa kysyntävariantissa. Tämä on se riski, jonka ostaja tai uusi omistaja hinnoittelee.
