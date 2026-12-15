# Tuontivarmuus, vaihe 1: talvi 2025–2026

Kysymys: paljonko tuontia Suomeen todella tuli tiukkoina tunteina, miltä rajoilta, ja missä tilassa naapurit olivat?
Kuvaileva seuranta ja MARIa (9–10/2027) edeltävä vertailutaso. Ei lukittu Q-mittaus (OGAS3:n menetelmän rajaus).

- `hae.py syote.json hakuloki-raaka.json`: ENTSO-E A11 (SE1, SE3, EE, NO4 ↔ FI), A44 (SE1, SE3, SE4, EE, LT),
  A65 A16 (SE1, SE3, EE, LV, LT); 1.12.2025–1.3.2026; 42 pyyntöä, 0 virhettä (15.12.2026 05:14–05:26 UTC).
- `analysoi.py syote.json ../dsr-2026/syote.json <ogas3>/data/itameri/lampotila-2025-2027.json tulos.json`
- FI-kulutus ja -hinta: `../dsr-2026/syote.json` sellaisenaan.
- Tulokset ja tulkinta: `tieto/RAJASIIRROT.md` § 6.2.

Tarkastus: ChatGPT 15.12.2026 (ks. RAJASIIRROT § 6.2, viimeinen kohta).

- `analysoi_saato.py <sivusto>/tools/data/rp-margin-talvi-2025-2026.json syote.json ../dsr-2026/syote.json <ogas3>/data/itameri/lampotila-2025-2027.json tulos-saato.json`:
  mFRR samoille tunneille WEM:n lukitusta kalibrointiaineistosta (tiiviste 11b0dc5b68a2), ei uutta hakua. Tulkinta § 6.3.

Lähteet: ENTSO-E Transparency Platform; Fingrid Oyj, Avoin data, CC BY 4.0; Ilmatieteen laitos, CC BY 4.0.
