import numpy as np
import pytest

from leadtest.voltammogram import Voltammogram


def test_sorts_by_potential():
    v = np.linspace(0, -1, 20)
    sweep = Voltammogram(v, np.arange(20.0))
    assert np.all(np.diff(sweep.potential_v) > 0)
    assert sweep.current_ua[0] == 19.0


@pytest.mark.parametrize(
    "v, i",
    [
        (np.zeros(20), np.zeros(19)),
        (np.zeros(5), np.zeros(5)),
        (np.r_[np.zeros(19), np.nan], np.zeros(20)),
    ],
)
def test_rejects_bad_input(v, i):
    with pytest.raises(ValueError):
        Voltammogram(v, i)
