"""Command line: ``leadtest demo`` and ``leadtest peak FILE ...``."""

from __future__ import annotations

import argparse
import sys

import numpy as np

from leadtest.calibration import Calibration
from leadtest.gate import WEEK6_TARGET_UG_L, week6_gate
from leadtest.io import read_sweep
from leadtest.peaks import measure_peak
from leadtest.simulate import simulate_sweep
from leadtest.units import blood_to_cell

DISCLAIMER = "Research prototype. Not a health result."


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="leadtest", description=DISCLAIMER)
    sub = parser.add_subparsers(dest="command", required=True)

    demo = sub.add_parser("demo", help="run a full simulated calibration and week-6 check")
    demo.add_argument("--seed", type=int, default=1)
    demo.add_argument("--strip-cv", type=float, default=0.06, help="strip-to-strip variation")

    peak = sub.add_parser("peak", help="measure the lead peak in exported sweep files")
    peak.add_argument("files", nargs="+")
    peak.add_argument("--current-scale", type=float, default=1.0)

    args = parser.parse_args(argv)
    if args.command == "demo":
        _demo(args.seed, args.strip_cv)
    else:
        _peak(args.files, args.current_scale)
    return 0


def _demo(seed: int, strip_cv: float) -> None:
    rng = np.random.default_rng(seed)
    standards = [0, 5, 10, 20, 50, 100]
    heights = [
        measure_peak(simulate_sweep(c, rng=rng, strip_to_strip_cv=strip_cv)).height_ua
        for c in standards
        for _ in range(3)
    ]
    concs = np.repeat(standards, 3)
    cal = Calibration.fit(concs, heights)
    print(DISCLAIMER, "(simulated data)\n")
    print("Calibration, 6 standards x 3 strips")
    print(f"  slope {cal.slope:.4f} uA per ug/L, intercept {cal.intercept:.4f} uA")
    print(f"  R^2 {cal.r_squared:.4f}")
    print(f"  LOD {cal.limit_of_detection:.2f} ug/L, LOQ {cal.limit_of_quantification:.2f} ug/L")
    for blood in (3.5, 5.0, 20.0):
        print(f"  {blood:>4} ug/dL in blood -> {blood_to_cell(blood):.1f} ug/L in the cell")

    results = [
        measure_peak(simulate_sweep(WEEK6_TARGET_UG_L, rng=rng, strip_to_strip_cv=strip_cv))
        for _ in range(10)
    ]
    measured = cal.predict([r.height_ua for r in results])
    ok, message = week6_gate(measured, all(r.found for r in results))
    print(f"\nWeek-6 check, ten strips at {WEEK6_TARGET_UG_L:g} ug/L")
    print("  " + ", ".join(f"{m:.1f}" for m in measured))
    print("  " + message)


def _peak(files: list[str], current_scale: float) -> None:
    print(DISCLAIMER)
    print("file\tpeak_V\theight_uA\tarea_uAV\tfound")
    for f in files:
        r = measure_peak(read_sweep(f, current_scale=current_scale))
        print(f"{f}\t{r.potential_v:.3f}\t{r.height_ua:.4f}\t{r.area_uav:.5f}\t{r.found}")


if __name__ == "__main__":
    sys.exit(main())
