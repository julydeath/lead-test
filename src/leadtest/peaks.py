"""Measure the lead stripping peak."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from leadtest.baseline import als_baseline
from leadtest.voltammogram import Voltammogram

DEFAULT_PB_WINDOW_V = (-0.60, -0.40)
"""Where to look for the lead peak, in volts.

Placeholder for a bismuth-modified carbon strip against a Ag/AgCl reference.
NEEDS EXPERT CHECK: set it from the host lab's first real sweeps.
"""


@dataclass(frozen=True)
class PeakResult:
    """The lead peak after baseline removal."""

    potential_v: float
    height_ua: float
    area_uav: float
    found: bool


def measure_peak(
    sweep: Voltammogram,
    window_v: tuple[float, float] = DEFAULT_PB_WINDOW_V,
    lam: float = 1e6,
    p: float = 0.001,
    min_snr: float = 5.0,
    flank_v: float = 0.05,
) -> PeakResult:
    """Remove the baseline, then report the tallest point inside ``window_v``.

    The baseline hugs the bottom of the noise, so the corrected signal sits a
    little above zero. That offset is measured in two flanks of width
    ``flank_v`` just outside the window, and removed.

    Noise is estimated from point-to-point differences of the raw current, so
    a poorly fitted background far from the peak cannot inflate it.

    ``found`` is True only when the peak is at least ``min_snr`` times the noise
    and lies inside the window, not on its edge. When False, the height is still
    reported (it is what a blank looks like) but should not be trusted.
    """
    lo, hi = sorted(window_v)
    v, i = sweep.potential_v, sweep.current_ua
    corrected = i - als_baseline(i, lam=lam, p=p)

    in_window = (v >= lo) & (v <= hi)
    if not np.any(in_window):
        raise ValueError(f"no data between {lo} V and {hi} V")

    flanks = ((v >= lo - flank_v) & (v < lo)) | ((v > hi) & (v <= hi + flank_v))
    offset = float(np.median(corrected[flanks])) if np.count_nonzero(flanks) >= 5 else 0.0
    noise = _robust_sd(np.diff(i)) / np.sqrt(2)

    vw, cw = v[in_window], corrected[in_window] - offset
    k = int(np.argmax(cw))
    height = float(cw[k])
    area = float(np.trapezoid(np.clip(cw, 0, None), vw))
    found = height > min_snr * noise and 0 < k < cw.size - 1
    return PeakResult(potential_v=float(vw[k]), height_ua=height, area_uav=area, found=found)


def _robust_sd(x: np.ndarray) -> float:
    """Noise estimate from the median absolute deviation."""
    mad = np.median(np.abs(x - np.median(x)))
    return float(1.4826 * mad) if mad > 0 else float(np.std(x))
