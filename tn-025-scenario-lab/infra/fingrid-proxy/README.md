# Fingrid acquisition Worker prototype

This folder contains a first implementation prototype and deterministic contract tests.

## Local tests

Requires Node.js 20+ (built-in test runner; no third-party packages):

```sh
node --test worker.test.mjs
```

## Cloudflare resources

1. Create a private R2 bucket named `aci-fingrid-raw` (or change `wrangler.toml`).
2. Deploy the Durable Object migration for `FingridRateLimiter`.
3. Configure secrets:
   - `wrangler secret put FINGRID_API_KEY`
   - `wrangler secret put INGEST_TOKEN`
4. Deploy to a staging Worker first.
5. Keep `workers_dev` disabled until a deliberate staging route is configured.

The Durable Object serializes requests for one Fingrid API key and enforces a minimum two-second interval across Worker isolates. Retries pass through the same limiter.

## Prototype limitations — do not deploy to production yet

- Dataset catalogue metadata is not yet fetched or embedded in receipts. The receipt currently records dataset ID and request identity only. Catalogue validation and a pinned metadata snapshot are required before the live acquisition gate.
- The API response envelope and pagination behavior must be confirmed against the registered Fingrid API account and each dataset.
- The prototype stores successful raw response bytes and a receipt sidecar; malformed JSON currently fails without a quarantine object.
- The rate limiter is global per named Durable Object, but no multi-account key routing exists.
- R2 retention, backup, lifecycle and restore policy are not configured here.
- The contract tests are mocked. They are not evidence of live Fingrid access or Cloudflare deployment.
- No credentials are needed or accepted in repository files.

Do not connect this prototype to the WEM instrument or replace the legacy proxy until deployment gates in `TECHNICAL-SPEC-v0.1.md` are met.

## Resumable UTC-sliced acquisition client

`acquisition-client.mjs` calls the new Worker once per bounded UTC slice and writes a local, resumable JSON manifest after each slice. It never writes credentials to the manifest. A stored slice is marked `stored_pending_validation`, **not complete**: the raw response still needs native-resolution validation and any provider pagination/truncation semantics must first be verified.

Example (run locally with Node.js 20+; set `INGEST_TOKEN` in the shell environment):

```sh
node acquisition-client.mjs \
  --dataset=34 \
  --start=2024-01-01T00:00:00Z \
  --end=2024-01-02T00:00:00Z \
  --chunk-hours=24 \
  --worker=https://YOUR-STAGING-WORKER \
  --manifest=ds34-2024-01-01.json \
  --purpose=TN025-stage-A-probe
```

The client stops on the first failed slice. Re-running with the same plan and manifest resumes failed/pending slices and does not refetch slices already marked `stored_pending_validation`. Re-fetching a slice deliberately requires a new manifest or an explicit future re-acquisition workflow; the Worker always creates a new raw acquisition vintage.

The client does not yet download R2 objects or parse Fingrid's response envelope. It cannot certify native-resolution coverage or detect an upstream page cap by itself. Do not use its summary as a completeness assertion.

The client accepts either `--dataset=ID` or `--datasets=ID,ID,...`. A multi-dataset plan is still executed as individual Worker requests, strictly sequentially, with a default five-second client-side pause between requests. The delay cannot be lowered below the provider's documented two-second minimum. The Worker Durable Object also enforces a global two-second minimum, so parallel clients sharing this Worker cannot bypass that limiter.

The batch manifest checkpoints each dataset/window separately. A failure stops the run; rerunning the same command resumes only pending/failed slices and retains prior receipts. This is intentionally conservative: it favors recoverability over throughput. A successful batch means raw responses were stored, not that every native interval was present or that Fingrid pagination was fully retrieved.

## Multi-dataset batch example

A single local command can orchestrate several datasets. The Worker still receives one dataset/window per request; requests are not parallelized.

```sh
node acquisition-client.mjs \
  --datasets=33,34,327,328,332 \
  --start=2024-01-01T00:00:00Z \
  --end=2024-01-02T00:00:00Z \
  --chunk-hours=24 \
  --delay-ms=5000 \
  --worker=https://YOUR-STAGING-WORKER \
  --manifest=mfrr-2024-01-01.json \
  --purpose=TN025-stage-A-multi-series-probe
```

The client defaults to a five-second pause between requests and rejects a configured delay below two seconds. For the one-minute dataset 342, start with a separate run using shorter slices, e.g. `--datasets=342 --chunk-hours=6`. A stored receipt is still pending validation; it does not prove complete coverage or rule out provider pagination.
