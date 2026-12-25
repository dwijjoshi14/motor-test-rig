#!/usr/bin/env node
/* Check that the browser analysis matches the Python result for the frozen capture. */
const fs = require("fs");
const path = require("path");
const capture = require("../demo/sample-data.js");
const A = require("../demo/analysis.js");
const expected = JSON.parse(
  fs.readFileSync(path.join(__dirname, "..", "demo", "expected_results.json"), "utf8")
);

const got = A.analyseCapture(capture.rows);
let failures = 0;
function near(a, b) {
  if (typeof a !== "number" || typeof b !== "number") return a === b;
  return Math.abs(a - b) <= 1e-9 * Math.max(1, Math.abs(a), Math.abs(b));
}
function check(name, ok) {
  if (!ok) {
    failures += 1;
    console.error("FAIL", name);
  }
}
check("verdict", got.verdict === expected.verdict);
check("step count", got.steps.length === expected.steps.length);
for (let i = 0; i < expected.steps.length; i++) {
  const e = expected.steps[i];
  const g = got.steps[i];
  for (const key of ["step", "samples"]) check(key + " " + i, e[key] === g[key]);
  for (const key of ["duty_pct", "speed_rpm", "torque_nm", "current_a", "bus_voltage_v", "temp_c", "efficiency_pct"]) {
    check(key + " " + i, near(e[key], g[key]));
  }
  check("kt " + i, near(e.kt_nm_per_a, g.kt_nm_per_a));
}
for (const key of ["mean_kt_nm_per_a", "peak_efficiency_pct", "max_temp_c", "max_current_a"]) {
  check("summary " + key, near(expected.summary[key], got.summary[key]));
}
check("check count", got.checks.length === expected.checks.length);
for (let i = 0; i < expected.checks.length; i++) {
  check("check name " + i, got.checks[i].name === expected.checks[i].name);
  check("check ok " + i, got.checks[i].ok === expected.checks[i].ok);
  check("check detail " + i, got.checks[i].detail === expected.checks[i].detail);
}
if (failures) {
  console.error(failures + " checks failed");
  process.exit(1);
}
console.log("Browser analysis matches Python on " + capture.rows.length + " samples. Verdict " + got.verdict + ".");
