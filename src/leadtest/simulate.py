"""Simulated stripping sweeps, so the analysis exists before the hardware does.

The shapes are plausible, not measured. Every default here is a placeholder
to be replaced with numbers from the host lab's first real sweeps.
"""

from __future__ import annotations

import numpy as np

from leadtest.voltammogram import Voltammogram

SWEEP_START_V = -0.70
SWEEP_END_V = -0.20
"""Sweep range used by the Maryland prototype (Warren et al., 2026)."""


def simulate_sweep(
    lead_ug_l: float,
    *,
    rng: np.random.Generator | None = None,
    sensitivity_ua_per_ug_l: float = 0.05,
    peak_v: float = -0.50,
    peak_width_v: float = 0.025,
    noise_ua: float = 0.02,
    strip_to_strip_cv: float = 0.0,
    cadmium_ug_l: float = 0.0,
    n_points: int = 251,
) -> Voltammogram:
    """Simulate one square-wave stripping sweep.

    lead_ug_l: lead in the measurement cell.
    strip_to_strip_cv: random variation in strip sensitivity (0.08 = 8%).
    cadmium_ug_l: optional interfering cadmium peak near -0.68 V.
    """
    if lead_ug_l < 0 or cadmium_ug_l < 0:
        raise ValueError("concentrations cannot be negative")
    rng = rng if rng is not None else np.random.default_rng()
    v = np.linspace(SWEEP_START_V, SWEEP_END_V, n_points)

    gain = 1.0 + strip_to_strip_cv * rng.standard_normal() if strip_to_strip_cv else 1.0
    lead = lead_ug_l * sensitivity_ua_per_ug_l * max(gain, 0.0) * _gauss(v, peak_v, peak_width_v)
    cadmium = cadmium_ug_l * 0.03 * _gauss(v, -0.68, 0.02)

    # Sloping, curved background with a rise at the negative end
    # (hydrogen evolution); the numbers are illustrative.
    x = (v - SWEEP_START_V) / (SWEEP_END_V - SWEEP_START_V)
    background = 0.6 + 0.4 * x + 0.3 * x**2 + 0.4 * np.exp(-x / 0.08)

    current = background + lead + cadmium + noise_ua * rng.standard_normal(n_points)
    return Voltammogram(potential_v=v, current_ua=current)


def _gauss(v: np.ndarray, centre: float, width: float) -> np.ndarray:
    return np.exp(-0.5 * ((v - centre) / width) ** 2)
