# SM-024-RP-TP31-OD-01 — Who could optimise the whole? Origin–destination data inventory

**Status:** Phase 1 of 3, v0.1
**Date recorded:** 2026-12-01
**Workstream:** TP3.x material flows / TP1.3 decision power
**Parent:** SM-024 opening thesis ("each actor optimises its own balance sheet") and § 03 caveat ("Without a goods-flow matrix … pull is an assumption, not a demonstrated mechanism")

## Question

Is the northern logistics problem a lack of routing optimisation, or that no one optimises the system as a whole?

A routing model cannot answer this on its own. If a computed optimum is cheaper than the observed chain, the gap mixes four things: missing information, conflicting incentives, missing decision power, and constraints the modeller does not see (frequency, reliability, contract terms, ice class, the customer's required port). Actors already optimise their own costs; apparent inefficiency is often a cost the analyst cannot observe [A].

The sub-study therefore runs in three phases:

1. **Inventory** (this note): what public origin–destination (OD) data exists for northern flows, at what resolution, and who holds the rest.
2. **Comparison** (to be pre-registered before any flow values are viewed): integrated chains, where information, incentives and decision power sit in one organisation (forest industry, SSAB Raahe, mines), against fragmented chains (containers, trailers, general cargo), on the same OD pairs where the data allow. If integrated chains use the northern network differently, coordination is a binding constraint. If they use it the same way, the northern route does not pay even for those who could optimise it.
3. **Limits**: record which questions cannot be answered because the data are not available. That list is itself a finding about where decision power sits.

**Contamination rule.** Phase 1 used table metadata, documentation and one API field check only. No flow values (tonnes by region, port or partner) were viewed for this note, so phase 2 can still be pre-registered blind.

## Inventory

| Source | Resolution | OD? | Access | Status |
|---|---|---|---|---|
| Statistics Finland road freight survey, public tables (StatFin `kttav`, 11 tables) | Finland total by goods group, distance class, vehicle, weight class | **No.** No regional dimension in any public table. | Open | **[M]** Metadata checked 1.12.2026 |
| Same survey, microdata | Municipality to municipality, sample survey | **Yes**, road only | Research access [A]. Traficom used the 2023 municipality-to-municipality data to map port hinterlands | **[M]** use by Traficom; access route **[—]** |
| Eurostat road freight (national) | Region of loading and unloading published together only at NUTS-2; loading or unloading alone at NUTS-3 | NUTS-2 only | Open | **[M]** Regulation 202/2010 annex. The northern and eastern regions form one NUTS-2 area, FI1D [A] |
| Rail statistics (StatFin `rtie`) | Finland total by goods group; wagons by border point, including Tornio | **No** | Open | **[M]** Metadata checked |
| Rail OD | — | — | Not public. Traficom could not determine rail hinterlands; interview rail details withheld from the public report | **[M]** Traficom 14/2025 p. 15 |
| Foreign shipping (StatFin `uvliik`) | Port × cargo type × direction (monthly); country × cargo type; containers and trailers by port | Port ↔ country not combined | Open | **[M]** Metadata checked |
| Eurostat maritime, main ports (`mar_go_qm_fi`) | Main port × partner maritime entity × cargo type × direction, quarterly | **Port ↔ partner** for ports over 1 Mt/year | Open | **[M]** Dataset structure |
| Domestic shipping (StatFin `kvliik` 12in) | Origin port × destination port | **Yes**, small volumes | Open | **[M]** Metadata checked |
| Digitraffic port calls (Portnet) | Per call: previous port, next port, arrival with cargo, discharge/not loading, forwarder name, draught | Vessel port pairs, no tonnage or cargo type | Open, via `aci-policy-proxy ?meri=api/port-call/…` | **[M]** Fields checked 1.12.2026; history depth **[—]** |
| Finnish Customs (Uljas) | Trade by goods, country, transport mode; regional trade statistics exist | Region × port **[—]** | Open API, CC BY 4.0 | Dimensions not checked: Uljas is not reachable from the workspace **[—]** |
| Traficom national model system LEM, freight model | 29 commodity groups by region, distributed to ~9,000 zones; inputs include Customs, road survey, Portnet and VR rail data | Will contain zone-level flows [A] | Use from 2028; publication of data or outputs not stated | **[M]** Traficom slides 6/2024 |
| Traficom 14/2025 port freight study | Hinterlands from the road survey plus port interviews; qualitative region lists, no region-to-port matrix | No | Public report. A separate port-specific report is for authorities only | **[M]** |
| Sweden: Commodity flow survey VFU 2021 (Trafikanalys) | Regional, by industry and goods type | **Yes** | Public; feeds the national freight model Samgods (PWC matrices 2019, 2045) | **[M]** |

## What the inventory shows

1. **No public dataset links a northern Finnish origin or destination to the port the goods actually used.** Road OD exists only as survey microdata. Rail OD does not exist in public form at all, not even in the authorities' own public port study. Customs region × port is unverified.
2. **The state is building the tool the question needs.** Traficom's LEM freight model combines Customs, road survey, Portnet and VR rail data, and lists "optimisation of transport routes" among its freight questions. It enters use in 2028. Whether its matrices will be public is not stated [—].
3. **Sweden publishes what Finland does not.** VFU gives regional commodity flows and feeds Samgods. Two sides of the same Bothnian corridor are therefore observable at different resolutions [A]. Finland had no comparable national freight model as of 2022 (Traficom).
4. **Rail is the sharpest gap.** VR holds the only rail OD data. The authorities' public port study could not map rail hinterlands, and the rail details from interviews were withheld. In SM-024's terms, the data owner on the domestic trunk line is the same organisation as the operator [A].

## Phase 2: options for the comparison

The comparison can be done in two ways. Choose one before any values are viewed.

**A. Road survey microdata (preferred, slower).** Apply for research access to the municipality-to-municipality road survey. Test: for goods loaded or unloaded in northern municipalities, compare the share trucked to or from southern ports between integrated goods groups (NST forest, metal and mineral products) and fragmented ones (grouped and unidentifiable goods). Integration is proxied by goods group, and the proxy must be fixed in the pre-registration. Weakness: road only, and a sample survey.

**B. Public proxy (fast, weaker).** Eurostat port × partner × cargo type plus Digitraffic port calls. Test: on the same partner pairs, do northern ports carry integrated cargo types (dry bulk, forest-product general cargo) at a different share than fragmented ones (containers, Ro-Ro units)? Weakness: there is no inland origin, so the hinterland has to be assumed. It answers "does the north handle fragmented cargo at all", not "does northern cargo go south".

Option B can start now and A can follow. Either way, the pre-registration comes before the first table of values.

**Decision, 2026-12-01:** B dropped. Its answer is already known: CASE-05 § 8.7 shows Oulu and Kemi had almost no trailer traffic in 2023, so B could not be run blind and would not reach the question. Phase 2 proceeds with A; pre-registration in `SM-024-RP-TP31-OD-02-preregistration.md`.

## Phase 3: early entries

| Question that cannot be answered with public data | Why | Holder |
|---|---|---|
| Which port do northern Finland's container imports use? | No inland OD for maritime cargo | Customs, forwarders, Portnet (cargo-level) [A] |
| Rail hinterland of any Finnish port | Rail OD not public | VR [M] |
| Port-specific hinterland results | Restricted report | Traficom / authorities [M] |
| Northern Finland flows at the resolution Sweden publishes for its north | No commodity flow survey published [A] | — |
| Road tonnes from the north to port municipalities by goods group (the OD-02 outcome) | Public tables give either region-to-region without goods groups (archived annex tables, AVI areas, at least 2012–2017) or goods groups by region without the other end (Eurostat NUTS-3). The combination exists only in survey microdata | Statistics Finland [M] |
| Which ports northern firms use, by goods type | 2013 regional company survey reports port hubs as response shares, not tonnes and not by goods type (107 responses) | Pohjois-Pohjanmaan liitto B:69 [M] |

## Sources

- Statistics Finland, StatFin databases `kttav`, `rtie`, `uvliik`, `kvliik`: table metadata via aci-pxweb-proxy, retrieved 1.12.2026.
- Commission Regulation (EU) No 202/2010, annex (Eurostat road freight tables, NUTS levels).
- Eurostat, `mar_go_qm_fi`: Gross weight of goods transported to/from main ports, Finland, quarterly (dataset structure via DBnomics).
- Digitraffic Marine, `api/port-call/v1/port-calls` (Portnet): fields checked 1.12.2026.
- Finnish Customs, Uljas API documentation (CC BY 4.0).
- Traficom 14/2025, Satamien tavaraliikenneselvitys (12.5.2025), pp. 10, 14–16, 24–28.
- Traficom, Valtakunnallinen liikenteen ennustemallijärjestelmä (LEM), Analyysiverkosto 12.6.2024.
- Traficom, Valtakunnalliset liikenne-ennusteet 25.1.2022.
- Trafikanalys, Varuflödesundersökningen 2021 (Statistik 2022:33); Trafikverket, Samgods PWC matrices 2019 and 2045.
