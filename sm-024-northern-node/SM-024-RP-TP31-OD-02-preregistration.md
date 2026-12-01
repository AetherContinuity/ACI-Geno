# SM-024-RP-TP31-OD-02 — Pre-registration: do integrated and fragmented chains from the north use different ports?

**Status:** DRAFT. This file locks when merged to `main`; the lock time is the merge commit timestamp. After that it is not edited. Corrections go into `SM-024-RP-TP31-OD-02-deviation-N.md`, recorded before the result they affect.
**Date:** 2026-12-01

**Data status, 2026-12-01:** no public source holds the outcome table. Public road statistics give region-to-region tonnes without goods groups (archived annex tables, at least 2012–2017) or goods groups by region without the other end (Eurostat NUTS-3 loading and unloading tables). The test runs only if a tabulation or research access to the survey microdata becomes available. The design is recorded now so that it predates any such data.
**Parent:** SM-024-RP-TP31-OD-01 (phase 1 inventory)
**Markings:** [M] measured or published, [L] calculated, [A] assessment, [—] unknown.

## Question

From the same northern hinterland, do goods carried in integrated chains (where one organisation holds information, incentives and decision power) reach the sea through different ports than goods carried in fragmented chains?

SM-024's opening thesis is that "each actor optimises its own balance sheet" and no one owns the whole. If that is the binding constraint, fragmented chains should route through southern ports more than integrated ones from the same origin. If integrated chains route south just as much, the northern route does not pay even for actors who can optimise the whole chain, and the coordination thesis loses its main support.

## Why the public proxy (option B in OD-01) was dropped

Option B would have measured whether northern ports handle fragmented cargo at all. That is already known: CASE-05 § 8.7 records that Oulu and Kemi had almost no trailer traffic in 2023, while Helsinki and Hanko dominate [M]. B could not have been run blind and would not have answered the question. What is not known is where the north's fragmented cargo goes instead, and that needs inland origin data.

## Already seen (2026-12-01)

- Port trailer counts 2023 and national unitised totals 2025 (CASE-05 § 8.6–8.7).
- Foreign sea traffic by northern port 2025, rounded (CASE-03).
- Traficom 14/2025 qualitative hinterland lists: for example, Oulu exchanges general cargo with Lapland, and Kemi receives concentrates, board and pulp from Lapland (OD-01).
- Archived Statistics Finland road freight annex tables, seen as search snippets on 2026-12-01: tonnes between regional state administrative agencies (AVI areas) in 2012, and tonnes departed, arrived and internal by region in 2015 and 2017. All goods combined, no port dimension.
- **Not seen:** any road tonnage by goods group between northern regions and port municipalities. That is the outcome of this test.

## Data

A commissioned tabulation from Statistics Finland's road freight survey (Finnish-registered lorries over 3.5 t). The request is in the appendix. Pooled years 2019–2024, excluding 2020, to reduce sampling error. Traficom used a single year (2023) and noted the coverage limits.

**Northern hinterland (H):** the regions of Lappi, Pohjois-Pohjanmaa and Kainuu.

**Port groups,** by municipality of the other end of the trip:
- **North (PN):** Raahe, Oulu, Kemi, Tornio.
- **West (PW):** Kokkola, Pietarsaari, Vaasa, Kaskinen, Kristiinankaupunki.
- **South (PS):** Pori, Rauma, Uusikaupunki, Naantali, Turku, Hanko, Inkoo, Helsinki, Porvoo, Loviisa, Kotka, Hamina.

**Goods classes (NST 2007 groups):**
- **Integrated (I):** 06 wood and wood products, pulp, paper; 10 basic metals and fabricated metal products. Mainly produced by large firms that control their own logistics [A].
- **Fragmented (F):** 18 grouped goods; 19 unidentifiable goods (in containers and swap bodies). This is consolidated, multi-shipper cargo by definition.
- All other groups are excluded from the test and reported descriptively.

**Trips counted:** one end in H and the other in PN ∪ PW ∪ PS, both directions, survey-weighted tonnes. Trips with both ends in the same port municipality are excluded.

## Measures

For each class g ∈ {I, F}: **S_g** = tonnes between H and PS ÷ tonnes between H and (PN ∪ PW ∪ PS).

**D = S_F − S_I.** Standard error from the tabulation's sampling errors, or from record counts if errors are not supplied (method fixed in the appendix request; if neither is available, D is reported without a decision).

## Decision rule

The test is asymmetric because only one direction is decisive:

- **Coordination thesis loses support:** the upper bound of the 95 % interval is below 0.10. Integrated and fragmented chains from the north route south at similar rates (or integrated ones more), so the southern routing is not explained by missing coordination.
- **Consistent with the coordination thesis:** D ≥ 0.20 and the 95 % interval excludes 0. This is **not** proof. Liner frequency and scale economies in southern ports also predict D > 0, and this test cannot separate them from missing coordination. A positive result moves the question to phase 3: who could pool the north's fragmented cargo, and who holds the data needed to do it.
- **Undecided:** anything else.

Secondary, no decision rule: S_g by direction (to port / from port); S_g by region (Lappi, Pohjois-Pohjanmaa, Kainuu); the same shares with West counted as South; record counts per cell.

## What the result does not tell

- **Port municipality is not the port.** Unloading in Helsinki or Oulu may be consumption in the city rather than a port handover. If the survey holds a finer location (postal code or coordinates), the request asks for port-area flags, and the municipality version stays primary. The bias is likely larger for F (urban deliveries) than for I, so it pushes D upward [A]. A positive D is therefore weaker evidence than a D near zero.
- **Rail is missing.** Integrated chains use rail heavily (VR holds the only rail OD data; OD-01). If integrated goods move south by rail rather than road, S_I is understated.
- **Port-side mills have no road leg.** Kemi, Tornio, Raahe and Oulu mills load ships directly, so integrated goods in the road data come from inland plants.
- **Foreign hauliers** are not in the Finnish survey.

## Schedule

Lock before the tabulation is ordered. Compute when the tabulation arrives, with `D` and its interval from the delivered table only. No other cuts of the table are viewed before the primary result is recorded.

## Appendix: tabulation request to Statistics Finland (road freight survey)

Request (Finnish text to be sent by Marko Ruotsalainen):

> Tilaustyö: tieliikenteen tavarankuljetustilasto (kotimaan liikenne, suomalaiset kuorma-autot), vuodet 2019 ja 2021–2024 yhdistettynä.
>
> Taulukko: kuljetettu tavaramäärä (1000 t, painotettu) sekä otoshavaintojen lukumäärä ja keskivirhe tai luottamusväli, luokiteltuna:
> 1. lähtö-/määräalue: Lappi, Pohjois-Pohjanmaa, Kainuu (maakunnittain);
> 2. toinen pää kunnittain: Raahe, Oulu, Kemi, Tornio, Kokkola, Pietarsaari, Vaasa, Kaskinen, Kristiinankaupunki, Pori, Rauma, Uusikaupunki, Naantali, Turku, Hanko, Inkoo, Helsinki, Porvoo, Loviisa, Kotka, Hamina;
> 3. suunta (maakunnasta kuntaan / kunnasta maakuntaan);
> 4. NST 2007 -tavararyhmät 06, 10, 18, 19 ja muut yhteensä.
>
> Lisäkysymys: onko lastaus- ja purkupaikasta saatavilla kuntaa tarkempi tieto (postinumero tai koordinaatti)? Jos on, sama taulukko satama-alueille rajattuna erikseen.
>
> Tarkoitus: tutkimus pohjoisen Suomen kuljetusketjujen satamavalinnasta (Aether Continuity Institute, SM-024). Tulokset julkaistaan vain taulukkotasolla tietosuojasääntöjenne mukaisesti.
