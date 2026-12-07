# K-PÄÄTÖS — tulokset v0.4

**7.12.2026** · ennakkokirjaus v0.1, poikkeamat 1–3 (poikkeama 3 lukittu yhdistämällä #62 ennen ajoa) · ajo `k_paatos/v04.py` · tulokset `k_paatos/tulokset/k-paatos-v0.4.json` · parametrien SHA256 `32caf18a…d0fe`

Luvut ovat mittaria 1 (€/MWh verkkoon toimitettua lämpöä, menetelmä A, hintavuosi 2025, kysyntä 2024-säällä), ellei toisin mainita. Väli on [halpa kulma, kallis kulma].

## 1. Hypoteesit

| | Laajennettu joukko | v0.3-joukko | Menetelmä |
|---|---|---|---|
| H1 | kumoutuu (10/30), ennallaan | sama | — |
| H2 | ratkaisematon: missään 48 tilasta mikään strategia ei ole väliltään kaikkia muita parempi | sama | A ja B |
| H4 | ratkaisematon: P5a = P5b 32 tilassa (ei SMR:ää), 16 tilassa määrittämätön | sama | A ja B |

Laajennus ei kääntänyt yhtään lukittua tulosta. H2:n "ratkaisematon" ei tarkoita, ettei mitään voisi sanoa. Se tarkoittaa, että välit menevät päällekkäin. Alla oleva luku 2 kertoo, missä ne menevät ja missä eivät.

## 2. Täysin hinnoitellut tilat (ei VolagHyta eikä Mustakorpea)

Tiloissa, joissa VolagHy tai Mustakorpi toimittaa lämpöä, ostolämmön hinta on `?`. Niiden tulokset ovat osasummia, eikä niitä verrata tässä.

| Strategia | SMR ajallaan | SMR ei toteudu | Investointi M€ |
|---|---|---|---|
| P0 ei uutta tuotantoa | 39,1 | 39,1 | 0 |
| P1a HP2:n jatko (ilman modernisointikustannusta) | 25,9 | 25,9 | ? |
| P1b uusi CHP (pääoman alaraja, kiinteät käyttökulut puuttuvat) | ≥ 39,9 | ≥ 39,9 | ≥ 200 |
| P1c hakekattila | 34,3–43,0 | 34,3–43,0 | 76–104 (2020 hinnoin) |
| P2-50 oma SMR, 1 moduuli | 28,9–47,1 | = P0 | 75–180 |
| P3-50 SMR palveluna, joustava | 30,0–50,1 | = P0 | 0 |
| P2-150 / P3-150 take-or-pay | 37,2–90,2 | = P0 | 225–510 / 0 |
| P6 ostokaasu ja moottorit | 40,8–50,9 | sama | moottorit 50–138 |
| P6o moottorit öljyllä | 43,5–50,5 | sama | moottorit |
| P6c hakekattila, ostokaasu, moottorit | 39,2–56,5 | sama | kattila + moottorit |
| P7 hakekattila ja Satama (PtX) | 40,9–62,7 | sama | kattila + moottorit + PtX |
| P7s-50 P7 ja SMR-50 palveluna | 42,5–81,8 | = P7 | sama kuin P7 |
| P7s-150 | 55,2–125,7 | = P7 | sama kuin P7 |

Vuoden 2024 hinnoilla järjestys on sama, ja tasot ovat 1–3 €/MWh matalammat.

## 3. Havainnot

1. **P0 on nollakohta, jota on vaikea lyödä lämmön hinnalla.** HP2:n poistuttua HP3, sähkökattila ja öljykattilat tuottavat lämmön hintaan 39 €/MWh ilman investointia. Öljyä kuluu 79 GWh vuodessa (8 %), ja hinta sisältää päästöoikeuden. P1c:n väli (34–43) sisältää P0:n. Hakekattila maksaa itsensä takaisin vain halvassa kulmassa.
2. **P0:n hinta on sähkössä.** Kylmimmän viikon tuontihuippu on P0:lla 146 MW, P1c:llä 86 MW ja HP2:n jatkossa (P1a) 16 MW. Ilman varakattiloita P0:n lämpövaje vikatilanteessa on 490 GWh, eli P0 nojaa kokonaan öljykattiloihin.
3. **HP2:n jatko (P1a) on halvin, jos modernisointi on kohtuuhintainen.** Ero ilman modernisoinnin kustannusta on 13–18 €/MWh P0:aan ja 8–21 €/MWh P1c:hen. Tasapainopisteet 15–20 vuoden annuiteetilla:
   - P0:aan verrattuna 140–230 M€
   - P1c:hen verrattuna 90–260 M€

   Erät, jotka puuttuvat P1a:sta, suosivat sitä: olemassa olevan CHP:n kiinteät käyttökulut puuttuvat kaikista, mutta P1a:ssa niitä on kahdelle laitokselle.
4. **SMR:n rajahyöty (P7s − P7) on perushakkeella positiivinen kustannus kaikissa tiloissa:**
   - SMR-50: +0,2 … +32 €/MWh
   - SMR-150: +10 … +88 €/MWh

   Stressihakkeella (66 €/MWh) SMR-50 voi säästää enintään 8 €/MWh ja SMR-150 enintään 4 €/MWh, ja vain halvimmassa kulmassa. SMR on tässä kokonaisuudessa hintasuoja, joka toimii vain, jos sekä hake kallistuu että SMR on halvan pään hintainen. Take-or-pay-sopimuksella 150 MW:n mitoitus ei ole kilpailukykyinen missään tilassa. Kesällä sen lämmöstä jää käyttämättä 375 GWh vuodessa jo ilman VolagHyta.
5. **PtX ei maksa itseään lämpönä.** P7 on 2–6 €/MWh kalliimpi kuin P6c, vaikka PtX-lämpö (32–39 GWh vuodessa) on mukana.
6. **Moottorit kuuluvat varmuuteen, eivät lämmön hintaan.** P6c on omilla moottoreilla 39–57 €/MWh ja kolmannen osapuolen rahoittamina 34–44 €/MWh. Ero on se, mitä ulkopuolisen maksajan pitäisi kattaa: 100–229 €/kW vuodessa (55 MW). Sähköajoa kertyy 10 GWh vuodessa, ja hukkajäähdyttimen huipputeho on 56 MW. Öljyllä moottori ylittää kapasiteettimekanismin päästörajan (593 g/kWh, raja 550). Kaasulla se jää alle (402 g/kWh).
7. **Hakkeen hinta ratkaisee P0:n ja P1c:n tason, mutta ei järjestystä.** Vuoden 2021 hinnalla P0 on 25,6 ja P1c 21,5–28,3 €/MWh, stressihinnalla P0 61,1 ja P1c 53,4–65,5 €/MWh.
8. **Runkopuuvarasto (13–26 GWh)** riittää täydellä teholla P1c:lle 39–78 tuntia ja P0:lle 82–164 tuntia. Haketusnopeus on tuntematon.

## 4. Rajaukset, jotka vaikuttavat tulkintaan

- Mittarin 2 ajojärjestys on lämpöjohtoinen. Sähkökattila ajaa ennen öljykattiloita myös niukkuustunteina, mikä nostaa P0:n tuontia. Moottorit eivät aja sähköä kylmimmällä viikolla, jos hakekattila kattaa lämmön, joten P6c:n ja P7:n tuontiluku ei näytä moottoreiden 55 MW:a. Kapasiteetti näkyy sarakkeessa `m2_dispatchable_el_mw`.
- VolagHyn ja Mustakorven lämmön hinta on avoin. Kuopion Energian julkinen ostohinnasto on vertailuna kentässä `ext_cost_at_pricelist_eur_mwh`.
- DEA:n investointi on indeksoimaton vuoden 2020 hinta (harha P1c:n hyväksi).
- SMR:n käyttökulu 19–50 €/MWh on hypoteesi.
- P1b:n kiinteät käyttökulut ja pääoman yläraja puuttuvat. P6o:n öljyvaraston kooksi on oletettu Sataman varaston koko.
- S2:n elektrolyysin kennomalli on ristiriidassa rekisterin ketjuhyötysuhteen kanssa (poikkeama 3 § 8), ja se on avoin kohta.

## 5. Mitä tämä tarkoittaa kaupungin kysymykselle

Lämmön hinnalla ratkaisevat kaksi lukua, joita kaupunki voi kysyä yhdellä toimittajakyselyllä kumpaakin:

1. **HP2:n rajatun käyttöiän jatkon hinta.** Jos se alittaa noin 90–140 M€, jatko on täysin hinnoitelluissa tiloissa halvin vaihtoehto ja paras sähkötehossa.
2. **Ulkopuolisen maksajan maksu moottoreista.** Jos joku maksaa niistä 100–229 €/kW vuodessa, P6c, eli hakekattila ja moottorit, on varmuudeltaan paras ilman lämmön hintahaittaa.

SMR ei ole tässä kokonaisuudessa perusratkaisu. Se on hintasuoja hakkeen tasosiirtoa vastaan, ja suoja toimii vain yhden moduulin joustavalla ostolla ja SMR:n halvan pään kustannuksilla.
