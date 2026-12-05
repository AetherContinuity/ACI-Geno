# Harvesting first screening — 2026-12-05
Verified successful run https://github.com/AetherContinuity/ACI-Geno/actions/runs/47513144415. 168h January 1–7 2024, 12 cases. Summary from job logs; hourly artifact configured for 90 days, not independently inspected. Columns buffer h, price threshold EUR/MWh, methane kg, methane MWh LHV, electricity MWh, electricity cost EUR, closing H2 kg, closing CO2 kg, rejected CO2 kg.

| h | threshold | CH4 kg | CH4 MWh | electricity | cost | H2 end | CO2 end | CO2 rejected |
|---|---|---|---|---|---|---|---|---|
|4|50|24636|342.445|578.729|20704|0|12000|256418|
|4|100|75446|1048.697|1893.336|137629|2766|0|129038|
|4|200|116301|1616.582|2882.318|337312|3459|0|16965|
|12|50|28156|391.366|663.633|24588|0|36000|222763|
|12|100|95909|1333.136|2468.765|181141|4863|11311|61592|
|12|200|122485|1702.543|3325.891|379647|10080|0|0|
|24|50|28156|391.366|667.233|25005|0|72000|186763|
|24|100|104708|1455.438|2678.625|197793|4863|47311|1455|
|24|200|122485|1702.543|3804.565|415584|20694|0|0|
|72|50|28156|391.366|681.633|31173|0|216000|42763|
|72|100|104708|1455.438|2678.771|197806|4863|48767|0|
|72|200|122485|1702.543|5120.918|559603|49884|0|0|

At threshold 100, 4→24h increases CH4 38.8%; 72h no further output. At 200, 12→72h same methane but closing H2 increases, electricity cost increases; unequal terminal stocks preclude economic ranking. CO2 availability synthetic 336t/week, maximum stoichiometric methane 122.485t. 24h/100 case 1455.438 MWh CH4 gives theoretical 654.947 MWh electric at .45, ~10.08 full-load hours at 65MW. Not integrated engine run. No capture energy beyond assumed buffer charge, no grid constraints, no commitment, no actual source profile, no CAPEX, no heat integration, no calibrated equipment. Results are screening only. HP2/HP3 transition scenarios not yet coupled. Next use annual chronology and equal terminal inventory or explicit inventory valuation, independent buffer sizing and integrated dispatch.