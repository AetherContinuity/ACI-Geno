# CORVUS Flight Review 001–009
2026-12-05 | Preliminary retrospective audit, not independent validation.
Basis: KUOPIO-PILOT.md, repository inventory, mission003/004 source, pilot002 context, mission005/006/008 records (selected excerpts), Actions run inventory and selected logs. No new simulation or external acquisition. Hourly artifacts not exhaustively audited. Run links use https://github.com/AetherContinuity/ACI-Geno/actions/runs/<id>.

## Findings by mission
| Mission | Evidence / result | Research assessment and unresolved work |
|---|---|---|
| 001 | Run 47387377811 success; archived energy replay | Reuse demonstrated, not independent validation; local grid, fuel and other evidence missing. |
| 002 | pilot002-context.json; national WEM 3 Dec 2026 consumption 11337 MW, production 9731 MW, gap 1606 MW; institutional snapshot excerpts | Context acquired, not local grid flows or unique institutional events; no causal link demonstrated. |
| 003 | Run 47399187947 success; 336h, 50 MWe, 50% efficiency, 33.6 GWh LHV stock. Exit zero-import residual 4.012 GWh after backup, stock 4.099 GWh LHV remains. | Useful power-versus-energy distinction. Fixed dispatch overlay, no heat redispatch, startup, physical grid or fuel replenishment. |
| 004 | Run 47414366876 success; mission004.py | Binary search assumes monotonic acceptability; greedy finite stock dispatch does not establish that property. Withdraw interpretation of maximum feasible growth until verified. Fixed grid points remain conditional replay results. |
| 005 | mission005-ecological-baseline.json; 791 Iisvesi monthly rows, 1959–2026 | Regional hydrological context, not Kallavesi; changing missing-data weights and different live metric limit comparison. No local ecological impact inference. |
| 006 | mission006-yva.json; 785 source records; exact token selection. StatFin run 47454624992 success | Candidate project inventory not exhaustive (inflected place names may be missed). YVA closure not project completion. StatFin catalogue obtained, not municipal time series. |
| 007 | Run 47460647390 success; five HTTP 200 responses, 24 points each for 124/74/75, 120 each for 201/202, 15/3 min spacing | Six-hour archive acquisition demonstrated. Dataset semantics/units and full coverage not independently verified; national context only. |
| 008 | Run 47460908872 success; mission008-research-memory.json; 2184h, heat 420.448 GWh, zero-limit residual 41.900 GWh | Winter vs annual cost difference motivates seasonal decomposition, not completed. Research memory exists, automatic reuse not established. |
| 009 | Run 47462035823 success; 30 x 8784h | Mostly repeated structural assumptions. Heat-only SMR cannot replace electrical output by definition. Cost discontinuity may be policy artifact. No investment, FOAK, finance or realistic availability analysis. No integrated Satama fuel cycle. |

## Other flights
Kallavesi discovery 47416713081 success: Itkonniemi Paikka_Id 1851, Suure_Id 1, station 0407920, lake 04.272.1.001 identified in log. No water-level time series or datum conversion validated.
Integrated flight 47368685879 failed; 47374141222 succeeded; memory replay 47374172240 succeeded. Failure cause not audited. Situation Room 47415665128 success does not prove all evidence semantics.

## Root causes
- Technical success was repeatedly treated as research success.
- Experiment selection drifted toward available thermal model rather than original regional continuity question.
- Research memory not demonstrated as an input to subsequent mission planning.
- Logs/artifacts substitute for permanent research reports; expiry risk.
- No demonstrated integrated annual methane/methanol production, storage and dispatch, or alternatives inventory grounded in real projects.
- No validated local grid boundary; zero heat deficit is not proof of actual supply security.

## Proposed corrective protocol
Before any new simulation: document question, prior knowledge, novelty, competing hypotheses, source scope, acceptance and stop criteria. Reuse existing archives; do not make new proxy calls for this review. After flight: preserve input identities, code revision, run/artifact IDs, detailed results, limitations, negative findings, and explicit next question. Distinguish observed, simulated, assumed and inferred. Report whether previous lessons changed the mission. Do not equate green CI with scientific validity.
Priority: recover existing hourly artifacts and permanent reports; audit mission004 search; inventory real regional alternatives and institutional evidence; only then select further experiments. This is a proposed review protocol, not an implemented enforcement gate.
Full TN-025 v0.3 text and all raw artifacts were not reopened in this pass; alignment assessment is preliminary against KUOPIO-PILOT.md. No claim about current Kuopio SMR project status.
