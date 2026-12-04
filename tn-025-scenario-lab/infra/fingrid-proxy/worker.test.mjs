import test from "node:test";
import assert from "node:assert/strict";
import worker from "./worker.mjs";

function harness(upstreamResponses = []) {
  const objects = new Map();
  const calls = [];
  const bucket = { async put(key, value) {
    objects.set(key, value instanceof Uint8Array ? new Uint8Array(value) : String(value));
  }};
  const limiter = { idFromName: (name) => name, get: () => ({ fetch: async () => new Response("ok") }) };
  let n = 0;
  globalThis.fetch = async (url, init) => {
    calls.push({ url: String(url), init });
    const item = upstreamResponses[Math.min(n++, upstreamResponses.length - 1)];
    if (item instanceof Error) throw item;
    return item || new Response('{"data":[]}', { status: 200, headers: { "content-type": "application/json" } });
  };
  const env = {
    INGEST_TOKEN: "test-ingest-token",
    FINGRID_API_KEY: "test-fingrid-key",
    RAW_BUCKET: bucket,
    RATE_LIMITER: limiter,
    WORKER_VERSION: "test",
  };
  return { env, objects, calls };
}
function request(body, token = "test-ingest-token") {
  return new Request("https://worker.test/v1/acquisitions", {
    method: "POST",
    headers: { "content-type": "application/json", authorization: `Bearer ${token}` },
    body: JSON.stringify(body),
  });
}
const valid = { dataset_id: 34, start: "2024-01-01T00:00:00Z", end: "2024-01-02T00:00:00Z", purpose: "test-run" };

test("rejects missing caller token before upstream access", async () => {
  const h = harness();
  const response = await worker.fetch(request(valid, "wrong"), h.env);
  assert.equal(response.status, 401);
  assert.equal(h.calls.length, 0);
});

test("rejects non-allowlisted dataset", async () => {
  const h = harness();
  const response = await worker.fetch(request({ ...valid, dataset_id: 999 }), h.env);
  assert.equal(response.status, 403);
  assert.equal(h.calls.length, 0);
});

test("rejects timestamps without explicit timezone", async () => {
  const h = harness();
  const response = await worker.fetch(request({ ...valid, start: "2024-01-01T00:00:00" }), h.env);
  assert.equal(response.status, 400);
});

test("stores byte-identical upstream response and exact-byte SHA-256 receipt", async () => {
  const raw = new TextEncoder().encode('{ "data" : [ {"startTime":"2024-01-01T00:00:00Z","value":12} ] }');
  const h = harness([new Response(raw, { status: 200, headers: { "content-type": "application/json" } })]);
  const response = await worker.fetch(request(valid), h.env);
  assert.equal(response.status, 201);
  const receipt = await response.json();
  const stored = h.objects.get(receipt.r2_object_key);
  assert.deepEqual(stored, raw);
  const digest = await crypto.subtle.digest("SHA-256", raw);
  const expected = [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, "0")).join("");
  assert.equal(receipt.raw_body_sha256, expected);
  assert.equal(receipt.result_status, "stored");
  assert.ok(h.objects.has(receipt.r2_object_key.replace("response.bin", "receipt.json")));
  assert.match(h.calls[0].init.headers["x-api-key"], /test-fingrid-key/);
});

test("retries 429 and 5xx within a bounded attempt count", async () => {
  const h = harness([
    new Response("busy", { status: 429, headers: { "retry-after": "0" } }),
    new Response("down", { status: 503 }),
    new Response('{"data":[]}', { status: 200, headers: { "content-type": "application/json" } }),
  ]);
  const response = await worker.fetch(request(valid), h.env);
  assert.equal(response.status, 201);
  assert.equal(h.calls.length, 3);
});

test("does not turn exhausted upstream errors into empty successful data", async () => {
  const h = harness(Array.from({ length: 4 }, () => new Response("down", { status: 503 })));
  const response = await worker.fetch(request(valid), h.env);
  assert.equal(response.status, 502);
  assert.equal(h.objects.size, 0);
});

test("fails closed when global rate limiter is not configured", async () => {
  const h = harness();
  delete h.env.RATE_LIMITER;
  const response = await worker.fetch(request(valid), h.env);
  assert.equal(response.status, 503);
  assert.equal(h.calls.length, 0);
});
