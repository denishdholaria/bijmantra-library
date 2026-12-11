# Crop Ontology workbook registry — all 38 supplied files (Mission 048)

Deterministic verification registry for `resources/CO_*.xlsx` (files stay outside the repo).
Start with `VERIFICATION-REPORT.md`; machine data in `WORKBOOK-REGISTRY.json`.

- Regenerate/verify (needs a `resources/`-equivalent directory of the byte-matching workbooks):
  `python3 verify_workbooks.py <dir>` / `--verify`
- Offline tests (no workbooks needed): `python3 -m unittest -v test_registry`
- Per-ontology intakes already following this pattern: `../cotton-co358/` (CO358-001/003),
  `../wheat-co321/`, `../maize-co322/` (Mission 047, PR #61). This registry supersedes their
  “exact release unverified” notes with: single 2025-04-10 openpyxl export provenance,
  upstream repo/release observations, and honest `not_verifiable` byte-match verdicts.
- No approvals anywhere: scientific/terminology/rights/publication all remain `false` pending stewards/reviewers.
