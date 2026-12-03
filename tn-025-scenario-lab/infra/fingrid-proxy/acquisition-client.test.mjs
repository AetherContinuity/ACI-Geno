import test from "node:test";
import assert from "node:assert/strict";
import { makeSlices, runPlan } from "./acquisition-client.mjs";

const plan = {
  datasetId: 34,
  start: "2024-01-01T00:00:00Z",
  end: "2024-01-04T00:00:00Z",
  chunkHours: 24,
  workerUrl: "https://worker.example",
  ingestToken: "test-token",
  purpose: "test",
};

function receipt(i) {
  return {
    result_status: "stored",
    acquisition_id: "acq-" + i,
    r2_object_key: "raw/" + i,
    raw_body_sha256: "a".repeat(64),
  };
}

test("creates contiguous non-overlapping UTC half-open daily slices", () => {
  const slices = makeSlices(plan);
  assert.equal(slices.length, 3);
  assert.equal(slices[0].start, "2024-01-01T00:00:00.000Z");
  assert.equal(slices[0].end, slices[1].start);
  assert.equal(slices[1].end, slices[2].start);
  assert.equal(slices[2].end, "2024-01-04T00:00:00.000Z");
});

test("rejects local timestamps and chunk sizes over one day", () => {
  assert.throws(() => makeSlices({ ...plan, start: "2024-01-01T00:00:00+02:00" }), /UTC/);
  assert.throws(() => makeSlices({ ...plan, chunkHours: 25 }), /chunkHours/);
});

test("stores each slice receipt and explicitly leaves completeness pending", async () => {
  const calls = [];
  const saved = [];
  const result = await runPlan({
    plan,
    fetchImpl: async (url, init) => {
      calls.push({ url, init, body: JSON.parse(init.body) });
      return new Response(JSON.stringify(receipt(calls.length)), { status: 201 });
    },
    saveManifest: async (m) => saved.push(structuredClone(m)),
  });
  assert.equal(calls.length, 3);
  assert.equal(result.acquisition_status, "all_raw_responses_stored_pending_validation");
  assert.ok(result.slices.every((s) => s.status === "stored_pending_validation"));
  assert.match(JSON.stringify(result), /does not mean native-resolution completeness/);
  assert.equal(JSON.stringify(result).includes("test-token"), false, "manifest must never persist the ingest token");
  assert.equal(calls[0].body.start, "2024-01-01T00:00:00.000Z");
  assert.equal(calls[0].body.end, "2024-01-02T00:00:00.000Z");
  assert.ok(saved.length >= 7);
});

test("stops at failed slice and resumes without re-fetching already stored slices", async () => {
  let n = 0;
  let state;
  const first = await runPlan({
    plan,
    fetchImpl: async () => {
      n++;
      if (n === 2) return new Response(JSON.stringify({ error: "upstream_timeout" }), { status: 504 });
      return new Response(JSON.stringify(receipt(n)), { status: 201 });
    },
    saveManifest: async (m) => { state = structuredClone(m); },
  });
  assert.equal(first.acquisition_status, "incomplete");
  assert.equal(n, 2);
  assert.equal(first.slices[0].status, "stored_pending_validation");
  assert.equal(first.slices[1].status, "failed");

  const second = await runPlan({
    plan,
    manifest: state,
    fetchImpl: async () => {
      n++;
      return new Response(JSON.stringify(receipt(n)), { status: 201 });
    },
  });
  assert.equal(n, 4);
  assert.equal(second.acquisition_status, "all_raw_responses_stored_pending_validation");
  assert.equal(second.slices[0].receipt.acquisition_id, "acq-1");
});

test("refuses to resume a manifest for a different plan", async () => {
  const result = await runPlan({ plan, fetchImpl: async () => new Response(JSON.stringify(receipt(1)), { status: 201 }) });
  await assert.rejects(() => runPlan({
    plan: { ...plan, end: "2024-01-05T00:00:00Z" },
    manifest: result,
  }), /does not match/);
});
