# Fingrid v2 candidate acquisition channel
Status: proposed, not deployed or independently code-reviewed.
Source: user-relayed agent draft (12 files reported), 2026-12-04.
DO executes upstream itself; proposed 2000 ms after completion, queue 25,
deadline 25 s, upstream timeout 10 s, cache 60 s.
Do not enable CORVUS live acquisition yet. v1 and Haka remain unchanged.
Acceptance tests: actual body completion, restart/eviction and durable cooldown,
crash during upstream request, cancellation, deadline recheck after sleep,
timeout, Retry-After seconds/date, bounded response size, cross-colo duplicate
requests, local vs upstream 429, HTTP 200 semantic errors.
Persist conservative in-flight recovery marker before fetch; test failure of
storage writes and recovery. No claim of global dedup from local cache.
Preserve request scope, source status, retrieval time, raw SHA256, units,
coverage and revisions. Distinguish stale evidence from missing evidence.
Queue sizing requires concurrency and latency distribution, not hourly average.
Existing proxy guide reports 400-row cap; size 2000 not verified.
Preserve draft in durable repository before temporary repo expires; no clone
URL supplied in relayed text. Do not deploy or change credentials.
