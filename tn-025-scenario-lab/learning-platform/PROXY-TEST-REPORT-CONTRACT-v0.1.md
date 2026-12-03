# TN-025 proxy test report contract v0.1

**Status:** draft  
**Date:** 2026-12-03  
**Scope:** common evidence/reporting contract for tests of existing public-data proxies and direct-source adapters.

## 1. Purpose and non-goals

The contract standardizes how a test run describes its identity, execution mode, requests, evidence, validation checks, result state and limitations.

It does not standardize source semantics. Each adapter remains responsible for its own routes, parameters, units, schemas, time resolution, source error interpretation, pacing and retry rules.

It does not create a new proxy, data collector, generic HTTP client, or data-normalization layer. It does not imply that a successful test proves data suitability for every research question.

## 2. Two evidence layers

A test run produces:

1. **Raw evidence and manifest** — exact response body bytes, response headers, request metadata, retrieval time, byte count and SHA-256. One request has one evidence record. Non-JSON and HTTP error bodies are retained too.
2. **Normalized test report** — run identity, result state, route-level checks, evidence references, limitations and summary.

The report references evidence by stable request_id; it does not embed or rewrite raw bodies. Existing ENTSO-E raw/, manifest.json and report.json layout can be retained. The first adapter change should map existing fields into this contract, not replace the acquisition implementation.

## 3. Required report fields

| Field | Type | Meaning |
|---|---|---|
| contract_version | string | Contract version, initially aci-proxy-test-report/0.1 |
| test_id | string | Stable test definition ID, e.g. entsoe-a11-a75-smoke |
| run_id | string | Unique execution identifier; never a secret |
| proxy_id | string | Registry ID, e.g. aci-entsoe-proxy; direct sources use their registered source ID |
| test_level | enum | synthetic, live_smoke, live_data, provenance, or cross_source |
| started_at, finished_at | UTC timestamp | Execution interval |
| result_state | enum | Run-level outcome from §5 |
| requests | array | Request/evidence references from §4 |
| checks | array | Explicit validation results from §6 |
| limitations | array | Known limits affecting interpretation |
| known_transformations | array | Proxy/client transformations known to have affected the response |
| summary | object | Counts of passed, failed, skipped and indeterminate checks |
| workflow_run_url | string or null | GitHub Actions run URL, null for local execution |

Optional fields may include git_commit, adapter_version, worker_version, requested_period, environment and artifact_root. Unknown values are null or omitted; they are never guessed.

## 4. Request/evidence record

Each request entry must include:

- request_id: unique within the run;
- method and route: HTTP method and route path, excluding credentials;
- request_parameters_redacted: parameters with API keys, tokens, cookies and personal identifiers removed;
- requested_at and retrieved_at: UTC timestamps;
- http_status: integer or null if no HTTP response was received;
- transport_error: string or null (DNS, TLS, timeout, connection failure, etc.);
- source_status_or_inner_error: parsed source/proxy-level error state, or null if unavailable;
- response_content_type: string or null;
- response_bytes: byte count;
- raw_response_sha256: SHA-256 of the exact stored response bytes;
- body_file and headers_file: relative artifact paths, or null when no response exists.

The exact response body is stored before parsing. A JSON parse failure must not discard the body. HTTP 200 with a source-level error remains a failed or partial request, not a successful data response.

## 5. Result states

Run-level states:

| State | Use |
|---|---|
| synthetic_pass | All required synthetic checks passed. Makes no live-availability claim. |
| live_pass | All required live checks passed for the exact tested routes, parameters and time window. |
| partial | Some required evidence/checks succeeded, but coverage is incomplete or at least one check is indeterminate. |
| source_error | The upstream source returned an explicit error or source-level failure. |
| worker_error | The proxy/Worker returned an explicit failure or malformed proxy-level response. |
| test_environment_error | The test could not establish a valid HTTP response because of the execution environment (DNS, TLS, network, runner, etc.). |
| rate_limited | A source/proxy rate limit was identified (including rate-limit errors inside HTTP 200 bodies). |
| schema_changed | A response was received, but its structure no longer satisfies the adapter's documented contract. |
| not_tested | No test execution was performed. |

The registry's blocked_by_missing_documentation is an inventory/readiness state, not a test result. It must not be used as a run-level result.\n\nResult-state precedence is conservative: a transport_error yields test_environment_error; an adapter-classified rate limit yields rate_limited; otherwise an explicitly classified source/Worker/schema fault is used. If the adapter cannot positively identify the fault domain, failed or incomplete checks yield partial. HTTP status alone must not be used to guess whether an upstream source or Worker failed.

Do not collapse source_error, worker_error and test_environment_error into a generic failure. They identify different fault domains.

## 6. Check record

Each check must include:

- check_id: stable, adapter-defined identifier;
- scope: transport, proxy, source, schema, time, units, coverage, provenance or cross_source;
- status: pass, fail, skipped or indeterminate;
- request_ids: evidence records used;
- observed and expected: structured values when applicable;
- message: concise explanation.

A skipped check is not a pass. An indeterminate check cannot be silently counted as success. Adapter-specific checks remain free to inspect domain details.\n\nA run may be live_pass or synthetic_pass only when it has at least one check and every check is pass. live_pass is forbidden for test_level=synthetic; synthetic_pass is reserved for test_level=synthetic. The JSON Schema enforces these constraints.

## 7. Interpretation rules

1. HTTP status alone never determines the run result.
2. A transport failure is not evidence that the Worker or upstream source is down.
3. A Worker HTTP 200 is not evidence that the upstream source returned valid data.
4. Empty data, explicit zero, null, missing time slots and parser failure are distinct states.
5. Observed, carried-forward, interpolated, derived and estimated values must not be conflated. If a proxy has already erased that distinction, report the limitation; the client must not pretend to reconstruct it.
6. Physical flow, commercial exchange, transfer capacity and area price remain distinct concepts.
7. A live result is bounded to the exact route, parameters and time period tested. It is not a blanket proxy certification.
8. Retry policy, pacing and concurrency are adapter/source-specific. The common harness must not add retries or parallel calls by default.
9. Secrets must not appear in reports, URLs, logs or artifacts. Redaction happens before persistence.
10. No live test workflow writes retrieved data into the repository. Artifacts are the default. Publication/import remains a separate explicit action.

## 8. ENTSO-E mapping

The existing entsoe_proxy_smoke_test.py already provides raw body/header files, request timestamps, HTTP status, byte count, SHA-256, JSON parse state, validation checks and limitations.

The first adapter update should add only the missing common metadata and map existing checks:

- status_http_json, status_identity;
- a11_directions (FI→SE1 and SE1→FI separately);
- a75_generation_by_type (each returned series separately).

The report must continue to state that A11 is physical flow, not commercial scheduled exchange. It must preserve the carry-forward limitation: original ENTSO-E Point positions/count are not available in the current proxy JSON response, so observed vs carried-forward values cannot be independently validated by this client.

An HTTP/JSON check establishes only that an HTTP response was received and parsed. It does not establish source success. Route-specific adapter logic must inspect known inner error fields and classify them only when their semantics are documented. Unknown error-shaped payloads must be reported as indeterminate/partial, not guessed to be a source or Worker fault.

## 9. Acceptance criteria

The contract is ready for implementation when:

- a synthetic test report and a live test report use the same top-level structure;
- raw response bytes remain byte-identical and are hash-verifiable;
- transport, Worker and source failures are distinguishable;
- each validation check has an explicit status and evidence reference;
- skipped/indeterminate checks cannot produce live_pass;
- secrets are absent from report, manifest and logs;
- route-specific validation and source rate limits remain in their adapters;
- no repository write or automatic publication is performed.

**Current status (2026-12-03):** contract and schema refined; shared source-neutral report helpers and an ENTSO-E-specific report adapter added. The existing smoke test now writes the common report to report.json and retains its former detailed diagnostics as report-detail.json. Synthetic unit tests cover report-state logic, ENTSO-E inner errors and evidence mapping. The tests have been committed but have not yet been executed. No Actions workflow or Worker proxy has been modified.
