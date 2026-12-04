# Satama multifunction screening v0.1
2026-12-04. Executed standalone JavaScript screening, not integrated S1 run.
8760 hourly steps, first 8424 production, last 336 discharge at 50 MW. Synthetic alternating 12h 20/80 EUR/MWh. Electrolysis 20 MW, 52 kWh/kg H2, synthesis auxiliary 0.5 kWh/kg product, stoichiometry from s1_synthesis.py. LHV CH4 13.89, CH3OH 5.53 kWh/kg. Engine electricity 50%, heat 35%; electrolysis heat potential 15% of electrical input. Unlimited feed and storage, no losses, no heat acceptance constraint, no thermal dynamics, no compression/capture energy, no CAPEX. No actual reserve market or HVK lock implemented.
Modes: continuous fuel only, continuous heat recovery, cheap-hour heat recovery, strategic reserve placeholder (identical to cheap-hour heat recovery, not independent result).
| Product | Mode | Electricity MWh | Cost EUR | Heat potential MWh | Product t | CO2 t | Delivered MWh | Closing t |
|---|---|---:|---:|---:|---:|---:|---:|---:|
|CH4|continuous fuel|171702.924|8585146|0|6445.848|17682.188|16800|4026.842|
|CH4|continuous heat|171702.924|8585146|37032|6445.848|17682.188|16800|4026.842|
|CH4|flex heat|85851.462|1717029|24396|3222.924|8841.094|16800|803.918|
|CH3OH|continuous fuel|177062.679|8853134|0|17165.357|23576.250|16800|11089.408|
|CH3OH|continuous heat|177062.679|8853134|37032|17165.357|23576.250|16800|11089.408|
|CH3OH|flex heat|88531.339|1770627|24396|8582.679|11788.125|16800|2506.729|
All unmet zero within floating-point tolerance. Flex avoids 84240 MWh electrolysis relative to continuous, not a contracted reserve. Continuous produces twice the fuel; cost comparison is not equal output. Heat is potential, not delivered. CO2 use is not permanent removal. 20 MW excludes synthesis auxiliaries. Next: integrated existing modules, actual prices and demand, constrained storage, thermal state, equal delivery plus terminal stock, separate reserve lock, financing and revenues. No CI run claimed.
