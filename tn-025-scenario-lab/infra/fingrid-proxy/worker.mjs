const ALLOWED_DATASETS = new Set([33, 34, 106, 244, 327, 328, 329, 330, 332, 342, 375, 376]);
const MAX_WINDOW_MS = 31 * 24 * 60 * 60 * 1000;
const MAX_BODY_BYTES = 20 * 1024 * 1024;
const UPSTREAM_BASE = "https://data.fingrid.fi/api";

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });
}

function validIso(value) {
  return typeof value === "string" &&
    /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$/.test(value) &&
    Number.isFinite(Date.parse(value));
}

function safeEqual(a, b) {
  if (typeof a !== "string" || typeof b !== "string" || a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

async function sha256Hex(bytes) {
  const digest = await crypto.subtle.digest("SHA-256", bytes);
  return [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

function corsHeaders(request, env) {
  const origin = request.headers.get("Origin");
  const allowed = (env.ALLOWED_ORIGINS || "").split(",").map((x) => x.trim()).filter(Boolean);
  if (!origin || !allowed.includes(origin)) return {};
  return { "access-control-allow-origin": origin, "vary": "Origin" };
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const cors = corsHeaders(request, env);
    if (request.method === "OPTIONS") {
      if (!cors["access-control-allow-origin"]) return new Response(null, { status: 403 });
      return new Response(null, { status: 204, headers: {
        ...cors, "access-control-allow-methods": "POST, OPTIONS",
        "access-control-allow-headers": "Authorization, Content-Type",
      }});
    }
    if (url.pathname === "/health" && request.method === "GET") {
      return json({ status: "ok", service: "aci-fingrid-acquisition", version: env.WORKER_VERSION || "unversioned" });
    }
    if (url.pathname !== "/v1/acquisitions" || request.method !== "POST") {
      return json({ error: "not_found" }, 404);
    }
    if (!env.INGEST_TOKEN || !safeEqual(request.headers.get("Authorization") || "", `Bearer ${env.INGEST_TOKEN}`)) {
      return json({ error: "unauthorized" }, 401);
    }
    if (!env.FINGRID_API_KEY || !env.RAW_BUCKET) return json({ error: "service_not_configured" }, 503);

    let input;
    try { input = await request.json(); } catch { return json({ error: "invalid_json" }, 400); }
    const datasetId = input?.dataset_id;
    const start = input?.start;
    const end = input?.end;
    const purpose = input?.purpose;
    if (!Number.isInteger(datasetId) || !ALLOWED_DATASETS.has(datasetId)) {
      return json({ error: "dataset_not_allowed" }, 403);
    }
    if (!validIso(start) || !validIso(end) || Date.parse(start) >= Date.parse(end)) {
      return json({ error: "invalid_time_range" }, 400);
    }
    if (Date.parse(end) - Date.parse(start) > MAX_WINDOW_MS) {
      return json({ error: "window_too_large", max_days: 31 }, 400);
    }
    if (typeof purpose !== "string" || !purpose.trim() || purpose.length > 160) {
      return json({ error: "invalid_purpose" }, 400);
    }

    const acquisitionId = crypto.randomUUID();
    const upstream = new URL(`${UPSTREAM_BASE}/datasets/${datasetId}/data`);
    upstream.searchParams.set("startTime", start);
    upstream.searchParams.set("endTime", end);
    if (Number.isInteger(input.page_size)) {
      if (input.page_size < 1 || input.page_size > 10000) return json({ error: "invalid_page_size" }, 400);
      upstream.searchParams.set("pageSize", String(input.page_size));
    }

    if (!env.RATE_LIMITER) return json({ error: "rate_limiter_not_configured" }, 503);
    const limiterId = env.RATE_LIMITER.idFromName("fingrid-api-key-global");
    const limiter = env.RATE_LIMITER.get(limiterId);
    let upstreamResponse;
    try {
      for (let attempt = 0; attempt < 4; attempt++) {
        const permit = await limiter.fetch("https://limiter/acquire", { method: "POST" });
        if (permit.status !== 200) return json({ error: "rate_limiter_failed" }, 503);
        upstreamResponse = await fetch(upstream.toString(), {
          headers: { "x-api-key": env.FINGRID_API_KEY, "accept": "application/json" },
          signal: AbortSignal.timeout(25000),
        });
        if (upstreamResponse.status !== 429 && upstreamResponse.status < 500) break;
        if (attempt === 3) break;
        const retryAfter = Number(upstreamResponse.headers.get("retry-after"));
        const delay = Number.isFinite(retryAfter) && retryAfter > 0
          ? Math.min(retryAfter * 1000, 10000)
          : Math.min(1000 * (2 ** attempt), 8000);
        await new Promise((resolve) => setTimeout(resolve, delay));
      }
    } catch (error) {
      return json({ error: error?.name === "TimeoutError" ? "upstream_timeout" : "upstream_unavailable" }, 504);
    }
    if (upstreamResponse.status === 429 || upstreamResponse.status >= 500) {
      return json({ error: "upstream_retry_exhausted", upstream_status: upstreamResponse.status }, 502);
    }
    if (!upstreamResponse.ok) {
      return json({ error: "upstream_rejected", upstream_status: upstreamResponse.status }, 502);
    }
    const contentType = upstreamResponse.headers.get("content-type") || "";
    if (!contentType.toLowerCase().includes("json")) {
      return json({ error: "unexpected_content_type" }, 502);
    }
    const bytes = new Uint8Array(await upstreamResponse.arrayBuffer());
    if (bytes.byteLength > MAX_BODY_BYTES) return json({ error: "response_too_large" }, 413);
    try { JSON.parse(new TextDecoder().decode(bytes)); } catch {
      return json({ error: "malformed_upstream_json" }, 502);
    }

    const retrievedAt = new Date().toISOString();
    const hash = await sha256Hex(bytes);
    const objectKey = `raw/fingrid/dataset=${datasetId}/retrieved_date=${retrievedAt.slice(0,10)}/${acquisitionId}/response.bin`;
    const receipt = {
      receipt_schema_version: "1.0",
      acquisition_id: acquisitionId,
      source: "Fingrid Open Data API",
      dataset_id: datasetId,
      request: { upstream_url: upstream.toString(), start, end, purpose },
      retrieved_at: retrievedAt,
      http_status: upstreamResponse.status,
      content_type: contentType,
      raw_body_sha256: hash,
      raw_body_bytes: bytes.byteLength,
      r2_object_key: objectKey,
      worker_version: env.WORKER_VERSION || "unversioned",
      result_status: "stored",
      warnings: [],
    };
    try {
      await env.RAW_BUCKET.put(objectKey, bytes, {
        httpMetadata: { contentType: "application/octet-stream" },
        customMetadata: { acquisition_id: acquisitionId, sha256: hash, dataset_id: String(datasetId) },
      });
      await env.RAW_BUCKET.put(objectKey.replace("response.bin", "receipt.json"), JSON.stringify(receipt), {
        httpMetadata: { contentType: "application/json" },
      });
    } catch {
      return json({ error: "archive_write_failed", acquisition_id: acquisitionId }, 503);
    }
    return json(receipt, 201);
  },
};

export class FingridRateLimiter {
  constructor(state) { this.state = state; this.tail = Promise.resolve(); }
  async fetch(request) {
    if (new URL(request.url).pathname !== "/acquire") return new Response("not found", { status: 404 });
    const run = async () => {
      const last = await this.state.storage.get("last_request_ms") || 0;
      const wait = Math.max(0, 2000 - (Date.now() - last));
      if (wait) await new Promise((resolve) => setTimeout(resolve, wait));
      await this.state.storage.put("last_request_ms", Date.now());
      return new Response("permitted", { status: 200 });
    };
    const current = this.tail.then(run, run);
    this.tail = current.then(() => undefined, () => undefined);
    return current;
  }
}
