# PACK-EXPAND-004 validation report

All commands run on `main` after the seven crop commits (final pack state at
woody-plant commit `44504a0`, plus the consolidation test file). Actual
output recorded verbatim (tail lines); full runs exit 0.

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
(exit 0)
```

Run after every crop commit (apple, strawberry, banana, grape, blueberry,
coconut, woody-plant) — PASS each time, before pushing.

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 97 tests — OK
(includes 6 new tests in test_pack_expand_004.py; Wave-3 baseline was 91)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK): wheat-co321 5, planteome-releases
14, crop-ontology-workbooks (registry) 5, maize-co322 5, cotton-co358 14,
sainfoin-co369 3.

## New test file: validation/test_pack_expand_004.py (6 tests)

- `test_counts_and_id_continuity` — apple/strawberry/grape/blueberry/
  coconut/woody-plant 64 rec/16 traits each; banana 52/13; ID suffixes
  exactly 1..N; baseline/report/locks agree with file hashes.
- `test_v1_identity_vs_wave4_and_no_duplicates` — live v1 sets equal the
  Wave-4 matrix; local_codes unique, new codes disjoint from v1.
- `test_preexisting_content_unchanged` — all 112 pre-existing v1 files
  (16 × 7 packs) hash to their lock values at start commit `757f541`.
- `test_new_records_sound` — candidate status, no review/approval fields,
  licence unverified/false, locator descriptor/characteristic/variable
  token + source SHA per pack, refs resolve, scale sanity.
- `test_banana_bounded_by_booklet` — banana slugs are exactly the 13
  state/count-bearing key-booklet descriptors.
- `test_upov_grouped_scales_not_numeric` — new apple/strawberry UPOV
  scales all ordinal/nominal without cm/mm/days units.

## Source SHA re-verification (2026-12-14, this wave)

| Source | Bytes | SHA-256 recomputed | Pack locator | Result |
|---|---|---|---|---|
| apple UPOV TG/14/10 | 690983 | 905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16 | same | MATCH |
| strawberry UPOV TG/22/11 | 1527973 | f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f | same | MATCH |
| banana key descriptors | 89906 | 5b68698213a27ea724afdef292835b452251d57013a99545e7f41dd559719a10 | same | MATCH |
| grape IPGRI 1997 | 708312 | 9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a | same | MATCH |
| blueberry CO_371 TD v1.0 csv | 97146 | d5cffe152aea7970154f76be2a11652ff11ab94be79bf8296b74d3ef23db7f9d | same | MATCH |
| coconut key descriptors | 98484 | 066333c7cc7653b8f381396b369fda5bf3585b0a618d93868cf369a17211be11 | same | MATCH |
| woody-plant CO_357.xlsx (local workbook) | — | 396ca1e2e66667104b3be308f50ce97b03551856d2b869d80fd5dbcbd9756296 | same | MATCH |
| woody-plant portal URL fetch | 14887 | bd63e6f01905f284c567779157b499637df8de53828d4b2c6aed809ebfcf4bb9 (HTML landing) | recorded in SOURCE-FETCH-002 as HTML-vs-workbook mismatch | MATCH (as recorded) |

All states/stages/sampling re-read from the re-fetched sources before
encoding (apple TG Table + Explanations keys (a)–(f); strawberry TG Table +
keys (a)/(b)/(d); banana printed pp.1–3; grape Characterization printed
pp.21–42 with BBCH stages; blueberry TD rows; coconut printed pp.1–3 with
30-palm preamble; woody CO_357 workbook rows).

## GitHub Actions

Final-SHA Actions result is recorded in the mission chat handoff (this
consolidation commit is pushed last; check the `main` run for its SHA).
