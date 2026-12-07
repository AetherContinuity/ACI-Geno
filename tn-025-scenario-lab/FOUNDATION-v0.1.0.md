# TN-025 foundation v0.1.0 — development checkpoint

Date: 2026-12-04
Status: provisional development checkpoint; not a Git tag or validated release.
Reference commit: `ab0303247ed1184f1f876daf4a4e61fe28a1e55b`.

Merged PRs: #44 heat foundation, #21 original S1 v0.2 coordinator, #45 extended learning platform.

Pre-merge CI for #45 head a6b712c: runs 47240490407, 47240416365 and 47240416376 succeeded. Post-merge CI for the reference commit was not visible at recording time. Individual integration test logs have not been independently reviewed.

Scope: hourly heat and electricity balances, 2024 reference experiments, adaptive dispatch, 2035 structural stress scenarios, Satama electrolysis/synthesis/storage kernels, logistics alternatives and data provenance infrastructure.

Limitations: scenario assumptions are not operational measurements; original coordinator remains separate from newer thermal storage path; CHP recovery at zero load, chronology validation and hourly override validation remain follow-up items. Source candidates require verification before promotion to active parameters. No claim of calibrated digital twin or validated disruption capability.

Next: verify integrated CI, then continue in smaller branches. Preserve reference experiments and distinguish source facts, observations and assumptions.

## S2-tulosten asema (lisätty 2026-12-07 ennen S2:n yhdistämistä)

S2-hakemiston `verified-*.json`-tiedostot, RESEARCH-SYNTHESIS.md ja SYSTEM-REPORT-2026-12-07.md kuvaavat onnistuneita malliajoja, eivät validoituja tuloksia. "Verified" tarkoittaa, että Actions-ajo onnistui ja sen tulos arkistoitiin, ei että tulos olisi tarkistettu havaintoja vasten. Talousparametrit ovat passiivisia ehdokkaita (`s2/economic-parameter-candidates.json`, `active=false`), eikä niillä ole yhteistä suorittavaa rekisteriä (`s2/PARAMETER-INTEGRATION-AUDIT-2026-12-07.md`). Dynaamisen tarjouksen ajo (`verified-reserve-dynamic-results-2026-12-06.json`) on tehty ennen kaksoisvähennyksen korjausta (c6ea3f5) eikä sitä ole uusittu. S2:n yhdistäminen mainiin ei muuta näiden tulosten asemaa.
