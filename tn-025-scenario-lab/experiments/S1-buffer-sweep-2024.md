# Lämpövaraston kokosarja, Kuopio 2024 (22.12.2026)

Ajo 51022859045 (`tn025-buffer-sweep.yml`, commit af74b47), tulos `S1-buffer-sweep-2024-result.json` (stdout, sha256 kirjattu).
Malli `malli/s1_annual_buffer.py`: hintaohjaus (168 h persentiilit 70/30), kausitavoite (1.9.→1.12. täyteen, täysi
vuodenvaihteeseen), CHP:n polttoainesääntö, kevättyhjennys SMR-tapauksissa, tasapainotila (alku = loppu, 2 kierrosta,
kaikki konvergoivat). Sää FMI Savilahti 2024, spot FI 2024. Lataus 120 MW, purku 200 MW, sähkökattila 60 MW, reservi 25 %,
häviö 0. Taustalla OGAS3 `katselmoinnit/tn025-malli-kasittely-2026-12-22.md`.

## Tulokset (hake 36,2 €/MWh)

Ilman SMR:ää (A):

| Varasto | Lämpökeskukset GWh | CHP MW kalleimmalla desiilillä / keskim. | CHP-sähkön arvo M€ | Purku GWh |
|---|---|---|---|---|
| 0,8 GWh | 5,6 | 35 / 19 | 12,2 | 119 |
| 15 GWh | 1,1 | 40 / 19 | 13,3 | 222 |
| 30 GWh | 0,5 | 41 / 19 | 13,4 | 237 |
| 90 GWh | 0,1 | 41 / 19 | 13,1 | 286 |

SMR 95 MW (B, 2 × LDR-50, verkko-osuus 0,95):

| Varasto | SMR-lämpö varastoon GWh | SMR-lämpö hukkaan GWh | CHP-sähkö GWh | Sähkökattila GWh | CHP-polttoaine M€ |
|---|---|---|---|---|---|
| 0,8 GWh | 1,1 | 172 | 55,8 | 72 | 13,5 |
| 15 GWh | 4,9 | 168 | 52,3 | 86 | 12,7 |
| 30 GWh | 11,6 | 161 | 50,3 | 89 | 12,2 |
| 90 GWh | 30,1 | 143 | 46,0 | 92 | 11,2 |

Lämpövajetta ei synny missään tapauksessa; vuositaseen jäännös 0. Vuodenvaihteessa varasto on kaikissa täynnä.

## Havainnot

1. Ilman SMR:ää varaston hyöty on CHP-sähkön siirtyminen kalliille tunneille ja öljykäyttöisten lämpökeskusten
   korvautuminen. Suurin osa hyödystä saavutetaan 15–30 GWh:lla; 90 GWh ei lisää CHP-sähkön arvoa.
2. SMR:n kanssa varasto toimii kausivarastona: varastoitu SMR-lämpö kasvaa varaston mukana, mutta 95 MW:n tasainen SMR
   tuottaa kesällä niin paljon yli 35–67 MW:n kysynnän, että 90 GWh:kin jättää 143 GWh hukkaan.
3. SMR:n kanssa CHP:n sähköntuotanto pienenee varaston kasvaessa (55,8 → 46,0 GWh) ja sähkökattilan kulutus kasvaa
   (72 → 92 GWh): varasto siirtää Kuopiota sähkön tuottajasta kohti sähkön käyttäjää.
4. Polttoaineen hinta (C, D: 66,0 €/MWh) ei muuta ajoa ilman SMR:ää, koska CHP-lämpöä tarvitaan joka tapauksessa ja
   sääntö vain siirtää sitä ajassa; SMR:n kanssa estettyjä CHP-lataustunteja tulee hieman lisää (177 → 202).

## Tulkintarajat

- Kausaalinen sääntö, ei optimointi; tulokset ovat sääntöehtoisia, eivät varaston teknistaloudellinen potentiaali.
- CHP-sähkö vakiosuhteella 0,199; kokonaishyötysuhde 0,9 [H]; ei osakuormaa, minimikuormaa eikä menoveden lämpötilaa.
- Haapaniemen tarjous 300 MW ja lämpökeskukset 362 MW ovat nimellisiä ylärajoja. Lämpökeskusten polttoainekustannus puuttuu,
  joten öljyn korvautumisen arvo ei näy euroina.
- Varaston häviö 0 ja hyötysuhde 1: suurella kausivarastolla tämä yliarvioi hyödyn.
- Investointikustannuksia (varasto, SMR, sähkökattila) ei ole; luvut eivät kerro kannattavuutta.
- Yksi sää- ja hintavuosi (2024). Sähkökattilan kulutus vaikuttaa sähkön hintaan, jota malli ei huomioi.
