# Lead test: context for Claude

A reader and a printed strip that measure lead in a fingerprick of blood by anodic stripping voltammetry.

**Week-6 go gate:** Clear peak at 10 µg/L in buffer; ten strips within 15%; a host lab and an electrochemist signed on; a reply from the prize fund or a health agency
**Stop rule:** No host lab by week 3; no peak below 50 µg/L
**Outside help needed:** Electrochemist with a lab and fume hood (by week 3)

## Rules for Claude in this repo
- Read `docs/research.md` and `STATUS.md` before proposing work.
- **Simulate first**: write analysis code against simulated or public data before hardware exists.
- Never present circuit values, chemical amounts or safety advice as final. Mark them "needs expert check" until the named expert has reviewed them (this includes the build brief).
- Follow `docs/safety.md` without exception. A prototype reading is never a health result.
- Code: Python 3.11+, NumPy/SciPy, tests in `tests/` with pytest. Keep raw data out of git (`data/raw/`).
- Keep `STATUS.md` current: what was done, the latest numbers against the week-6 gate, and the next step. Update it at the end of every session, because the owner switches between machines.
- Sibling projects: liver scanner and foot scanner (separate, not in this repo). Laser Eye is separate, with its own master plan.
- **This repo is public.** Never commit blood-sample data linked to a person, names, contact details, host-lab or expert names, or money and grant details.
