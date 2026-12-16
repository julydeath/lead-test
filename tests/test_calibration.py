import numpy as np
import pytest

from leadtest.calibration import Calibration


def test_exact_line():
    cal = Calibration.fit([0, 10, 20, 40], [0.1, 0.6, 1.1, 2.1])
    assert cal.slope == pytest.approx(0.05)
    assert cal.intercept == pytest.approx(0.1)
    assert cal.r_squared == pytest.approx(1.0)
    assert cal.predict(0.6) == pytest.approx(10.0)


def test_lod_grows_with_noise():
    x = np.repeat([0, 10, 20, 50, 100], 3)
    rng = np.random.default_rng(0)
    quiet = Calibration.fit(x, 0.05 * x + 0.01 * rng.standard_normal(x.size))
    noisy = Calibration.fit(x, 0.05 * x + 0.10 * rng.standard_normal(x.size))
    assert quiet.limit_of_detection < noisy.limit_of_detection
    assert noisy.limit_of_quantification == pytest.approx(noisy.limit_of_detection * 10 / 3.3)


@pytest.mark.parametrize(
    "x, y",
    [([1, 2], [1, 2]), ([5, 5, 5], [1, 2, 3]), ([0, 10, 20], [3, 2, 1])],
)
def test_rejects_bad_standards(x, y):
    with pytest.raises(ValueError):
        Calibration.fit(x, y)
