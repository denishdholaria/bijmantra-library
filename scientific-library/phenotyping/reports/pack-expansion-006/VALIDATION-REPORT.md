# PACK-EXPAND-006 validation report

All commands run on `main` after the sugar-kelp commits (`c69a9da` expansion
+ `5f742b0` unit correction), plus the consolidation test file. Actual output
recorded verbatim (tail lines); full runs exit 0.

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
(exit 0)
```

Run after the sugar-kelp expansion commit and again after the unit
correction — PASS both times, before pushing.

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 108 tests — OK
(includes 5 new tests in test_pack_expand_006.py; Wave-5 baseline was 103)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK): wheat-co321 5, planteome-releases
14, crop-ontology-workbooks (registry) 5, maize-co322 5, cotton-co358 14,
sainfoin-co369 3.

## New test file: validation/test_pack_expand_006.py (5 tests)

- `test_counts_and_id_continuity` — 64 records / 16 traits; IDs exactly
  1..64; baseline/report/locks agree with file hashes.
- `test_v1_identity_vs_wave4_and_no_duplicates` — live v1 sets equal the
  Wave-4 matrix; local_codes unique and disjoint from v1 codes.
- `test_preexisting_content_unchanged` — all 16 v1 files hash to their lock
  values at start commit `697c278`.
- `test_no_obsolete_variables_encoded` — no new record's locator/label/
  definition references any of the 10 Obsolete TD variable IDs (growth-stage
  variants excluded by design).
- `test_new_records_sound` — candidate, no review/approval, licence
  unverified/false, CO_360 variable token + TD SHA in every locator, refs
  resolve, numeric scales carry units (this assertion caught a missing-unit
  defect in the first expansion commit — corrected transparently in
  `5f742b0`, see HANDOFF).

## Source SHA re-verification (2026-12-14, this wave)

| Source | Bytes | SHA-256 recomputed | Pack locator | Result |
|---|---|---|---|---|
| Sugar Kelp CO_360 TD upstream HEAD csv | 29091 | bf4ccc240dbe87fef98c181796fac913de27aba55d306e22ff97ca4af376bbb2 | same (retrieved 2026-12-12) | MATCH |

TD rows (variable/trait/method/scale IDs, statuses, categories, formulas)
re-read from the re-fetched file before encoding; Obsolete-flagged rows
excluded throughout.

## GitHub Actions

Final-SHA Actions result is recorded in the mission chat handoff (this
consolidation commit is pushed last; check the `main` run for its SHA).
