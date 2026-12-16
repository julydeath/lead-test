"""Baseline removal by asymmetric least squares (Eilers and Boelens, 2005).

Stripping curves sit on a sloping, curved background. ALS fits a smooth
curve that hugs the background from below and ignores the peaks.
"""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy import sparse
from scipy.sparse.linalg import spsolve


def als_baseline(
    y: ArrayLike,
    lam: float = 1e6,
    p: float = 0.001,
    n_iter: int = 20,
) -> NDArray[np.float64]:
    """Return a smooth baseline under the signal ``y``.

    lam: smoothness; larger values give a stiffer baseline.
    p: asymmetry; points above the baseline get weight p, points below get 1 - p.
    """
    y = np.asarray(y, dtype=float)
    n = y.size
    if n < 3:
        raise ValueError("need at least 3 points")
    if not 0 < p < 1:
        raise ValueError("p must be between 0 and 1")
    d = sparse.diags([1.0, -2.0, 1.0], [0, 1, 2], shape=(n - 2, n))
    penalty = lam * (d.T @ d)
    w = np.ones(n)
    z = y
    for _ in range(n_iter):
        weights = sparse.diags(w)
        z = spsolve((weights + penalty).tocsc(), w * y)
        w = np.where(y > z, p, 1 - p)
    return np.asarray(z, dtype=float)
