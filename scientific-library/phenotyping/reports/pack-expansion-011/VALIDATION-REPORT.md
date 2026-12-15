# PACK-EXPAND-011 validation report (barley full-manual completion)

Commands run on `main` after the barley commit (`40de882`) and consolidation
tests. Actual output recorded verbatim (tail lines); full runs exit 0.

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
(exit 0)
```

Run before/after the barley commit — PASS both times.

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 129 tests — OK
(includes 4 new tests in test_pack_expand_011.py; Wave-10 baseline was 125)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK): wheat-co321 5, planteome-releases
14, crop-ontology-workbooks (registry) 5, maize-co322 5, cotton-co358 17,
sainfoin-co369 3, plant-003-mapping-audit 4. Wave-3 suite passes with its
barley scoping (below).

## Wave-3 test adjustment (transparent, committed with the barley commit)

`test_pack_expand_003.py` barley assertions were scoped to pre-Wave-11
records (suffix ≤ 36) and `test_barley_bounded_by_booklet` was superseded by
`test_barley_booklet_slugs_retained` (booklet 9 slugs retained; heading time
now sourced from manual descriptor 7.2.2). No Wave-3 assertion for booklet-era
records was weakened (locks, Wave-4 identity, counts all still asserted).

## New test file: validation/test_pack_expand_011.py (4 tests)

- `test_counts_and_id_continuity` — 64 records / 16 slugs; new suffixes exactly
  37–64; heading-time unresolved item removed from pack report; locks match.
- `test_prewave11_traits_in_wave4_or_wave3` — every pre-Wave-11 trait is in
  the Wave-4 matrix (original 4) or a Wave-3 addition (suffix > 16).
- `test_preexisting_content_unchanged` — all 36 record files at start commit
  `7d5441f` hash to embedded locks.
- `test_new_records_sound_and_new_source` — exactly 2 sources; new source is
  the 1994 manual with matching SHA-256, unverified/false; key-booklet source
  locator still carries its verified SHA; new locators carry descriptor 7.x
  tokens + manual SHA; refs resolve; scale units/values present.

## Source SHA re-verification (2026-12-15, this wave)

| Source | Bytes | SHA-256 recomputed | Result |
|---|---|---|---|
| Key booklet (pack source 1, CGSpace 10568/73325) | 53895 | ff632a9cafda895eb7d71ca0e7c10323a2af7300ec5b0ba9366291ad2c0ab8ee | MATCH with pack locators |
| IPGRI Descriptors for Barley 1994, scanned (NEW source 2) | 1278181 | c921fa2d25e4d1be3f98d8afd4aff40b1e6530427ba89619b7cfc24d68fa9b65 | MATCH (new locators) |

Scanned manual read via rendered page images (printed pp. 29–38 cited).
CO_323 candidate check: no trait-name resolution in local index for new
concepts — none asserted, recorded per concept.

## GitHub Actions

Final-SHA result recorded in chat handoff (consolidation pushed last).
