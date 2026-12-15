# PACK-EXPAND-012 validation report (banana full-manual completion)

Commands run on `main` after the banana commit (`e703cda`) and consolidation
tests. Actual output recorded verbatim (tail lines); full runs exit 0.

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
(exit 0)
```

Run before/after the banana commit — PASS both times.

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 133 tests — OK
(includes 4 new tests in test_pack_expand_012.py; Wave-11 baseline was 129)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK): wheat-co321 5, planteome-releases
14, crop-ontology-workbooks (registry) 5, maize-co322 5, cotton-co358 17,
sainfoin-co369 3, plant-003-mapping-audit 4. Wave-4 suite passes with its
banana scoping (below).

## Wave-4 test adjustment (transparent, committed with the banana commit)

`test_pack_expand_004.py` banana assertions were scoped to pre-Wave-12
records (suffix ≤ 52) and `test_banana_bounded_by_booklet` was superseded by
`test_banana_booklet_slugs_retained` (booklet 13 slugs retained; manual
additions verified). No Wave-4 assertion for booklet-era records weakened.

## New test file: validation/test_pack_expand_012.py (4 tests)

- `test_counts_and_id_continuity` — 64 records / 16 slugs; new suffixes exactly
  53–64; locks match file hashes.
- `test_prewave12_traits_in_wave4_or_wave4wave` — every pre-Wave-12 trait is
  in the Wave-4 matrix (original 4) or a Wave-4-wave addition (suffix > 16).
- `test_preexisting_content_unchanged` — all 52 record files at start commit
  `4aac59d` hash to embedded locks.
- `test_new_records_sound_and_new_source` — exactly 2 sources; new source is
  the 1996 manual with matching SHA-256, unverified/false; key-booklet locator
  still carries its verified SHA; new locators carry descriptor 6.x tokens +
  manual SHA; refs resolve; scale values/units present.

## Source SHA re-verification (2026-12-15, this wave)

| Source | Bytes | SHA-256 recomputed | Result |
|---|---|---|---|
| Key booklet (pack source 1, CGSpace 10568/73350) | 89906 | 5b68698213a27ea724afdef292835b452251d57013a99545e7f41dd559719a10 | MATCH with pack locators |
| Descriptors for banana 1996 (NEW source 2) | 386556 | ddf54efc27a3945a7e2900b60c0b32e581c56837b080aadeac7bce2e25cb1f1c | MATCH (new locators) |

Manual has a text layer; descriptor texts read directly (printed pp. 24–28
cited). CO_325 candidate check: no trait-name resolution in local index for
new concepts — none asserted, recorded per concept.

## GitHub Actions

Final-SHA result recorded in chat handoff (consolidation pushed last).
