import { readFile, writeFile, rename } from "node:fs/promises";
import { pathToFileURL } from "node:url";

const HOUR_MS = 60 * 60 * 1000;
const ALLOWED_DATASETS = new Set([33, 34, 327, 328, 332, 342, 375, 376]);
const DEFAULT_DELAY_MS = 5000;
const MIN_DELAY_MS = 2000;

function parseInstant(value, name) {
  if (typeof value !== "string" ||
      !/^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}(?:\\.\\d+)?Z$/.test(value) ||
      !Number.isFinite(Date.parse(value))) {
    throw new Error(name + " must be a valid UTC ISO-8601 timestamp ending in Z");
  }
  return Date.parse(value);
}

function normalizeDatasetIds(plan) {
  const ids = Array.isArray(plan.datasetIds) ? plan.datasetIds : [plan.datasetId];
  if (!ids.length || ids.some((id) => !Number.isInteger(id) || !ALLOWED_DATASETS.has(id))) {
    throw new Error("datasetIds must contain one or more allowlisted Fingrid dataset IDs");
  }
  if (new Set(ids).size !== ids.length) throw new Error("datasetIds must not contain duplicates");
  return ids;
}

export function makeSlices({ datasetId, start, end, chunkHours = 24 }) {
  if (!Number.isInteger(datasetId) || !ALLOWED_DATASETS.has(datasetId)) {
    throw new Error("datasetId must be an allowlisted Fingrid dataset ID");
  }
  const from = parseInstant(start, "start");
  const until = parseInstant(end, "end");
  if (from >= until) throw new Error("start must be earlier than end");
  if (!Number.isInteger(chunkHours) || chunkHours < 1 || chunkHours > 24) {
    throw new Error("chunkHours must be an integer from 1 to 24");
  }
  const slices = [];
  for (let cursor = from, index = 0; cursor < until; index++) {
    const next = Math.min(cursor + chunkHours * HOUR_MS, until);
    const sliceStart = new Date(cursor).toISOString();
    const sliceEnd = new Date(next).toISOString();
    slices.push({
      slice_id: `ds${datasetId}-${sliceStart.replace(/[-:.]/g, "")}-${sliceEnd.replace(/[-:.]/g, "")}`,
      dataset_id: datasetId,
      start: sliceStart,
      end: sliceEnd,
      status: "pending",
    });
    cursor = next;
  }
  return slices;
}

export function makeBatchSlices({ datasetIds, start, end, chunkHours = 24 }) {
  const ids = normalizeDatasetIds({ datasetIds });
  return ids.flatMap((datasetId) => makeSlices({ datasetId, start, end, chunkHours }));
}

function freshManifest(plan, slices) {
  const { ingestToken, ...safePlan } = plan;
  return {
    manifest_schema_version: "0.2",
    plan: safePlan,
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString(),
    acquisition_status: "in_progress",
    slices,
    notes: [
      "Requests are sequential and paced; default client delay is five seconds between calls, above the provider's documented two-second minimum.",
      "stored_pending_validation means the Worker archived a raw response; it does not mean native-resolution completeness has been established.",
      "Each retry/re-fetch creates a new Worker acquisition vintage. This client never overwrites raw R2 objects.",
    ],
  };
}

export async function runPlan({
  plan, manifest, fetchImpl = fetch, saveManifest = async () => {},
  sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms)),
}) {
  const datasetIds = normalizeDatasetIds(plan);
  const delayMs = plan.delayMs ?? DEFAULT_DELAY_MS;
  if (!Number.isInteger(delayMs) || delayMs < MIN_DELAY_MS || delayMs > 60000) {
    throw new Error(`delayMs must be an integer from ${MIN_DELAY_MS} to 60000`);
  }
  const planned = datasetIds.length > 1 || Array.isArray(plan.datasetIds)
    ? makeBatchSlices({ datasetIds, start: plan.start, end: plan.end, chunkHours: plan.chunkHours ?? 24 })
    : makeSlices({ datasetId: datasetIds[0], start: plan.start, end: plan.end, chunkHours: plan.chunkHours ?? 24 });
  let state = manifest || freshManifest({ ...plan, datasetIds, delayMs }, planned);
  const samePlan = JSON.stringify(state.plan.datasetIds || [state.plan.datasetId]) === JSON.stringify(datasetIds) &&
    state.plan.start === plan.start &&
    state.plan.end === plan.end &&
    (state.plan.chunkHours ?? 24) === (plan.chunkHours ?? 24) &&
    (state.plan.delayMs ?? DEFAULT_DELAY_MS) === delayMs;
  if (!samePlan) throw new Error("Existing manifest plan does not match requested plan");

  const byId = new Map((state.slices || []).map((s) => [s.slice_id, s]));
  state.slices = planned.map((slice) => byId.get(slice.slice_id) || slice);
  state.updated_at = new Date().toISOString();
  await saveManifest(state);

  let requestsMade = 0;
  for (const slice of state.slices) {
    if (slice.status === "stored_pending_validation") continue;
    if (requestsMade > 0) await sleep(delayMs);
    slice.status = "requesting";
    slice.last_error = null;
    state.updated_at = new Date().toISOString();
    await saveManifest(state);
    try {
      const response = await fetchImpl(plan.workerUrl.replace(/\\/$/, "") + "/v1/acquisitions", {
        method: "POST",
        headers: {
          "content-type": "application/json",
          authorization: "Bearer " + plan.ingestToken,
        },
        body: JSON.stringify({
          dataset_id: slice.dataset_id,
          start: slice.start,
          end: slice.end,
          purpose: plan.purpose,
          page_size: plan.pageSize,
        }),
      });
      requestsMade++;
      const payload = await response.json();
      if (!response.ok) throw new Error(`Worker HTTP ${response.status}: ${payload.error || "unknown_error"}`);
      if (payload.result_status !== "stored" ||
          !payload.acquisition_id ||
          !payload.r2_object_key ||
          !/^[a-f0-9]{64}$/.test(payload.raw_body_sha256 || "")) {
        throw new Error("Worker response is not a valid stored-acquisition receipt");
      }
      slice.status = "stored_pending_validation";
      slice.receipt = payload;
      slice.stored_at = new Date().toISOString();
    } catch (error) {
      requestsMade++;
      slice.status = "failed";
      slice.last_error = String(error?.message || error);
      state.acquisition_status = "incomplete";
      state.updated_at = new Date().toISOString();
      await saveManifest(state);
      return state;
    }
    state.updated_at = new Date().toISOString();
    await saveManifest(state);
  }
  state.acquisition_status = state.slices.every((s) => s.status === "stored_pending_validation")
    ? "all_raw_responses_stored_pending_validation"
    : "incomplete";
  state.updated_at = new Date().toISOString();
  await saveManifest(state);
  return state;
}

async function main() {
  const args = Object.fromEntries(process.argv.slice(2).map((arg) => {
    const match = arg.match(/^--([^=]+)=(.*)$/);
    if (!match) throw new Error("Arguments must use --name=value");
    return [match[1], match[2]];
  }));
  const token = process.env.INGEST_TOKEN;
  if (!token) throw new Error("Set INGEST_TOKEN in the local environment; never put it in the manifest or repository");
  const required = ["start", "end", "worker", "manifest", "purpose"];
  for (const key of required) if (!args[key]) throw new Error("Missing --" + key);
  if (!args.dataset && !args.datasets) throw new Error("Provide --dataset=ID or --datasets=ID,ID,...");
  const datasetIds = args.datasets
    ? args.datasets.split(",").map((x) => Number(x.trim()))
    : [Number(args.dataset)];
  const plan = {
    datasetIds,
    start: args.start,
    end: args.end,
    chunkHours: Number(args["chunk-hours"] || 24),
    delayMs: Number(args["delay-ms"] || DEFAULT_DELAY_MS),
    workerUrl: args.worker,
    ingestToken: token,
    manifestPath: args.manifest,
    purpose: args.purpose,
    pageSize: args["page-size"] ? Number(args["page-size"]) : undefined,
  };
  const existing = await readFile(plan.manifestPath, "utf8").then(JSON.parse).catch((e) => {
    if (e.code === "ENOENT") return null;
    throw e;
  });
  const saveManifest = async (value) => {
    const temp = plan.manifestPath + ".tmp";
    await writeFile(temp, JSON.stringify(value, null, 2) + "\\n", { mode: 0o600 });
    await rename(temp, plan.manifestPath);
  };
  const result = await runPlan({ plan, manifest: existing, saveManifest });
  console.log(JSON.stringify({
    acquisition_status: result.acquisition_status,
    stored_slices: result.slices.filter((s) => s.status === "stored_pending_validation").length,
    total_slices: result.slices.length,
    datasets: [...new Set(result.slices.map((s) => s.dataset_id))],
    delay_ms_between_requests: plan.delayMs,
    manifest: plan.manifestPath,
  }, null, 2));
  if (result.acquisition_status !== "all_raw_responses_stored_pending_validation") process.exitCode = 2;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  main().catch((error) => { console.error(error.message); process.exitCode = 1; });
}
