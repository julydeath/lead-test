import numpy as np
import pytest

from leadtest.peaks import measure_peak
from leadtest.simulate import simulate_sweep


def test_height_tracks_known_lead():
    rng = np.random.default_rng(0)
    r = measure_peak(simulate_sweep(50, rng=rng, noise_ua=0.005))
    assert r.found
    assert r.potential_v == pytest.approx(-0.50, abs=0.01)
    assert r.height_ua == pytest.approx(50 * 0.05, rel=0.05)


def test_blank_has_no_peak():
    rng = np.random.default_rng(1)
    assert not measure_peak(simulate_sweep(0, rng=rng)).found


def test_cadmium_outside_window_is_ignored():
    rng = np.random.default_rng(2)
    clean = measure_peak(simulate_sweep(20, rng=rng, noise_ua=0.005))
    rng = np.random.default_rng(2)
    mixed = measure_peak(simulate_sweep(20, rng=rng, noise_ua=0.005, cadmium_ug_l=50))
    assert mixed.height_ua == pytest.approx(clean.height_ua, rel=0.05)


def test_window_without_data_raises():
    with pytest.raises(ValueError):
        measure_peak(simulate_sweep(10), window_v=(0.1, 0.2))


def test_no_false_peaks_across_many_blanks():
    rng = np.random.default_rng(10)
    false_hits = sum(measure_peak(simulate_sweep(0, rng=rng)).found for _ in range(200))
    assert false_hits <= 2


def test_low_level_peak_is_found():
    rng = np.random.default_rng(11)
    hits = sum(measure_peak(simulate_sweep(5, rng=rng)).found for _ in range(50))
    assert hits == 50
