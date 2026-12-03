# TN-025 learning platform — Actions and test inventory

**Audit date:** 2026-12-03  
**Branch:** `learning-platform/tn025-s1-foundation`  
**Scope:** existing GitHub Actions workflows and test/collection scripts relevant to TN-025 proxy reuse and public-data learning. This is an inventory, not a runner implementation.

## 1. Executive finding

The repository already has three distinct kinds of automation. They should not be collapsed into one workflow:

1. **Code/contract tests:** mocked Worker tests and Python unit/validation tests.
2. **Public-data acquisition:** manually dispatched FMI and ERA5 retrievals, with provenance/validation and retained artifacts.
3. **Model/experiment replay:** S1 manifest-driven simulations and reproducible result artifacts.

The common layer worth adding is therefore narrow: a shared proxy-test reporting contract and, later, small reusable test orchestration for proxy smoke checks. Source-specific acquisition, rate limits, schemas, and parser logic remain with their current adapters.

No workflow was edited or run during this audit. No live proxy availability is asserted.

## 2. Workflow inventory

| Workflow | Trigger | What it actually does | Evidence/output | Classification |
|---|---|---|---|---|
| `.github/workflows/fingrid-proxy-tests.yml` | push to branch paths; PR paths | Node 22 `node --test *.test.mjs` in `infra/fingrid-proxy` | Mocked Worker and acquisition-client tests; no live Worker call | Synthetic contract tests |
| `.github/workflows/tn025-testit.yml` | manual; PR paths; push to main paths | Python unittest discovery in `malli`; `tieto/tests`; data validator; two S1 annual manifest replays | Test summary plus two uploaded JSON replay results | Unit/validation + model regression |
| `.github/workflows/tieto-fmi-testit.yml` | PR/push on FMI script/tests/workflows | FMI parser/acquisition unit tests | Test log only | Synthetic tests |
| `.github/workflows/tieto-fmi-savilahti.yml` | manual with date/id inputs | Runs synthetic FMI tests, then directly retrieves FMI WFS in sequential slices; validates candidate; uploads logs, data and diagnostics | Artifact retained 30 days; no automatic repository push | Live public-data acquisition |
| `.github/workflows/tieto-lampotila.yml` | manual with date/id/coverage inputs | Runs data tests, retrieves ERA5 hourly series through existing NVE proxy, validates candidate and uploads output | Artifact retained 30 days; no automatic repository push | Live public-data acquisition through existing proxy |
| `.github/workflows/tn025-fmi-savilahti-import.yml` | manual with restricted target branch/archive path | Validates a four-file ZIP, checks 8,784 derived hours / 8,776 raw observations and manifest SHA, copies files and commits/pushes to the allowed branch | Repository mutation on `fmi-savilahti-interpolointi` | Controlled data import; not a proxy test |
| `.github/workflows/gt002-audit.yml` | push/manual | Runs GT-002 cohort audit and commits output | `gt002/audit/` committed | Separate project workflow |
| `.github/workflows/gt002-build.yml` | push/manual | Builds GT-002 cohort, commits TSV output, uploads artifact | Repository write + artifact | Separate project workflow |
| `.github/workflows/uljas.yml` | manual | Runs Uljas border-traffic retrieval and commits JSON output | Repository write | Separate SM-024 data workflow |

### Workflow-level observations

- The FMI synthetic test is intentionally run both as a dedicated PR/push workflow and before the manual live acquisition. That is useful separation, not a reason to merge the two jobs.
- `tn025-testit.yml` runs broad `tieto/tests` discovery, so the dedicated FMI test workflow overlaps on the FMI test file. The dedicated workflow provides a faster, narrow PR gate; the broad workflow provides cross-module validation.
- FMI and ERA5 acquisition workflows use `contents: read` and artifacts rather than silently committing retrieved data. The separate FMI import workflow has `contents: write` and performs an explicit, branch-restricted commit/push.
- GT-002 and Uljas workflows have repository-write side effects and are outside the TN-025 proxy-test harness scope.
- No secret is referenced in the inspected TN-025 proxy smoke script or the FMI/ERA5 collection workflows. The separate Fingrid acquisition Worker tests use mocked test credentials; do not confuse those with the production Worker’s ingest/API credentials.
- `workflow_dispatch` is used for deliberate data collection. GitHub documents that manual dispatch needs the workflow on the default branch to expose the UI button; branch/ref dispatch is supported through API/CLI after the workflow has run. This matters when deciding how a new workflow is exposed. See [GitHub workflow events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows).

## 3. Existing test and acquisition assets

### Fingrid acquisition Worker

Directory: `tn-025-scenario-lab/infra/fingrid-proxy/`

- `worker.test.mjs`: 7 mocked Worker tests. Covers caller-token rejection before upstream access, dataset allowlist, timezone validation, byte-identical raw storage and SHA-256 receipt, bounded 429/5xx retry, no false empty-success on exhausted errors, and fail-closed behavior when the global rate limiter is missing.
- `acquisition-client.test.mjs`: 6 mocked client tests. Covers UTC half-open slices, max chunk size, multi-dataset plan order/allowlist, sequential five-second pacing, no token in manifest, stop/resume behavior, and plan identity on resume.
- These tests are valuable patterns for synthetic contract testing, but they test a different Worker contract from the public read proxies in the TN-025 registry. Do not copy their ingest-token/R2-specific assertions into read-proxy adapters.

### FMI

- `tieto/tests/test_fmi_savilahti.py` tests parser behavior, station identity, hour-end to hour-start mapping, NaN/gaps, duplicate rejection, partial-data preservation, query construction, and candidate-validator compatibility using mocked responses.
- `tieto/tools/fmi_savilahti.py` is a direct FMI WFS acquisition adapter, not one of the registered Cloudflare Workers. It fetches sequential seven-day slices, preserves request attempt metadata, and only publishes the full-year CSV/manifest when coverage is complete.
- The manual workflow preserves incomplete diagnostics and fails the acquisition gate if the collection did not succeed. Keep this as an acquisition pipeline rather than turning it into a generic proxy test.

### ERA5 / NVE

- `tieto/tools/era5_tuntisarja.py` is called by `tieto-lampotila.yml`; workflow comments identify the existing `aci-nve-proxy` `/era5/hourly` route.
- The workflow has a synthetic test/validation stage followed by a manual retrieval stage and artifact packaging.
- This is already a useful example of reusing an existing proxy and retaining a candidate dataset without auto-publishing it.

### ENTSO-E

- `tn-025-scenario-lab/learning-platform/tools/entsoe_proxy_smoke_test.py` is a standalone smoke-test script; no Actions workflow currently invokes it.
- It checks `/status`, A11 cross-border physical flow in both directions, and A75 generation-by-type; saves raw response bodies/headers, manifest metadata and SHA-256, and a JSON report.
- It explicitly distinguishes A11 physical flow from commercial scheduled exchange and records that the proxy’s carry-forward flattening prevents the client from distinguishing original observations from carried-forward values.
- This is the closest existing pattern for a public read-proxy smoke test with raw evidence. Preserve its route-specific validation; extract only common report/provenance mechanics if needed.

### TN-025 model and data validation

- `tn025-testit.yml` is the current broad regression gate: model unit tests, data tests, `validoi_tieto.py`, and two S1 annual manifest replays.
- It uploads the two replay JSONs, while the unittest log is added to the Actions summary.
- `malli/runner/CONTRACT.md` is a model runner contract, not a proxy test runner. It explicitly labels the v0.3 extension as not yet implemented/validated. Do not treat it as an implementation of the proxy harness.

## 4. Minimal reuse architecture

Recommended separation:

1. **Registry:** retain `PROXY-TEST-REGISTRY-v0.2.json` as the inventory of existing services/routes and evidence status.
2. **Shared proxy test contract:** define common report fields only: proxy/route ID, test mode (synthetic/live), request parameters, retrieval time, HTTP status, inner-source error state, raw-body hash, schema/time coverage checks, and explicit limitations.
3. **Source-specific adapters:** each adapter owns its route parameters, units, expected schema, time resolution, source-specific error semantics, pacing, and retry policy.
4. **Existing workflow reuse:** use the Fingrid mocked test workflow as a CI pattern; use ENTSO-E smoke test as the initial live read-proxy report pattern; retain FMI and ERA5 as their own acquisition workflows.
5. **Artifact handling:** upload raw response + manifest + report for live proxy checks. Do not commit live data automatically from the generic test workflow. Any later import/publish action remains a separate explicit workflow with narrow write permissions.

Do not create a generic proxy gateway, a new collection service, or a replacement for existing source adapters. The harness should coordinate tests and standardize evidence, not own the data semantics.

## 5. Gaps and next checks

- ENTSO-E smoke test is not wired into Actions.
- Fingrid Worker tests cover the ingest Worker, not the legacy Fingrid read proxy or all 12 registry proxies.
- No single shared live-test runner/report implementation has been demonstrated across multiple read proxies.
- Registry route evidence and live-test evidence must remain separate; a successful mocked test does not establish current upstream availability.
- Before enabling scheduled/live tests, set source-specific request budgets and stop conditions (especially for services that return 403/429 or require serial pacing).
- Resolve the Fingrid read-proxy source/repository uncertainty in registry v0.2 before writing its adapter.
- The existing ENTSO-E proxy’s carry-forward behavior remains a data-provenance limitation; a client-side harness cannot reconstruct source Point positions lost by the Worker.

## 6. Audit conclusion

There is enough existing infrastructure to avoid starting from zero. The first implementation should be small: connect the existing ENTSO-E smoke script to an optional manual Actions workflow and make its report conform to the shared contract. Only after that is verified should a second read-proxy adapter be added, chosen from the registry according to source-code certainty and low request risk.

**Audit status:** workflow files and selected test assets inspected; no workflow execution, live endpoint test, or repository mutation performed by the workflows during this audit.
