# Sähkökattilan kustannussääntö ja FlexTool-optimi, Kuopio 2024 (22.12.2026)

Työtila-ajo, `malli/run_buffer_size_2024.py --eb-rule cost --loss-per-h 1e-5` (29 s). Tulos
`S1-buffer-size-cost-rule-2024-result.json` (sha256 `1ad053850d2561a90d39e835775f5a15c948fa396d0f41c150af42f1dd459a29`). Vertailu: oma persentiilisääntö
(`S1-buffer-size-2024-result.json`) ja FlexTool-optimi (`S1-flextool-vertailu-2024-result.json`, toistettu ajossa 51067705099).

**Sääntö.** Sähkökattila ajetaan ensimmäisenä aina, kun spot + vero + verkkomaksu on pienempi kuin CHP-lämmön
rajakustannus (hake × (1 + r) / 0,9 − r × spot, r = 0,199). Ei ennakkotietoa. Varaston ohjaus ennallaan.

## Käyttökulu M€/v, ei SMR:ää

| Varasto | Persentiilisääntö | Kustannussääntö | FlexTool-optimi | Kurottu osuus erosta |
|---|---|---|---|---|
| 0,8 GWh | 33,18 | 29,95 | 27,46 | 56 % |
| 2,5 GWh | 32,74 | 29,61 | 26,37 | 49 % |
| 6 GWh | 32,32 | 29,21 | 25,73 | 47 % |
| 12,5 GWh | 31,77 | 28,67 | 25,42 | 49 % |
| 30 GWh | 31,56 | 28,46 | 25,10 | 48 % |

Sähkökattilan lämpö nousee noin 155:stä 254–260 GWh:iin (FlexTool 253–264 GWh). SMR 95 MW: käyttökulu laskee
1,4–1,5 M€/v kaikilla koilla.

## Havainnot

1. Kustannussääntö kuroo noin puolet (3,1–3,2 M€/v) optimin ja oman mallin välisestä erosta. Sähkökattilan
   ajomäärä vastaa nyt optimia.
2. Jäljelle jäävä 2,5–3,4 M€/v ero johtuu varaston ja CHP:n ajoituksesta: optimi tietää hinnat ja kysynnän etukäteen,
   eikä se tarvitse reserviä eikä kausitavoitetta. Osa erosta on ennakkotiedon arvoa, jota mikään kausaalinen sääntö
   ei saavuta.
3. Varaston säästö pienenee kustannussäännöllä (12,5 GWh: 1,41 → 1,28 M€/v), koska halpa sähkö korvaa CHP-lämmön
   suoraan sähkökattilalla eikä varaston kautta. Uudella louhinnalla paras koko on edelleen pieni (1,5 GWh, netto
   0,05 M€/v); vanhalla luolalla 12,5 GWh (netto 0,40 M€/v). FlexTool-optimissa vastaavat ovat 4,3 ja 6,6 GWh.
4. Kustannussääntö on parempi oletus kuin persentiilisääntö. Se ei ole mallin oletus, jotta aiemmat kokeet toistuvat;
   uudet ajot käyttävät valintaa `electric_boiler_rule="cost"`.
