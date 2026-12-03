#!/usr/bin/env node
// Rebuilds the paired Fingrid 2024 derived shards from untouched raw JSON inputs.
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";

const root = path.resolve(process.argv[2] ?? ".");
const inputDir = path.join(root, "tn-025-scenario-lab/evidence/raw/fingrid/2024");
const outputDir = path.join(root, "tn-025-scenario-lab/evidence/derived/fingrid-mfrr-energy-2024");
const files = [
  { id: 33, file: "33_2024-01-01T0000_2024-12-31T2355.json" },
  { id: 34, file: "34_2024-01-01T0000_2024-12-31T2355.json" }
];
const sources = files.map(({id,file}) => {
  const bytes = fs.readFileSync(path.join(inputDir,file));
  const rows = JSON.parse(bytes.toString("utf8"));
  if (!Array.isArray(rows) || rows.some(r => r.datasetId !== id || typeof r.startTime !== "string" || typeof r.endTime !== "string" || typeof r.value !== "number")) {
    throw new Error(`Invalid source structure for dataset ${id}`);
  }
  const seen = new Set();
  for (const row of rows) {
    if (seen.has(row.startTime)) throw new Error(`Duplicate timestamp in dataset ${id}: ${row.startTime}`);
    seen.add(row.startTime);
  }
  return {id,file,rows,sha256:crypto.createHash("sha256").update(bytes).digest("hex"),count:rows.length};
});
const byId = Object.fromEntries(sources.map(s => [s.id,new Map(s.rows.map(r => [r.startTime,r]))]));
const start = Date.parse("2023-12-31T22:00:00Z");
const end = Date.parse("2024-12-31T22:00:00Z");
const parts = new Map();
for (let t=start;t<end;t+=3600000) {
  const iso = new Date(t).toISOString(), endIso = new Date(t+3600000).toISOString();
  const down = byId[33].get(iso), up = byId[34].get(iso);
  const row = {start_time:iso,end_time:endIso,dataset_33_down_regulation_mwh_per_h:down?.value ?? null,dataset_34_up_regulation_mwh_per_h:up?.value ?? null,status:down&&up?"observed":down||up?"partial":"missing"};
  const partsDate = new Intl.DateTimeFormat("en",{timeZone:"Europe/Helsinki",year:"numeric",month:"2-digit"}).formatToParts(new Date(iso));
  const p = Object.fromEntries(partsDate.map(x=>[x.type,x.value]));
  const month = `${p.year}-${p.month}`;
  if (!parts.has(month)) parts.set(month,[]);
  parts.get(month).push(row);
}
if (byId[33].size !== byId[34].size || [...byId[33].keys()].some(k=>!byId[34].has(k))) throw new Error("Source timestamp sets do not align");
fs.mkdirSync(outputDir,{recursive:true});
for (const [month,rows] of parts) fs.writeFileSync(path.join(outputDir,`part-${month}.json`),JSON.stringify(rows)+"\n");
const missing = [...parts.values()].flat().filter(r=>r.status!=="observed");
const manifest = {
  schema:"aci.fingrid-mfrr-hourly-paired.v1",
  coverage:{timezone:"Europe/Helsinki",start_local:"2024-01-01T00:00:00",end_local_exclusive:"2025-01-01T00:00:00",expected_intervals:8784,observed_paired_intervals:8784-missing.length,missing_intervals:missing},
  semantics:{dataset_33:"Down-regulation energy; original sign retained",dataset_34:"Up-regulation energy; original sign retained",transformation:"Timestamp alignment and ascending sort only; no interpolation, aggregation, sign conversion or zero filling"},
  sources:sources.map(s=>({dataset_id:s.id,path:`tn-025-scenario-lab/evidence/raw/fingrid/2024/${s.file}`,record_count:s.count,sha256_utf8:s.sha256})),
  shards:[...parts].map(([month,rows])=>({month,path:`part-${month}.json`,record_count:rows.length,observed:rows.filter(r=>r.status==="observed").length,missing:rows.filter(r=>r.status!=="observed").length}))
};
fs.writeFileSync(path.join(outputDir,"manifest.json"),JSON.stringify(manifest,null,2)+"\n");
const stats = Object.fromEntries(sources.map(source => [source.id, {
  count: source.count,
  min: Math.min(...source.rows.map(r => r.value)),
  max: Math.max(...source.rows.map(r => r.value)),
  mean: source.rows.reduce((sum,r) => sum + r.value,0) / source.count
}]));
const validation = {
  title: "Fingrid 2024 paired regulation-energy validation",
  result: missing.length === 0 ? "PASS" : "PASS_WITH_MISSING_INTERVALS",
  checks: [
    {name:"JSON parsing and record schema",result:"PASS",detail:"Both source files parsed; datasetId, startTime, endTime and numeric value fields validated."},
    {name:"Duplicate timestamps",result:"PASS",detail:"No duplicate startTime values in either source."},
    {name:"Timestamp alignment",result:"PASS",detail:"The two source timestamp sets are identical."},
    {name:"Annual coverage",result:missing.length ? "WARNING" : "PASS",detail:`${8784-missing.length} of 8784 expected Finnish-local-year hourly intervals are present.`},
    {name:"Value semantics",result:"INFO",detail:"Original signs retained: ID 33 down-regulation values and ID 34 up-regulation values."},
    {name:"Transformation",result:"INFO",detail:"Timestamp alignment and ascending sort only; no interpolation, aggregation, sign conversion or zero filling."}
  ],
  statistics: stats,
  source_integrity: sources.map(source => ({dataset_id:source.id,path:`tn-025-scenario-lab/evidence/raw/fingrid/2024/${source.file}`,record_count:source.count,sha256_utf8:source.sha256})),
  missing_intervals: missing
};
fs.writeFileSync(path.join(outputDir,"validation-report.json"),JSON.stringify(validation,null,2)+"\n");
console.log(JSON.stringify({expected:8784,observed:8784-missing.length,missing,statistics:stats},null,2));
