# Fingrid acquisition proxy — technical specification v0.1

**Date:** 2026-12-03  
**Status:** design specification; not deployed  
**Consumer:** TN-025 learning platform  
**Deployment target:** Cloudflare Worker + private R2 bucket  
**Legacy service:** the existing WEM Worker remains untouched and operational.

## 1. Purpose and boundary

The new service is a controlled acquisition gateway for Fingrid Open Data. It is not a general-purpose URL proxy, data-cleaning pipeline, or model. It must preserve the distinction between the source response and any later transformation.

The service has two logically separate outputs:
1. an immutable raw-response object in private R2;
2. a small acquisition receipt returned to the caller, containing the source request identity, retrieval metadata, integrity hash and storage reference.

The Worker must not average, interpolate, normalize signs, convert units, deduplicate, or otherwise rewrite source observations. Those operations belong to versioned downstream processing.

## 2. Components

- **Cloudflare Worker:** validates caller identity and request parameters, applies an allowlist, calls Fingrid, handles bounded retries and writes exact response bytes to R2.
- **Cloudflare secrets:** `FINGRID_API_KEY` and `INGEST_TOKEN`; neither appears in source code, browser code, logs, Git history or response payloads.
- **Private R2 bucket:** stores raw response bytes and a sidecar receipt. Public bucket access is disabled.
- **ACI-Geno importer:** fetches the receipt/object through an authenticated route or controlled export, validates hashes and metadata, then writes a versioned acquisition manifest. The model never reads directly from a mutable live endpoint.

The Worker is stateless apart from R2 persistence. R2 is the raw archive; Git is the versioned record of manifests, schemas, tests and derived artifacts. Large raw responses need not be committed to Git.

## 3. Initial allowlist

The first release supports only these Fingrid dataset IDs, subject to a fresh catalogue check at implementation time:

| ID | Measure | Native resolution | Unit | Initial interpretation |
|---:|---|---|---|---|
| 33 | Ordered downward balancing energy | 1 h | MWh/h | Historical series; negative sign |
| 34 | Ordered upward balancing energy | 1 h | MWh/h | Historical series |
| 327 | mFRR upward capacity procured, hourly market | 1 h | MW | Procured capacity |
| 328 | mFRR downward capacity procured, hourly market | 1 h | MW (catalogue listing must be reconfirmed) | Procured capacity |
| 332 | mFRR upward capacity offers, hourly market | 1 h | MW | Offers |
| 342 | Activated instantaneous mFRR | 1 min | MW | Instantaneous activated power |
| 375 | Activated mFRR upward sum | 15 min | MW | Activated regulation power |
| 376 | Activated mFRR downward sum | 15 min | MW | Activated regulation power |

Do not treat these measures as interchangeable. Catalogue title, unit, interval, status, valid-from/to and sign convention must be captured at retrieval time. The table is a starting allowlist, not a substitute for runtime metadata verification.

## 4. Request contract

Initial endpoint: `POST /v1/acquisitions`.

Request JSON:
- `dataset_id`: integer from the allowlist;
- `start`, `end`: explicit ISO-8601 timestamps with UTC offset or Z; start inclusive, end exclusive;
- `purpose`: non-empty experiment/evidence identifier;
- optional `page_size`: bounded server-side; caller cannot override provider limits arbitrarily.

Rules:
- Reject missing timezone, invalid dates, start >= end, unknown dataset IDs and periods outside catalogue validity.
- Maximum request window: 31 days in v0.1. Longer periods are split into deterministic bounded chunks by the importer.
- No caller-supplied upstream URL, arbitrary headers, arbitrary query parameters or dataset-name interpolation.
- Caller authenticates with `Authorization: Bearer <INGEST_TOKEN>`. Compare secrets in constant-time where supported.
- CORS allowlist is limited to explicitly configured origins; server-side acquisition is preferred.
- Responses must never include either secret.

The Worker constructs the Fingrid URL and headers itself. The API key is sent only in the documented `x-api-key` header.

## 5. Retrieval and raw preservation

For each acquisition:
1. Validate request and resolve the current catalogue metadata for the dataset, or use a versioned catalogue snapshot whose freshness is recorded.
2. Build the exact Fingrid request URL and request parameters.
3. Fetch with timeout and bounded retry for 429 and transient 5xx responses. Respect `Retry-After`; use exponential backoff with jitter and a strict total retry/time budget.
4. Preserve the exact response body bytes before parsing or transformation.
5. Calculate SHA-256 over those exact bytes.
6. Write the bytes to a unique R2 object key; never overwrite an existing object.
7. Write a JSON receipt sidecar containing request, response and storage metadata.
8. Return the receipt only after both writes succeed. If storage fails, return an error; do not report a successful acquisition.

Suggested object key:
`raw/fingrid/dataset=<id>/retrieved_date=<UTC-date>/<acquisition_id>/response.bin`

A repeated request creates a new acquisition ID and new vintage, even if the body hash is identical. Identical hashes may be linked as identical content, but records are not overwritten.

## 6. Receipt schema (v0.1)

Required fields:
- `receipt_schema_version`: `1.0`
- `acquisition_id`: UUID
- `source`: `Fingrid Open Data API`
- `dataset_id`, `dataset_title`
- `catalogue_metadata`: unit, native interval, status, valid_from, valid_to (nullable), sign convention (nullable), metadata_checked_at
- `request`: exact upstream path/query excluding secrets, start, end, request parameters
- `retrieved_at`: UTC RFC3339 timestamp
- `http_status`, `content_type`, `provider_request_id` (nullable)
- `raw_body_sha256`, `raw_body_bytes`
- `r2_object_key`
- `worker_version` / deployed commit identifier
- `result_status`: `stored` only after successful R2 write
- `warnings`: array; never silently convert warnings to success semantics.

Do not store the API key, bearer token, or authorization headers in the receipt.

## 7. Error semantics

Use explicit non-2xx errors for:
- 400 invalid request;
- 401 missing/invalid caller token;
- 403 dataset not allowlisted;
- 413 response exceeds configured safe limit;
- 429 local rate limit;
- 502 upstream Fingrid failure or invalid upstream response;
- 503 storage unavailable;
- 504 upstream timeout.

Do not return HTTP 200 with an empty array for upstream failure, malformed JSON, absent data, or storage failure. Empty but valid source data is distinguishable from failed retrieval and must be recorded with the actual upstream status and response hash.

Logs contain acquisition ID, dataset ID, timing, status and byte counts only. No credentials and no full sensitive headers.

## 8. Completeness and time semantics

The Worker preserves source timestamps exactly. It does not infer local time, convert UTC to Europe/Helsinki, or fill missing points.

The importer performs dataset-specific completeness checks using the native interval and the provider's actual timestamp convention:
- expected interval count;
- actual distinct timestamps;
- duplicates;
- out-of-range points;
- null values;
- gaps;
- timestamp parsing failures.

A 168-hour period with 168 unique hourly buckets is not automatically complete for a sub-hour dataset. Completeness must be evaluated at the native point interval. Partial retrieval remains partial; no interpolation in acquisition layer.

## 9. Security and operational requirements

- API key and ingest token are Cloudflare Worker secrets.
- R2 bucket is private; access uses Worker-mediated authorization or controlled service credentials.
- No generic proxy route; only fixed Fingrid host and allowlisted dataset endpoints.
- Bound request duration, response size, concurrency and caller rate.
- Enforce TLS; validate upstream host and response content type.
- Redact credentials and tokens from all logs and error bodies.
- Rotate secrets without code changes.
- Add health endpoint that reports service version and dependency readiness, never secrets.
- Retention, backup and export policy for R2 must be documented before production use.

## 10. Acceptance tests

The implementation is accepted only when all tests below pass against a mocked Fingrid API and an isolated test bucket. A live smoke test is a separate step and must not replace deterministic tests.

1. Valid allowlisted dataset and bounded period produce a stored raw object and receipt.
2. SHA-256 in receipt matches the exact stored bytes.
3. Stored body is byte-for-byte identical to mocked upstream body.
4. Unknown dataset and arbitrary upstream URL are rejected.
5. Missing/invalid caller token is rejected.
6. API key and ingest token never appear in response, receipt, logs or source.
7. Missing timezone, invalid range and overlong period are rejected.
8. 429 honors Retry-After and retries only within budget.
9. Transient 5xx retries within budget; exhausted retries return explicit failure.
10. Timeout returns explicit failure; no successful receipt is created.
11. R2 write failure returns explicit failure; no false success receipt.
12. Valid empty upstream response is recorded as empty, not confused with an upstream error.
13. Malformed JSON is rejected and raw bytes are retained in a quarantined/error acquisition record if safe to do so.
14. Repeated identical request creates a new acquisition vintage and does not overwrite prior object.
15. Source timestamps and sign values are preserved exactly.
16. Partial and duplicate timestamps are reported by importer validation; Worker does not repair them.
17. Different native intervals are validated with different expected-point counts.
18. Dataset metadata changes create a new metadata snapshot/version and do not rewrite old receipts.
19. CORS rejects unapproved origins.
20. Response-size and caller-rate limits are enforced.

## 11. Deployment gates

- **Gate A — code:** unit/contract tests pass; secret scan clean; dependency review complete.
- **Gate B — Cloudflare staging:** secrets configured, private R2 bound, mock tests pass.
- **Gate C — live smoke test:** one small, explicitly bounded period from a single dataset; verify receipt, raw bytes and SHA-256 independently.
- **Gate D — multi-resolution test:** one hourly, one 15-minute and one 1-minute dataset; verify native interval coverage and no semantic mixing.
- **Gate E — learning-platform import:** importer creates a versioned evidence manifest with provenance and missingness report.

No production data collection or WEM endpoint migration before all gates are signed off.

## 12. Explicit non-goals for v0.1

- No dashboard or browser UI.
- No automatic interpolation, resampling, unit conversion or sign normalization.
- No automatic model recalibration.
- No arbitrary proxying of other hosts.
- No replacement of the legacy WEM Worker.
- No claim that an HTTP-successful response is complete or physically valid.

## 13. Open implementation decisions

These are deliberately unresolved until code/deployment constraints are checked:
- exact Cloudflare R2 retention and backup policy;
- whether the importer reads R2 through a short-lived signed URL or a dedicated authenticated download route;
- exact Fingrid response envelope and pagination behavior per dataset;
- whether catalogue metadata can be queried programmatically or must be pinned from catalogue snapshots;
- operational rate limits appropriate for the registered Fingrid API key.
