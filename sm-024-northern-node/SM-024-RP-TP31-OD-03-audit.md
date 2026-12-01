# SM-024-RP-TP31-OD-03 — Audit note: what the port and border data do, and do not, establish

**Recorded:** 2026-12-01  
**Status:** Review of OD-03 v0.1; no source data or OD-02 outcome changed.

## 1. Findings that are reasonably supported

- In 2025, Oulu, Kemi, Tornio and Raahe together handled about 13.4% of Finland's foreign maritime cargo, 55.3% of the selected metals/ores classes and 14.3% of the selected forest-product classes, but only 4.3% of TEU, 1.7% of general cargo and 0.16% of trailer units. This establishes a marked difference in the cargo mix passing through northern ports. It does not establish where northern-origin fragmented cargo went.
- The reported Helsinki general-cargo due for a hypothetical 32 t gross trailer is €113 at €3.54/t. Against the cited 740 km road-leg estimate (€814–1,406), that specific cargo due is relatively small.
- The Customs data show substantial road-mode foreign trade at Finland's land border and substantial heavy-vehicle movements at northern crossing points. These are real cross-border flows, but their inland origin, destination and purpose are not identified by these tables.

## 2. Claims requiring narrower wording

### 2.1 Port calls are not trailer sailings or available capacity

The agg.py script counts port-call records with an arrival in 2025 and domesticTrafficArrival false, then classifies calls using names in agentInfo where role == 2. The result is a count of calls associated with named agents/operators, not a direct count of scheduled departures, trailer-capable sailings, trailer slots, freight capacity, or actual trailer movements.

A call may carry several cargo types, or none of the relevant trailer cargo. The name in the notification may be an owner, operator or charterer rather than the commercial line selected by a forwarder. The report itself notes that the company field does not always equal the line brand.

Therefore:
- “about two Wallenius SOL calls per week at Oulu” and “about nineteen Finnlines/Transfennica calls per week at Hanko” are call-rate calculations, not proven trailer-service frequencies or capacity comparisons;
- the statement that trailer-carrying RoRo/ro-pax lines do not call in the north needs qualification, since Wallenius SOL is itself a northern RoRo/LoLo operator;
- the density hypothesis is plausible, but this dataset alone does not measure the density of bookable trailer slots, destinations, departure times or rates.

The raw port-call records were not retained because they contain personal names. For reproducibility, retain a privacy-filtered audit extract if permitted: port, call ID, ATA, domestic/foreign flag, agent name/role, vessel type and any cargo/terminal indicator, with personal names removed.

### 2.2 The port-charge comparison is not a whole port-cost comparison

The €113 calculation covers one published Helsinki cargo due under one tariff category. It does not include stevedoring, terminal handling, storage, documentation, trailer lift-on/lift-off, vessel freight, schedule-related inventory cost or empty repositioning. Northern port tariffs were not found, and northern stevedoring is quoted case by case.

The €/km comparator is a secondary European full-truckload estimate, not a verified Finnish contract rate for the actual Röyttä–Helsinki movement.

The defensible conclusion is narrower: **the published Helsinki cargo due alone is unlikely to explain a 740 km road haul.** OD-03 does not yet establish that total port-side costs are immaterial or that northern port costs are competitive.

### 2.3 Border crossings do not identify the northern hinterland's cargo

The Uljas border-traffic table counts loaded vehicles by crossing point over November 2025–October 2026. The foreign-trade table counts tonnes by goods group, partner country and transport mode at the border in 2025. Neither provides the inland origin/destination needed to attribute all those flows to northern Finland.

In particular:
- the 2.38 Mt road-mode trade total is a border-mode total, not a measured total of northern-origin or northern-destination goods;
- the approximately 302,000 loaded lorry crossings at northern land points include local cross-border movements, transit and through traffic;
- the comparison between northern-region export value and all road-mode export value does not quantify the transit share. Customs' regional attribution is by the trading company's establishment, while the border table is classified by border transport mode and partner country. The two tables do not form an origin–destination matrix.

Thus “a large part of the lorry flow is through traffic from southern and central Finland” remains a hypothesis, not a measured finding. The proposed TMS count comparison could help identify corridor traffic intensity, but would still need to distinguish local traffic, north-origin traffic and transit.

## 3. What the next data step should establish

1. **Port-call side:** obtain scheduled service timetables and trailer/LoLo capacity by port, line, destination and week; distinguish vessel calls from bookable freight departures.
2. **Cost side:** obtain comparable door-to-door quotes for one defined cargo unit and origin–destination pair, itemising first/last mile, terminal handling, port dues, sea freight, dwell and empty return.
3. **Land-border side:** use TMS counts only as a corridor screen; seek a source that identifies vehicle origin/destination or through movements before assigning the traffic to the northern hinterland.
4. **OD-02:** keep its road-survey result separate from the port-throughput and border-crossing evidence. None of these aggregate tables supplies the locked OD-02 outcome.

## Source and reproducibility note

- Primary descriptive results and scripts: SM-024-RP-TP31-OD-03-port-charges-and-volumes.md, data/od03/, data/uljas/.
- Port-call aggregation logic: data/od03/hae_pc.py, data/od03/agg.py.
- Customs query logic: data/uljas/uljas_raja.py, data/uljas/uljas_ktapa.py, data/uljas/uljas_yhdistely.py.
