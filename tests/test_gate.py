import pytest

from leadtest.gate import repeatability, week6_gate


def test_cv():
    r = repeatability([9, 10, 11])
    assert r.mean == pytest.approx(10)
    assert r.cv == pytest.approx(0.1)


def test_go_and_stop():
    good = [9.5, 10.2, 10.0, 9.8, 10.4, 9.9, 10.1, 10.3, 9.7, 10.0]
    assert week6_gate(good, all_peaks_found=True)[0]
    assert not week6_gate(good[:5], all_peaks_found=True)[0]
    assert not week6_gate(good, all_peaks_found=False)[0]
    ok, msg = week6_gate([5, 15] * 5, all_peaks_found=True)
    assert not ok and "CV" in msg
