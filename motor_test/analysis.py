"""Step test analysis shared by the script and the browser demo.

Keep this file and demo/analysis.js in step. The Python module is the source
of truth. The browser demo is a line by line port for the sample capture.
"""

from __future__ import annotations

import math
from typing import Any

from . import config


def torque_from_force(force_n: float) -> float:
    return force_n * config.ARM_LENGTH_M


def speed_from_tach(tach_hz: float) -> float:
    return tach_hz * 60.0 / config.TACH_PULSES_PER_REV


def mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def analyse_capture(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute per step values, constants and a pass or fail verdict."""
    if not rows:
        raise ValueError("Capture has no samples.")

    steps: dict[int, list[dict[str, Any]]] = {}
    for row in rows:
        steps.setdefault(int(row["step"]), []).append(row)

    step_results: list[dict[str, Any]] = []
    for step_index in sorted(steps):
        group = sorted(steps[step_index], key=lambda r: float(r["t_s"]))
        # Last half of each hold window is the steady part.
        steady = group[len(group) // 2 :]
        if not steady:
            steady = group

        current = mean([float(r["current_a"]) for r in steady])
        voltage = mean([float(r["bus_voltage_v"]) for r in steady])
        temp = mean([float(r["temp_c"]) for r in steady])
        force = mean([float(r["force_n"]) for r in steady])
        tach = mean([float(r["tach_hz"]) for r in steady])

        torque = torque_from_force(force)
        speed = speed_from_tach(tach)
        omega = speed * 2.0 * math.pi / 60.0
        p_in = voltage * current
        p_out = torque * omega
        efficiency = (p_out / p_in * 100.0) if p_in > 0.0 else 0.0

        net_current = current - config.NO_LOAD_CURRENT_A
        if float(group[0]["duty_pct"]) > 0.0 and net_current > 0.08:
            kt = torque / net_current
        else:
            kt = None

        step_results.append(
            {
                "step": step_index,
                "duty_pct": float(group[0]["duty_pct"]),
                "samples": len(group),
                "speed_rpm": speed,
                "torque_nm": torque,
                "current_a": current,
                "bus_voltage_v": voltage,
                "temp_c": temp,
                "kt_nm_per_a": kt,
                "efficiency_pct": efficiency,
            }
        )

    loaded = [s for s in step_results if s["duty_pct"] > 0.0]
    loaded_kt = [s["kt_nm_per_a"] for s in loaded if s["kt_nm_per_a"] is not None]
    mean_kt = mean(loaded_kt) if loaded_kt else 0.0
    peak_eff = max((s["efficiency_pct"] for s in step_results), default=0.0)
    max_temp = max((s["temp_c"] for s in step_results), default=0.0)
    max_current = max((s["current_a"] for s in step_results), default=0.0)

    checks = [
        {
            "name": "step capture",
            "ok": len(loaded) >= config.MIN_CAPTURED_STEPS,
            "detail": f"{len(loaded)} loaded steps captured (need {config.MIN_CAPTURED_STEPS})",
        },
        {
            "name": "temperature",
            "ok": max_temp <= config.MAX_STEADY_TEMP_C,
            "detail": f"max steady {max_temp:.1f} C (limit {config.MAX_STEADY_TEMP_C:.0f} C)",
        },
        {
            "name": "current",
            "ok": max_current <= config.MAX_STEADY_CURRENT_A,
            "detail": f"max steady {max_current:.2f} A (limit {config.MAX_STEADY_CURRENT_A:.1f} A)",
        },
        {
            "name": "torque constant",
            "ok": bool(loaded_kt)
            and all(
                config.MIN_MEAN_KT <= kt <= config.MAX_MEAN_KT for kt in loaded_kt
            ),
            "detail": (
                f"mean {mean_kt:.4f} N m/A, all loaded steps inside "
                f"{config.MIN_MEAN_KT:.3f} to {config.MAX_MEAN_KT:.3f}"
            ),
        },
        {
            "name": "efficiency",
            "ok": peak_eff >= config.MIN_PEAK_EFFICIENCY_PCT,
            "detail": f"peak {peak_eff:.1f}% (need {config.MIN_PEAK_EFFICIENCY_PCT:.0f}%)",
        },
    ]

    verdict = "PASS" if all(c["ok"] for c in checks) else "FAIL"

    return {
        "verdict": verdict,
        "checks": checks,
        "steps": step_results,
        "summary": {
            "mean_kt_nm_per_a": mean_kt,
            "peak_efficiency_pct": peak_eff,
            "max_temp_c": max_temp,
            "max_current_a": max_current,
            "loaded_steps": len(loaded),
            "arm_length_m": config.ARM_LENGTH_M,
            "no_load_current_a": config.NO_LOAD_CURRENT_A,
        },
    }
