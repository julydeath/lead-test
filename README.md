# Lead test (lead-test)

A reader and a printed strip that measure lead in a fingerprick of blood by anodic stripping voltammetry.

Part of a six-week trial run (from 13 Dec 2026) with three other projects. At week 6, keep Laser Eye plus at most two of the health projects.

| | |
|---|---|
| **Week-6 go gate** | Clear peak at 10 µg/L in buffer; ten strips within 15%; a host lab and an electrochemist signed on; a reply from the prize fund or a health agency |
| **Stop if** | No host lab by week 3; no peak below 50 µg/L |
| **Outside help needed** | Electrochemist with a lab and fume hood (by week 3) |

## Analysis code

`src/leadtest/` turns a stripping sweep into a lead number:

| Module | Job |
|---|---|
| `simulate.py` | Fake sweeps, so the code is tested before any lab day |
| `baseline.py` | Removes the sloping background (asymmetric least squares) |
| `peaks.py` | Finds the lead peak and decides whether it is real |
| `calibration.py` | Fits standards, converts peak height to ug/L, gives LOD and LOQ |
| `units.py` | Converts between blood (ug/dL) and the cell (ug/L) |
| `gate.py` | The week-6 check: ten strips at 10 ug/L within 15% |
| `io.py` | Reads CSV sweeps exported from a potentiostat |

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
pytest -q              # run the tests
leadtest demo          # simulated calibration and week-6 check
leadtest peak a.csv    # measure the lead peak in real sweeps
```

Every default (peak window, dilution, simulated shapes) is a placeholder,
marked NEEDS EXPERT CHECK in the code, until the host lab's first real sweeps.

## Docs
- `docs/research.md`: how it works, parts list, papers and videos
- `docs/safety.md`: safety rules (read these first)
- `STATUS.md`: where things stand now

> Research prototype. Not a medical device, and not for diagnosing anyone.
