"""The basic data type: one stripping sweep."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True)
class Voltammogram:
    """One sweep: potential in volts and current in microamps, sorted by potential."""

    potential_v: NDArray[np.float64]
    current_ua: NDArray[np.float64]

    def __post_init__(self) -> None:
        v = np.asarray(self.potential_v, dtype=float)
        i = np.asarray(self.current_ua, dtype=float)
        if v.ndim != 1 or v.shape != i.shape:
            raise ValueError("potential and current must be 1-D arrays of equal length")
        if v.size < 10:
            raise ValueError("a sweep needs at least 10 points")
        if not (np.all(np.isfinite(v)) and np.all(np.isfinite(i))):
            raise ValueError("sweep contains NaN or infinite values")
        order = np.argsort(v)
        object.__setattr__(self, "potential_v", v[order])
        object.__setattr__(self, "current_ua", i[order])
