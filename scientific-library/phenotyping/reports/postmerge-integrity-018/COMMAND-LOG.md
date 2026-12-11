# Mission 018 — Executed command log (actual merged tree)

Base: `origin/main` = `8259a47ceeddcd8b79dc4f41644a4c960d8be255` (tree `8ea01a34de7182f3026da3516f454f5d5ce928a8`, 1253 files).
Planning baseline `9a0274c` + plan merge PR #35 (`7353a5c`) = current main. Zero open PRs at preflight; no 018–033 branches/paths existed.
Python 3.13.5 locally (CI pins 3.11); pinned `jsonschema==4.23.0` in a venv — no dependency upgrades.

| # | Command | Result |
|---|---|---|
| 1 | `python scientific-library/phenotyping/validation/validate.py` | exit 0 — `PASS: 20 locked scientific fixtures, 2 synthetic examples, 10 independent candidate packs, 9 legacy mutations` |
| 2 | `python -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py' -v` | exit 0 — 30 tests OK |
| 3 | `python scientific-library/bayesian-optimisation/validation/validate_bto002.py` | exit 0 — PASS valid synthetic contract; 18 adversarial mutations rejected |
| 4 | `python -m unittest discover -s scientific-library/bayesian-optimisation/tests -v` (BTO prototype pinned reqs) | exit 0 — 64 tests OK (test_bto003/005/005_reference/006/006_integration) |
| 5 | `python .../postmerge-integrity-018/check_postmerge.py --out INVENTORY.json` | exit 0 — 0 defects (see REPORT.md) |
| 6 | BTO-005/BTO-006 benchmark scripts (`run_bto005.py`, `run_bto006.py`) | NOT_EXECUTED — synthetic numerical reruns; unit suites 3/4 already exercise those modules. Recorded honestly, not claimed. |
| 7 | GSS dedicated validator | NOT_EXECUTED (none exists) — structural JSON-parse check substituted (44/44 parse, 239 files, 0 `.py` under seed-standards/) |

Finger-millet historical-lock comparison (shell, recorded): current locks vs
`origin/research/finger-millet-scientific-knowledge-011`: 57 common entries, **0 changed hashes**, 14 added by 013.
Vs `origin/research/finger-millet-scientific-corrections-013`: 71/71 identical.
