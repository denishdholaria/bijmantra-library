# Mission 034 — Validation Evidence (executed on disposable 18-crop tree)

| Check | Command | Result |
|---|---|---|
| Phenotyping validator (final tree) | `python scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 fixtures, 2 synthetic, 18 packs, 9 mutations |
| Validator per merge stage | same, after each of 8 merges | PASS at 11,12,13,14,15,16,17,18 packs |
| Phenotyping unit tests | `python -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py' -v` | **30 tests OK** (exit 0) |
| Global identity/lock audit | manifest walk (script output in GLOBAL-RECORD-INTEGRITY.json) | 619 unique (id,version), 0 dups, 0 lock mismatches, all candidate |
| BTO-002 contract validator | `python …/bayesian-optimisation/validation/validate_bto002.py` | **PASS** (18 adversarial rejected) |
| BTO regression tests | `python -m unittest discover -s scientific-library/bayesian-optimisation/tests` | **64 tests OK** |
| GSS structural check | JSON parse of all `seed-standards/**/*.json` | 0 failures / 239 files (no GSS validator exists — none invented) |
| Scope | `git status`/worktree cleanup | Disposable tree discarded; no source records/locks/validators modified |

Environment: Python 3.13.5 local venv, pinned `jsonschema==4.23.0` + BTO prototype requirements (CI pins 3.11).
