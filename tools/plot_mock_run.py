#!/usr/bin/env python3
"""Plot the mock step test capture.

    python3 run_step_test.py --backend mock --out reports
    python3 tools/plot_mock_run.py

Reads reports/samples.csv and reports/steps.csv and writes
reports/mock_run.png. The data is synthetic, from the mock backend's
simple plant model with seeded noise. No motor was run and the fixture
has not been built or printed, so every number on the figure is a mock
number, including the efficiency and Kt in the step table.
"""

import csv
import pathlib
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "reports" / "samples.csv"
STEPS = ROOT / "reports" / "steps.csv"
OUT = ROOT / "reports" / "mock_run.png"
TORQUE_ARM_M = 0.080


def read(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    for path in (SAMPLES, STEPS):
        if not path.exists():
            print(f"missing {path}, run the mock step test first",
                  file=sys.stderr)
            return 1
    samples = read(SAMPLES)
    steps = read(STEPS)

    time_s = [float(r["t_s"]) for r in samples]
    fig, axes = plt.subplots(2, 2, figsize=(11, 6.4))

    ax = axes[0][0]
    ax.plot(time_s, [float(r["current_a"]) for r in samples],
            color="#1f4fd8", linewidth=1.2)
    ax.set_ylabel("current (A)")
    ax.set_title("Mock current over the six duty steps", loc="left",
                 fontsize=10)

    ax = axes[1][0]
    ax.plot(time_s,
            [float(r["force_n"]) * TORQUE_ARM_M for r in samples],
            color="#15803d", linewidth=1.2)
    ax.set_xlabel("time (s)")
    ax.set_ylabel("torque from load cell force (N m)")
    ax.set_title("Mock torque, 80 mm arm", loc="left", fontsize=10)

    loaded = [r for r in steps if float(r["duty_pct"]) > 0]
    duty = [float(r["duty_pct"]) for r in loaded]
    ax = axes[0][1]
    ax.plot(duty, [float(r["efficiency_pct"]) for r in loaded],
            marker="o", color="#c2410c")
    ax.set_ylabel("efficiency (%)")
    ax.set_title("Mock efficiency by duty step", loc="left", fontsize=10)

    ax = axes[1][1]
    ax.plot(duty, [float(r["kt_nm_per_a"]) for r in loaded],
            marker="o", color="#6f42c1")
    ax.set_xlabel("duty (%)")
    ax.set_ylabel("Kt (N m/A)")
    ax.set_title("Mock torque constant by duty step", loc="left",
                 fontsize=10)

    for ax in axes.flat:
        ax.grid(True, color="#d8dce2", linewidth=0.6)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)

    fig.suptitle("Mock bench run, synthetic data from the mock backend. "
                 "No motor was run, fixture not built.", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(OUT, dpi=160)
    print(f"wrote {OUT.relative_to(ROOT)} from {len(samples)} samples")
    return 0


if __name__ == "__main__":
    sys.exit(main())
