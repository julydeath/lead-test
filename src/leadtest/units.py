"""Unit conversions between blood and the measurement cell.

The default dilution follows the Maryland prototype (Warren et al., 2026):
50 uL of blood into 75 uL of acid, a factor of 125/50 = 2.5.
NEEDS EXPERT CHECK against the host lab's own sample preparation.
"""

DEFAULT_DILUTION = 2.5
"""Total volume over blood volume. 50 uL blood + 75 uL acid -> 2.5."""

UG_PER_L_PER_UG_PER_DL = 10.0
"""1 ug/dL = 10 ug/L."""


def blood_to_cell(blood_ug_dl: float, dilution: float = DEFAULT_DILUTION) -> float:
    """Blood lead (ug/dL) -> lead concentration in the measurement cell (ug/L)."""
    _check_dilution(dilution)
    return blood_ug_dl * UG_PER_L_PER_UG_PER_DL / dilution


def cell_to_blood(cell_ug_l: float, dilution: float = DEFAULT_DILUTION) -> float:
    """Lead concentration in the measurement cell (ug/L) -> blood lead (ug/dL)."""
    _check_dilution(dilution)
    return cell_ug_l * dilution / UG_PER_L_PER_UG_PER_DL


def _check_dilution(dilution: float) -> None:
    if dilution < 1:
        raise ValueError("dilution factor must be >= 1")
