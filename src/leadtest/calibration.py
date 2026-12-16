"""Straight-line calibration: peak height against known lead standards."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike


@dataclass(frozen=True)
class Calibration:
    """Least-squares line ``response = slope * concentration + intercept``.

    Concentrations are in the measurement cell (ug/L); responses are peak
    heights (uA).
    """

    slope: float
    intercept: float
    r_squared: float
    residual_sd: float
    n_points: int

    @classmethod
    def fit(cls, concentration_ug_l: ArrayLike, response: ArrayLike) -> Calibration:
        x = np.asarray(concentration_ug_l, dtype=float)
        y = np.asarray(response, dtype=float)
        if x.shape != y.shape or x.ndim != 1:
            raise ValueError("concentration and response must be 1-D and the same length")
        if x.size < 3:
            raise ValueError("need at least 3 standards")
        if np.unique(x).size < 2:
            raise ValueError("need at least 2 different concentrations")
        slope, intercept = np.polyfit(x, y, 1)
        if slope <= 0:
            raise ValueError("calibration slope is not positive; check the standards")
        fitted = slope * x + intercept
        ss_res = float(np.sum((y - fitted) ** 2))
        ss_tot = float(np.sum((y - y.mean()) ** 2))
        r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 1.0
        dof = x.size - 2
        residual_sd = float(np.sqrt(ss_res / dof)) if dof > 0 else 0.0
        return cls(float(slope), float(intercept), r2, residual_sd, int(x.size))

    def predict(self, response: ArrayLike) -> np.ndarray:
        """Peak height (uA) -> concentration in the cell (ug/L)."""
        return (np.asarray(response, dtype=float) - self.intercept) / self.slope

    @property
    def limit_of_detection(self) -> float:
        """ICH-style estimate: 3.3 x residual SD / slope, in ug/L."""
        return 3.3 * self.residual_sd / self.slope

    @property
    def limit_of_quantification(self) -> float:
        """ICH-style estimate: 10 x residual SD / slope, in ug/L."""
        return 10.0 * self.residual_sd / self.slope
