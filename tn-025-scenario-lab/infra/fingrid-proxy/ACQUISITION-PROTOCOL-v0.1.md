# Fingrid historical acquisition protocol v0.1

Status: design and test gate; **not yet live-validated**.

## Why this protocol exists

The current Worker performs exactly one upstream request for each acquisition. It does not paginate. The legacy WEM harvester splits selected high-volume series into 12-hour requests, but averages the returned observations into hourly rows and deduplicates timestamps before export. Neither implementation currently proves complete raw-series retrieval over a calendar year. Previous automated acquisition attempts have also shown that aggressive request cadence and large/dense requests are operational risks even where a manual year export succeeds; the exact failure mechanism must be established from request/response evidence rather than guessed.

Fingrid documents a limit of 10,000 API requests per 24 hours and one request every two seconds per API key. The API documentation also warns that dataset update frequency varies and that source data can contain missing or erroneous observations. Therefore acquisition must be resumable and completeness must be measured, not inferred from HTTP success.

## Non-negotiable distinctions

1. **Time slicing** divides a requested period into deterministic, non-overlapping UTC windows.
2. **API pagination** retrieves additional pages for one window. The present Worker does not implement it. Do not invent a page parameter or assume the provider response is complete until confirmed against the current official API contract and a live response.
3. **Raw archival** stores each exact upstream response body and its receipt separately in R2. No averaging, filtering, sorting, or deduplication before archival.
4. **Normalization** is a later, separately versioned transformation. Duplicate timestamps remain visible in raw evidence.
5. A successful HTTP response is not proof of completeness. A period is complete only after native-resolution coverage, duplicates, boundaries, and expected response structure have been checked.

## UTC window convention

All windows are half-open: `[start, end)`. Adjacent windows must share one boundary exactly, with no overlap:
- window 1: `[2024-01-01T00:00:00Z, 2024-01-02T00:00:00Z)`
- window 2: `[2024-01-02T00:00:00Z, 2024-01-03T00:00:00Z)`

Use UTC throughout. Do not create windows from local Finnish calendar days; daylight-saving transitions would make those windows 23 or 25 hours.

## Dataset cadence and theoretical counts

These are expected cadence counts for a fully populated UTC day, not claims about actual provider completeness:

| Dataset | Measure | Native interval | Expected/day |
|---|---|---:|---:|
| 33, 34 | ordered balancing energy | 1 h | 24 |
| 327, 328, 332 | mFRR capacity / offers | 1 h | 24 |
| 342 | instantaneous activated mFRR | 1 min | 1,440 |
| 375, 376 | activated mFRR up/down | 15 min | 96 |

Validity windows must be respected before acquisition:
- 342 is listed as valid from 2024-05-16.
- 375 and 376 are listed as valid from 2025-03-04.
- 33/34 are hourly energy series and must not be conflated with the newer 15-minute activated-power series.

For leap-year 2024, 8,784 hourly, 35,136 quarter-hourly, and 527,040 minute-level timestamps are theoretical full-year counts. They are not universal targets for datasets whose validity begins later or whose source has missing observations.

## Staged calibration — do not jump to a year

### Stage A: one-day contract probe

Start with dataset 34, 2024-01-01 UTC, one 24-hour window.

Capture and inspect:
- exact request URL and query parameters;
- HTTP status and response headers;
- raw response body and byte count;
- JSON envelope and observation field names;
- returned timestamp format, timezone, sort order and boundary behavior;
- number of observations and unique timestamps;
- whether the response indicates pagination, truncation, or a maximum page size;
- R2 object and receipt; SHA-256 recomputed from downloaded raw bytes.

Acceptance: 24 expected hourly timestamps, no duplicates, no out-of-window observations, valid raw-body hash, and a response shape understood well enough to implement deterministic parsing. If the API does not provide all 24 observations, investigate before extending the window.

### Stage B: seven-day probe

Dataset 34, 2024-01-01 through 2024-01-08 UTC, acquired as seven separate one-day requests.

Acceptance:
- seven distinct raw response objects and receipts;
- exactly 168 expected hourly timestamps, subject to explicit provider-side missingness;
- no gaps or duplicate timestamps across adjacent windows;
- boundary test confirms no timestamp is lost or counted twice;
- interrupted run can resume without silently overwriting an earlier acquisition;
- a repeated acquisition is stored as a new vintage, not substituted for the first.

### Stage C: January probe

Dataset 34, 2024-01-01 through 2024-02-01 UTC, 31 daily requests.

Acceptance: all Stage B checks plus a 744-hour coverage report and an auditable list of missing intervals. Do not label the month complete if any request failed, any response was truncated, or the coverage check is inconclusive.

### Stage D: cadence-specific probes

Only after Stage C passes:
- dataset 342: one UTC day, verify up to 1,440 minute timestamps and the exact instantaneous-sample semantics;
- dataset 375 or 376: one UTC day in a period after 2025-03-04, verify up to 96 quarter-hour timestamps;
- a capacity series such as 327: one UTC day and compare the returned schema with dataset 34.

Do not infer that a tested dataset's response semantics apply to all other dataset IDs.

## Retry, resume, and revision rules

- Every request gets a deterministic logical slice ID based on dataset ID and UTC start/end, plus a unique acquisition/vintage ID.
- Retry only failed requests. Preserve every successful response even if a later slice fails.
- Never treat an empty response as zero-valued measurements. Record it as an empty provider response and classify it only after checking dataset validity and source semantics.
- Do not overwrite a previous raw object on retry or re-fetch. Store a new acquisition ID and link it to the same logical slice.
- Compare hashes and parsed observations between vintages. A changed response is a source revision, not an automatic correction to the earlier archive.
- Do not silently deduplicate raw observations. Report duplicate timestamps and resolve them only in a versioned normalized dataset with an explicit rule.
- Do not issue requests faster than the documented API-key limit. The Worker Durable Object currently serializes requests at two-second intervals; the upstream limit remains authoritative.

## Required automated tests before live expansion

- half-open adjacent-window generation and exact UTC boundaries;
- leap-year and month-length calculations;
- page handling only after official semantics are verified;
- response truncation / page-size cap detection;
- missing timestamp and duplicate timestamp reporting;
- response containing observations outside the requested window;
- 429 and 5xx retry, timeout and interrupted run;
- resume after a partial multi-day acquisition;
- identical re-fetch and changed-vintage comparison;
- R2 write failure and receipt/body hash mismatch;
- empty response distinguished from failed request and from a dataset not yet valid.

## Current implementation status

- Worker raw-body archival and receipt: implemented and covered by mocked tests.
- Worker API pagination: **not implemented**.
- Multi-day orchestration and resumable manifest: implemented in `acquisition-client.mjs`; supports `--datasets=...`, sequential requests, five-second default pacing, per-slice checkpointing and resume.
- Live Fingrid response envelope / pagination semantics: **not yet verified in this project**.
- Live R2 round-trip: **not yet verified**.
- Full-year acquisition: **not authorized by evidence yet**.
- Multi-dataset client tests: implemented; current CI run must verify the latest commit before this change is treated as passing.
- Dataset-specific chunk size: currently supplied per run, not automatically selected by dataset. Start with hourly/15-minute datasets in daily slices; run the one-minute dataset 342 separately with shorter slices (initially 6 hours) until payload size and completeness are measured.

## Sources

- Fingrid API instructions: https://data.fingrid.fi/en/instructions
- Fingrid API base: https://data.fingrid.fi/api
- Fingrid states 10,000 requests per 24 hours and one request every two seconds per API key; dataset update frequencies vary and applications should handle downtime defensively.
- Fingrid timestamp convention (UTC): https://data.fingrid.fi/en/about
