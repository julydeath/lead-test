import pytest

from leadtest.units import blood_to_cell, cell_to_blood


def test_reference_level_matches_brief():
    # 3.5 ug/dL in blood, diluted 2.5x, is 14 ug/L in the cell.
    assert blood_to_cell(3.5) == pytest.approx(14.0)


def test_round_trip():
    assert cell_to_blood(blood_to_cell(12.3, 3.0), 3.0) == pytest.approx(12.3)


def test_rejects_dilution_below_one():
    with pytest.raises(ValueError):
        blood_to_cell(5.0, dilution=0.5)
