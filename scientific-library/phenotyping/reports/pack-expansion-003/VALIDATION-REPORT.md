# PACK-EXPAND-003 validation report

All commands run on `main` after the three crop commits (final pack state at
quinoa commit `7818f2a`, plus the consolidation test file). Actual output
recorded verbatim (tail lines); full runs exit 0.

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
(exit 0)
```

Run after every crop commit (barley, oat, quinoa) — PASS each time, before pushing.

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 91 tests — OK
(includes 6 new tests in test_pack_expand_003.py; Wave-2 baseline was 85)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK): wheat-co321 5, planteome-releases
14, crop-ontology-workbooks (registry) 5, maize-co322 5, cotton-co358 14,
sainfoin-co369 3.

## New test file: validation/test_pack_expand_003.py (6 tests)

- `test_counts_and_id_continuity` — barley 36 rec/9 traits, oat 64/16,
  quinoa 64/16; ID suffixes exactly 1..N; baseline register agrees; report
  counts and locks match file hashes.
- `test_v1_identity_vs_wave4_and_no_duplicates` — live v1 (id,version) sets
  equal Wave-4 matrix rows; local_codes unique and disjoint from v1 codes.
- `test_preexisting_content_unchanged` — all 48 pre-existing v1 files hash
  to their lock values at start commit `ea98c09`.
- `test_new_records_sound` — new records: candidate, no review/approval
  fields, licence unverified/false, locator carries descriptor/characteristic
  token + source SHA (barley ff632a9c…, oat 6ac996e9…, quinoa ec435f5a…),
  refs resolve, categorical scales have allowed_values, numeric scales units.
- `test_barley_bounded_by_booklet` — barley trait slugs are exactly the 9
  state-bearing key-booklet descriptors (4 v1 + 5 new); no invented
  heading-time trait.
- `test_oat_grouped_scales_not_numeric` — every new oat scale is
  ordinal/nominal with allowed_values and no cm/days unit (UPOV grouped
  states never converted).

## Source SHA re-verification (2026-12-14, this wave)

| Source | Bytes | SHA-256 recomputed | Pack locator | Result |
|---|---|---|---|---|
| barley key descriptors (corrected handle 10568/73325 bitstream) | 53895 | ff632a9cafda895eb7d71ca0e7c10323a2af7300ec5b0ba9366291ad2c0ab8ee | same | MATCH |
| oat UPOV TG/20/11 | 930269 | 6ac996e932121334a19803f218c9ff6003ed2a772fcd58d47b70aeb71c766db4 | same | MATCH |
| quinoa IPGRI descriptors | 882913 | ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d | same | MATCH |

Descriptor states, stages and sampling were re-read from the re-fetched PDFs
(barley printed pp.1–2; oat TG Table printed pp.9–14 + Explanations pp.15–19;
quinoa Characterization printed pp.28–36 + Evaluation p.37) before encoding.

## GitHub Actions

Final-SHA Actions result is recorded in the mission chat handoff (this
consolidation commit is pushed last; check the `main` run for its SHA).
