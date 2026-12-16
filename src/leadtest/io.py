"""Read sweeps exported by a potentiostat as text."""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from leadtest.voltammogram import Voltammogram


def read_sweep(
    path: str | Path,
    potential_col: int = 0,
    current_col: int = 1,
    current_scale: float = 1.0,
) -> Voltammogram:
    """Read a two-column CSV (comma, semicolon or tab separated).

    Rows that are not numbers (headers, notes) are skipped. Set
    ``current_scale`` to convert the file's current unit to microamps,
    e.g. 1e6 if the file is in amps.
    """
    text = Path(path).read_text(encoding="utf-8-sig")
    dialect = csv.Sniffer().sniff(text[:2048], delimiters=",;\t")
    v, i = [], []
    for row in csv.reader(text.splitlines(), dialect):
        try:
            v.append(float(row[potential_col]))
            i.append(float(row[current_col]) * current_scale)
        except (ValueError, IndexError):
            continue
    if not v:
        raise ValueError(f"no numeric rows found in {path}")
    return Voltammogram(potential_v=np.array(v), current_ua=np.array(i))
