"""Repeatability checks used by the week-6 go/stop gate.

Gate (from the build brief): a clear peak at 10 ug/L and ten strips within
15%. The 15% figure is a proposal; the electrochemist may tighten it.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike

WEEK6_TARGET_UG_L = 10.0
WEEK6_MAX_CV = 0.15
WEEK6_MIN_STRIPS = 10


@dataclass(frozen=True)
class Repeatability:
    n: int
    mean: float
    sd: float

    @property
    def cv(self) -> float:
        """Coefficient of variation (SD / mean)."""
        return self.sd / self.mean if self.mean != 0 else float("inf")


def repeatability(values: ArrayLike) -> Repeatability:
    x = np.asarray(values, dtype=float)
    if x.size < 2:
        raise ValueError("need at least 2 repeats")
    return Repeatability(n=int(x.size), mean=float(x.mean()), sd=float(x.std(ddof=1)))


def week6_gate(measured_ug_l: ArrayLike, all_peaks_found: bool) -> tuple[bool, str]:
    """Check ten strips at 10 ug/L against the lead-test gate."""
    r = repeatability(measured_ug_l)
    problems = []
    if r.n < WEEK6_MIN_STRIPS:
        problems.append(f"only {r.n} strips (need {WEEK6_MIN_STRIPS})")
    if not all_peaks_found:
        problems.append("at least one strip showed no clear peak")
    if r.cv > WEEK6_MAX_CV:
        problems.append(f"CV {r.cv:.1%} is above {WEEK6_MAX_CV:.0%}")
    if problems:
        return False, "STOP: " + "; ".join(problems)
    return True, f"GO: {r.n} strips, mean {r.mean:.2f} ug/L, CV {r.cv:.1%}"
