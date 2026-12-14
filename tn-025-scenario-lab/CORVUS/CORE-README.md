# CORVUS Core v0.1
Python standard library only. Persistent identity and append-only observation ingestion, point-in-time retrieval, native change/conflict/staleness detection and missing-observation tasks.
Run from this directory:
```sh
python -m unittest -v test_core
python core.py --db /tmp/corvus.sqlite --as-of 2026-12-05T12:00:00Z --target Kuopio heat
```
Optional --ingest accepts JSONL using entity, metric, source, unit, kind, value, valid_at, known_at, retrieved_at, optional expires_at. Keep database outside Git. No network, external LLM, autonomous scheduling or plant control yet. Exact value comparison is a candidate signal, not a verified discrepancy. Missing expiry means unknown expiry, not guaranteed freshness. Fixtures are synthetic. Existing mission logs are not automatically promoted to observations.
