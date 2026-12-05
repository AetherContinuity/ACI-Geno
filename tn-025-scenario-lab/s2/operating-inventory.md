# S1 operating logic inventory — 2026-12-05
Reviewed main files under malli: s1_control.py, s1_chp_units.py, chp_envelope.py, s1_market.py, s1_electrochemistry.py, s1_synthesis.py.
- s1_market: boiler marginal cost (spot+adders)/efficiency, strict cheaper-than-alternative threshold, 60 MW electrical cap and grid headroom; CHP net heat cost deducts electricity revenue and includes fuel/ETS/other costs. Reuse; no startup, commitment or annual utilization.
- s1_control: A input order, B cost order, C forecast threshold with spread, active storage discharge and reserve. Reuse storage policy; reserve constrains active withdrawal, not necessarily emergency passive discharge. Forecast is supplied, not inherently perfect foresight.
- s1_chp_units/chp_envelope: dated HP2/HP3 rated variants, proportional heat/power/fuel, separate recovery, heat-only bypass with unknown fuel. No measured operating map, min load, ramp, startup or minimum up/down. Preserve source conflicts.
- s1_electrochemistry: ALK/PEM/SOEC current density envelope, fixed temperature slice, voltage, H2, AC auxiliaries and external heat. No thermal state, startup, degradation or time constraints.
- s1_synthesis: CH4/CH3OH stoichiometry, capacity, minimum fraction, feed and storage headroom, auxiliaries and heat. No kinetics or temporal commitment.
## Next implementation
Shared stateful operating envelope with explicit per-asset parameters, no calibrated defaults; separate commitment decision interval and balance timestep. Reuse S1 physics and marginal costs. Add economic policy and annual utilization evaluation separately. DC baseline continuous demand, flexibility only explicit scenario; DC-specific modules not audited in this pass.
Existing S2 coupled.py is feasibility search only, not economic dispatch. Audit tests before integrating. No changes to S1.
