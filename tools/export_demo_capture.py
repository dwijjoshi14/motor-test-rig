#!/usr/bin/env python3
"""Freeze one simulation capture for the browser demo and write its expected result."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from motor_test.analysis import analyse_capture
from motor_test.backends import SimulationBackend
from motor_test.config import STEP_DUTIES

DEMO = ROOT / "demo"


def main() -> None:
    backend = SimulationBackend(seed=7)
    rows = backend.capture()
    result = analyse_capture(rows)

    meta = {
        "backend": "simulation",
        "simulated": True,
        "seed": 7,
        "source": backend.description,
        "arm_length_m": 0.08,
        "tach_pulses_per_rev": 1,
        "no_load_current_a": 0.55,
        "step_seconds": 4.0,
        "sample_hz": 10,
        "duty_steps_pct": [round(d * 100.0, 1) for d in STEP_DUTIES],
        "note": "Frozen simulation capture from motor_test.backends.SimulationBackend(seed=7).",
    }
    payload = {"meta": meta, "rows": rows}
    js = (
        "(function (root) {\n"
        "  const SIMULATION_CAPTURE = " + json.dumps(payload, separators=(",", ":")) + ";\n"
        '  if (typeof module !== "undefined" && module.exports) module.exports = SIMULATION_CAPTURE;\n'
        "  root.SIMULATION_CAPTURE = SIMULATION_CAPTURE;\n"
        '})(typeof window !== "undefined" ? window : globalThis);\n'
    )
    DEMO.mkdir(exist_ok=True)
    (DEMO / "sample-data.js").write_text(js, encoding="utf-8")

    with (DEMO / "sample_capture.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    (DEMO / "expected_results.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print("Wrote demo/sample-data.js, demo/sample_capture.csv and demo/expected_results.json")


if __name__ == "__main__":
    main()
