# FlexTool-vertailu (22.12.2026)

IRENA FlexTool 4.8.0 (avoin, HiGHS-ratkaisija) ajettuna samoilla Kuopio 2024 -syötteillä kuin `malli/s1_annual_buffer.py`.
Tarkoitus: ristiintarkistus, ei toinen malli. FlexTool optimoi koko vuoden täydellisellä ennakkotiedolla, joten se
antaa ajon ja varaston arvolle ylärajan; oma sääntöpohjainen malli kuvaa yksinkertaista ohjausta ilman ennakkotietoa (ei tiukka alaraja).

`build_kuopio.py` ei ole vakiokirjaston piirissä (spinedb_api) eikä osa mallia. Ajo Actionsissa: workflow `tn025-flextool` (käsin, skenaariot syötteenä). Se asentaa FlexToolin 4.8.0 vain ajon
ympäristöön, rakentaa tietokannan, ajaa skenaariot ja kokoaa tuloksen (`kokoa.py`, vakiokirjasto) haaraan
`flextool-vertailu` tiedostoon `tulokset/ajo-<run_id>.json` sekä ajon lokiin. Paikallisesti samat vaiheet:

    pip install flextool==4.8.0
    python -m flextool.cli.cmd_extensions new tyhja.sqlite
    python build_kuopio.py tyhja.sqlite kuopio_2024.sqlite
    python -m flextool.cli.cmd_execute_flextool_workflow kuopio_2024.sqlite out.sqlite koko_0.8 --write-methods csv
    python3 kokoa.py output_csv tulos.json koko_0.8

Rakenne: lämpösolmu (kysyntä = oman mallin 2024-kysyntä), Haapaniemi vastapaine-CHP (300 MW lämpöä, sähkö = 0,199 × lämpö,
hyötysuhde 0,9, hake 36,2 €/MWh), lämpökeskukset 362,1 MW (öljy 127,34 €/MWh polttoainetta EUA:n kanssa, hyötysuhde 0,9),
sähkökattila 60 MW (spot + vero + verkkomaksu tunneittain), sähkö spot-hinnalla (osto ja myynti), sisäänrakennettu
varasto purku 200 MW / lataus enintään 120 MW, häviö 1e-5/h, alku = loppu. Kaikki luvut rekistereistä.

Lisäskenaariot (22.12.2026): `v{0.8|6}_s{0|95}_p{0|60|100|140|200}` = varasto GWh × SMR MW × CH4-hinta €/MWh (0 = ei PtX).
SMR tasainen 95 MW ilman muuttuvaa kustannusta; PtX 20 MWe, CH4 0,505 ja reaktiolämpö 0,083 per sähkö-MWh.
