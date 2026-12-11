# Multi-crop CO ingestion — validation report

All commands run on `main` during the mission (2026-12-11); final consolidated run recorded in HANDOFF.

| Check | Result |
|---|---|
| Framework regression: generic importer vs committed CO358/CO_321/CO_322 indexes | decompressed-content identical (3/3; gzip header OS byte is Python-version dependent, caught by CI and fixed) |
| `co-ingestion/test_ingest_co.py` (regression + empty CO_369 + all-package manifest/index/registry cross-checks) | OK (3 tests, grows with matrix) |
| `validation/test_co_ingestion_packages.py` (CI integrity: workbook SHA ↔ manifest ↔ registry, index digests, approvals=false, no exact verdicts) | OK |
| `crop-ontology-workbooks/test_registry.py` (Mission 048 registry) | OK (5) |
| `validate.py` (18 packs) | PASS |
| Phenotyping suite `validation/` | OK (incl. new package test) |
| Knowledge-operations suite | OK (28) |
| CO358 suites | OK (14) |
| GitHub Actions | `co-ingestion.yml` added (framework + registry + package tests on relevant paths); `foundation-validation.yml` picks up the new validation test automatically |

Determinism: indexes are gzip with mtime=0; regeneration `--verify` compares decompressed content
(gzip header bytes vary by Python version). Enforced for new packages by manifest digest cross-checks.
Passing these checks proves source integrity/reproducibility — **not** scientific correctness of any term.
