#!/usr/bin/env node
// Node.js 18+ example: load the AOE window sample and print a small table.
// Usage:
//   node examples/js/fetch-and-render.mjs
//   node examples/js/fetch-and-render.mjs data/latest.json
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import path from "node:path";

const DEFAULT_URL =
  "https://raw.githubusercontent.com/Openspace-ea/AOE-Orbit-Data/main/data/latest.json";
const REPO_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..");

async function load(source) {
  if (source.startsWith("http://") || source.startsWith("https://")) {
    const response = await fetch(source);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return response.json();
  }
  return JSON.parse(await readFile(source, "utf8"));
}

const source = process.argv[2] || path.join(REPO_ROOT, "data", "latest.json");
const doc = await load(source);

const rows = (doc.items || []).filter((row) => {
  const inc = row.inclination;
  return typeof inc === "number" && inc >= 50 && inc <= 100;
});

console.log(`snapshot_utc: ${doc.snapshot_utc} | showing ${rows.length} of ${(doc.items || []).length} rows (50° <= inc <= 100°)`);
for (const row of rows) {
  const pq = `${Number(row.perigee).toFixed(1)}/${Number(row.apogee).toFixed(1)}`;
  console.log(
    [row.noradId, row.name, `inc=${Number(row.inclination).toFixed(3)}`, `T=${Number(row.period).toFixed(2)}m`, `h=${pq}km`].join(" | ")
  );
}

console.log(`\nraw source: ${source === DEFAULT_URL ? source : "local file"}`);
