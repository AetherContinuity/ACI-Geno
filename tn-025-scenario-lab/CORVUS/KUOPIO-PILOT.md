# CORVUS Kuopio Pilot 0.1
Research mission, not operational control. Initial focus Haapaniemi–Kumpusaari.
Candidate entities: Kuopio, Haapaniemi CHP, Kumpusaari logistics, district heat network,
electricity grid, Kallavesi, Savilahti weather station, Satama scenario.
Candidate entities are not verified dependency edges.

## Evidence acquisition order
Follow tieto/PROXYOPAS.md and tieto/CONTRACT.md. Check existing acquisition logs first.
No new proxies. No automatic live calls in this pilot definition.
| Layer | Existing source | Scope / limit |
|---|---|---|
| Geography | CORVUS Sentinel archive run 47355544762 | June 2026 catalogue only; no pixel interpretation |
| Weather | tieto/tools/fmi_savilahti.py and archived 2024 series | Station observations; interpolated gaps separate |
| Electricity | OGAS3 data/itameri and WEM archive | National / bidding-zone context, not local grid flow |
| Hydrology | HEM / NVE / SYKE | Verify waterbody and station identity before use |
| Institutions | OGAS3 snapshots | Administrative events, not proof of project completion |
| Scenario | TN-025 Satama experiments | Simulated, not observed |
 
## First mission
Replay archived evidence, preserve original known/retrieved times, identify missing evidence.
Keep historical 2024 model comparison separate from June 2026 catalogue and current posture.
No single composite risk score until scope, units, timing and evidence contracts are aligned.
Output: source inventory, explicit missing evidence, provenance, proposed next tasks.
No automatic retries, external actuation or new scheduled collection.
