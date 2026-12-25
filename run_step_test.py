#!/usr/bin/env python3
"""Run a motor step test and write a pass or fail report plus CSV.

Default: mock backend (synthetic data, no hardware attached).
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
        description="Run a motor step test. The mock backend produces synthetic data."
    )
    parser.add_argument(
        "--backend",
        choices=sorted(BACKENDS),
        default="mock",
        help="capture backend (default: mock, synthetic data)",
    )
    parser.add_argument(
        "--out",
        default="reports",
        help="folder for report.txt, samples.csv, steps.csv and report.json",
    )
    parser.add_argument("--seed", type=int, default=7, help="mock backend seed")
    args = parser.parse_args()

    backend = BACKENDS[args.backend](seed=args.seed)
    capture = backend.capture()
    result = analyse_capture(capture)
    paths = write_outputs(Path(args.out), capture, result, backend)

    print(result["verdict"])
    print(f"Report: {paths['report']}")
    print(f"Samples CSV: {paths['samples']}")
    print(f"Steps CSV: {paths['steps']}")
    if getattr(backend, "synthetic", False):
        print("Note: the mock backend produces synthetic data. No motor was run.")
    return 0 if result["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
