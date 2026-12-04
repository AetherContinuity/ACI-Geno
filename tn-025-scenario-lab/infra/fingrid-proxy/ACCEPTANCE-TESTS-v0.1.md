# Fingrid proxy acceptance test matrix v0.1

**Status:** test specification; tests are not yet implemented or executed.

| ID | Test | Expected result | Failure condition |
|---|---|---|---|
| P01 | Allowlisted dataset, valid bounded UTC range | 2xx receipt; raw object stored | No receipt/object or altered body |
| P02 | SHA-256 verification | Receipt hash equals independently computed hash of stored bytes | Hash mismatch |
| P03 | Byte preservation | Stored bytes exactly equal upstream response bytes | Parse/reserialize or other mutation |
| P04 | Unknown dataset ID | 403 | Upstream request is made |
| P05 | Caller token absent/invalid | 401 | Upstream request is made |
| P06 | Arbitrary URL/host parameter | 400; parameter not accepted | Proxy can reach arbitrary host |
| P07 | Missing timezone / invalid range | 400 | Ambiguous interval accepted |
| P08 | Period exceeds 31 days | 400 | Unbounded request accepted |
| P09 | Upstream 429 | Retry-After respected; bounded retry | Busy-loop or premature success |
| P10 | Upstream transient 5xx | Bounded retry, then explicit 502 | Empty 200 response |
| P11 | Upstream timeout | 504; no success receipt | Timeout represented as empty data |
| P12 | R2 write failure | 503; no success receipt | Receipt says stored |
| P13 | Valid empty response | Explicit empty acquisition with raw hash | Confused with upstream failure |
| P14 | Malformed JSON | Explicit parse error; raw bytes quarantined where possible | Malformed body silently accepted |
| P15 | Repeat same request | New acquisition ID/vintage; prior object unchanged | Existing object overwritten |
| P16 | Secret scan | No credentials in code, logs, receipts, response | Any secret exposure |
| P17 | Timestamp/sign preservation | Exact source values retained | Timezone conversion/sign change |
| P18 | Native-resolution completeness | Importer checks expected points at dataset interval | Hour-bucket count used for all series |
| P19 | Missing/duplicate/out-of-range points | Reported, not silently repaired | Gaps interpolated or duplicates discarded |
| P20 | Catalogue metadata changes | New metadata snapshot; old receipt immutable | Historical receipt rewritten |
| P21 | CORS | Only configured origins accepted | Wildcard or unapproved origin |
| P22 | Rate and size limits | Configured limits enforced | Resource exhaustion possible |

## Test fixture requirements

- Mock upstream responses for hourly, 15-minute and 1-minute datasets.
- Fixtures include: normal response, empty data, null values, duplicate timestamps, missing timestamps, out-of-range timestamps, malformed JSON, 429 with Retry-After, 500, timeout, oversized body.
- Mock R2 supports successful writes, duplicate-key attempts and storage failures.
- Tests independently compute SHA-256 from byte arrays, not from parsed/re-serialized JSON.
- Tests verify the absence of credentials in every externally visible artifact and captured log line.

## Test status vocabulary

- `not_run`: test has not been executed.
- `pass`: automated test completed and passed.
- `fail`: automated test completed and failed.
- `blocked`: required environment or credential unavailable.

A specification or test fixture is not evidence that a test passed.
