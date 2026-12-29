"""Write the pass or fail report text, raw sample CSV and step CSV."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any


RAW_COLUMNS = [
    "t_s",
    "step",
    "duty_pct",
    "bus_voltage_v",
    "current_a",
    "temp_c",
    "force_n",
    "tach_hz",
]

STEP_COLUMNS = [
    "step",
    "duty_pct",
    "samples",
    "speed_rpm",
    "torque_nm",
    "current_a",
    "bus_voltage_v",
    "temp_c",
    "kt_nm_per_a",
    "efficiency_pct",
]


def format_report(
    result: dict[str, Any],
    backend: Any,
    capture: list[dict[str, Any]],
) -> str:
    summary = result["summary"]
    lines = [
        "MOTOR TEST RIG: STEP TEST REPORT",
        "=" * 62,
        f"Verdict: {result['verdict']}",
        f"Backend: {backend.name}",
    ]
    if getattr(backend, "simulated", False):
        lines.append("Data source: simulation run with stated motor model parameters.")
    lines.extend(
        [
            f"Samples: {len(capture)} at {len(result['steps'])} duty steps",
            f"Torque arm: {summary['arm_length_m'] * 1000:.0f} mm",
            f"No load current: {summary['no_load_current_a']:.2f} A",
            "",
            "PER STEP STEADY VALUES",
            "-" * 62,
            f"{'Duty':>6} {'Speed':>9} {'Torque':>9} {'Current':>8} {'Temp':>7} {'Kt':>8} {'Eff':>7}",
            f"{'%':>6} {'rpm':>9} {'N m':>9} {'A':>8} {'C':>7} {'N m/A':>8} {'%':>7}",
        ]
    )
    for step in result["steps"]:
        kt_text = f"{step['kt_nm_per_a']:.4f}" if step["kt_nm_per_a"] is not None else "  n/a"
        lines.append(
            f"{step['duty_pct']:6.1f} {step['speed_rpm']:9.1f} {step['torque_nm']:9.4f} "
            f"{step['current_a']:8.3f} {step['temp_c']:7.1f} {kt_text:>8} "
            f"{step['efficiency_pct']:7.1f}"
        )

    lines.extend(
        [
            "",
            "COMPUTED CONSTANTS",
            "-" * 62,
            f"Mean torque constant: {summary['mean_kt_nm_per_a']:.4f} N m/A",
            f"Peak efficiency: {summary['peak_efficiency_pct']:.1f} %",
            f"Max steady current: {summary['max_current_a']:.2f} A",
            f"Max steady temperature: {summary['max_temp_c']:.1f} C",
            "",
            "CHECKS",
            "-" * 62,
        ]
    )
    for check in result["checks"]:
        mark = "PASS" if check["ok"] else "FAIL"
        lines.append(f"[{mark}] {check['name']}: {check['detail']}")

    lines.extend(
        [
            "",
            f"FINAL VERDICT: {result['verdict']}",
            "",
            "Simulated run with stated parameters: 42 mm motor model, Kv 225 rpm/V, Kt 0.040 N m/A, 80 mm torque arm, 72 x 12 x 12 mm load cell, no load current 0.55 A, seed 7.",
        ]
    )
    return "\n".join(lines) + "\n"


def write_outputs(
    out_dir: Path,
    capture: list[dict[str, Any]],
    result: dict[str, Any],
    backend: Any,
) -> dict[str, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    report_path = out_dir / "report.txt"
    raw_path = out_dir / "samples.csv"
    steps_path = out_dir / "steps.csv"
    json_path = out_dir / "report.json"

    report_path.write_text(format_report(result, backend, capture), encoding="utf-8")

    with raw_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=RAW_COLUMNS)
        writer.writeheader()
        writer.writerows(capture)

    with steps_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=STEP_COLUMNS)
        writer.writeheader()
        for step in result["steps"]:
            writer.writerow({k: step.get(k) for k in STEP_COLUMNS})

    payload = {
        "backend": {"name": backend.name, "simulated": backend.simulated},
        "result": result,
    }
    json_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    return {
        "report": report_path,
        "samples": raw_path,
        "steps": steps_path,
        "json": json_path,
    }
