"""Analysis code for a low-cost blood lead test.

Turns square-wave anodic stripping voltammetry (SWASV) curves into lead
concentrations: baseline removal, peak measurement, calibration and the
repeatability checks used by the week-6 gate.

Research prototype only. A reading from this code is never a health result.
"""

from leadtest.baseline import als_baseline
from leadtest.calibration import Calibration
from leadtest.peaks import PeakResult, measure_peak
from leadtest.voltammogram import Voltammogram

__all__ = ["Calibration", "PeakResult", "Voltammogram", "als_baseline", "measure_peak"]
__version__ = "0.1.0"
