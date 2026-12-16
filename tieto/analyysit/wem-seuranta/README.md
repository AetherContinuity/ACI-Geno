# WEM-seuranta: kuukausiajo

Kytkee WEM-välimuistin (aci-fingrid-acquisition, `wem/sarja/<ds>/<kk>.json`) ACI-Genon lukittuihin mittauksiin.
Workflow `wem-seuranta.yml` ajaa kuun 5. päivänä ja kirjoittaa tulokset haaraan `wem-seuranta` (ei mainiin).
WEM-monitori lukee tulokset sieltä. Laskenta ei tapahdu selaimessa, joten menetelmä pysyy lukittuna.

1. **Tiukat jaksot:** `kokoa.py` → lukittu `../tiukat-jaksot/kuvaa.py` (muuttamaton) → `tulos-talvi-<talvi>.json`.
2. **Talven huipputunti ja SE1-siirto:** `huipputunti.py` → `huipputunti-talvi-<talvi>.json`. Piste merkitään KMA 2025:n
   mallinnetun vuosisiirron (SE1→FI 10 → −1 TWh/v 2026–2030; Liite B v0.30, varmentamatta) rinnalle.

**Lähtötaso talvi 2025–26:** huippu 8.1.2026 klo 17.00 Suomen aikaa, kulutus 15 553 MW, tuonti SE1:stä 1 791 MW
(94 % Aurora Line -kapasiteetista 1 900 MW). Haettu proxysta, koska välimuisti alkoi 16.12.2026.

Talven 2026–27 RP_margin-sarja on vajaa ennen 16.12.2026 (lokakuu–joulukuun puoliväli puuttuu); se kirjataan tulokseen.
