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
