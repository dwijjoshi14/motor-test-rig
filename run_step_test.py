#!/usr/bin/env python3
"""Run a motor step test and write a pass or fail report plus CSV.

Default: simulation backend with stated motor model parameters.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from motor_test.analysis import analyse_capture
from motor_test.backends import BACKENDS
from motor_test.report import write_outputs


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run a motor step test. The simulation backend produces simulated data."
    )
    parser.add_argument(
        "--backend",
        choices=sorted(BACKENDS),
        default="simulation",
        help="capture backend (default: simulation, simulated data)",
    )
    parser.add_argument(
        "--out",
        default="reports",
        help="folder for report.txt, samples.csv, steps.csv and report.json",
    )
    parser.add_argument("--seed", type=int, default=7, help="simulation backend seed")
    args = parser.parse_args()

    backend = BACKENDS[args.backend](seed=args.seed)
    capture = backend.capture()
    result = analyse_capture(capture)
    paths = write_outputs(Path(args.out), capture, result, backend)

    print(result["verdict"])
    print(f"Report: {paths['report']}")
    print(f"Samples CSV: {paths['samples']}")
    print(f"Steps CSV: {paths['steps']}")
    if getattr(backend, "simulated", False):
        print("Note: simulation run with stated motor model parameters.")
    return 0 if result["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
