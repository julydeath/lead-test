# Status

**Week:** 1
**Last updated:** 2026-12-16

## Done
- Analysis package `leadtest` (simulate, baseline, peak, calibration, units, week-6 gate, CSV reader, CLI), with 25 tests and CI.
- Simulated week-6 check passes (CV 5–11% across seeds at 6% strip variation). This proves the code, not the chemistry.

## Next
- [ ] Send outreach emails (drafts kept outside this public repo)
- [ ] Read Warren et al. 2026 and replace placeholders: peak window, dilution, sweep settings
- [ ] Find a host lab and an electrochemist by the end of week 3
- [ ] Do NOT buy the PalmSens dev kit; borrow the host lab's potentiostat
- [ ] Set bench targets at Indian triage levels too: 5 and 20 ug/dL in blood = 20 and 80 ug/L in the cell

## Known limits
- LOD in the demo (about 8 ug/L) comes from residual SD across 0–100 ug/L. With real data, estimate LOD from repeated blanks and low standards instead.
- Peak shapes and background are invented. Real sweeps decide everything.

## Numbers against the gate
_No real data yet._

## Funding
- CHAI and Renaissance Philanthropy: blood lead test programme; formal RFP expected Q1 2027.
