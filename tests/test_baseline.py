import numpy as np

from leadtest.baseline import als_baseline


def test_baseline_barely_rises_under_a_peak():
    x = np.linspace(0, 1, 251)
    background = 1 + 0.5 * x + 0.3 * x**2
    peak = 2 * np.exp(-0.5 * ((x - 0.5) / 0.05) ** 2)
    error = als_baseline(background + peak) - background
    # Under the peak the baseline may rise by at most 2% of the peak height.
    assert abs(error[125]) < 0.02 * 2
    # Away from the peak and the two ends it follows the background closely.
    interior = (np.abs(x - 0.5) > 0.2) & (x > 0.1) & (x < 0.9)
    assert np.max(np.abs(error[interior])) < 0.05


def test_flat_signal_gives_flat_baseline():
    y = np.full(100, 3.0)
    assert np.allclose(als_baseline(y), 3.0)
