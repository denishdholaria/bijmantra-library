# PACK-EXPAND-013 validation report (cassava Fukuda completion)

Commands run on `main` after the cassava commit (`dce2614`) and consolidation
tests. Actual output recorded verbatim (tail lines); full runs exit 0.

## Retrieval outcome (the Wave-2 blocker, resolved with caveat)

Wave 2 bounded cassava at 10 distinct slugs because Fukuda et al. 2010
(CGSpace 10568/88053) could not be re-fetched (Limited Access). Re-verified
2026-12-16: CGSpace item still lists `Limited Access`, exposes no ORIGINAL
bitstream bundle via the API, and the handle landing page confirms embargo.
However, the identical PDF is openly hosted by CassavaBase
(`cassavabase.org/static_content/Fukuda_et_al_2010.pdf`) and its SHA-256
(`314c5aec…`) matches the pack's existing Fukuda locators exactly — same
file instance. This wave read that open copy directly; every new locator
discloses the retrieval route. No new pack source was added (source 2 is
the same publication).

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural approval.
(exit 0)
```

Run before/after the cassava commit — PASS both times.

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 137 tests — OK
(includes 4 new tests in test_pack_expand_013.py; Wave-12 baseline was 133)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK): wheat-co321 5, planteome-releases
14, crop-ontology-workbooks (registry) 5, maize-co322 5, cotton-co358 17,
sainfoin-co369 3, plant-003-mapping-audit 4. Wave-2 suite passes with its
cassava scoping (below).

## Wave-2 test adjustment (transparent, committed with the cassava commit)

`test_pack_expand_002.py` cassava assertions were scoped to pre-Wave-13
records (suffix ≤ 43 in counts; suffix > 43 excluded from Wave-2
new-records soundness). SG-derivation and lock assertions unchanged.

## New test file: validation/test_pack_expand_013.py (4 tests)

- `test_counts_and_id_continuity` — 75 records / 16 slugs / 18 trait records;
  new suffixes exactly 44–67; locks match.
- `test_prewave13_traits_known` — every pre-Wave-13 trait is in Wave-4
  matrix, a v2 chain record, or a post-Wave-4 addition.
- `test_preexisting_content_unchanged` — all 51 record files at start commit
  `38153b6` hash to embedded locks.
- `test_new_records_sound` — candidate, source 2 linkage, licence
  unverified/false, Fukuda SHA + CassavaBase route disclosed in every
  locator, descriptor tokens present, refs resolve, scale values/units.

## Source SHA re-verification (2026-12-16, this wave)

| Source | Bytes | SHA-256 recomputed | Result |
|---|---|---|---|
| Key booklet (source 1, CGSpace 10568/73327) | 52000 | f93780e1b6ec297a2b7821fd5e522170b2c993aeca80d3b962cfba4822bce759 | MATCH with pack locators |
| Fukuda et al. 2010 via CassavaBase (source 2 publication; CGSpace Limited Access) | 1061246 | 314c5aecdf71c8261afde3adfb83ecd2b0d4b775430de9e6d8159a49ef67ffe1 | MATCH with pack locators |

## GitHub Actions

Final-SHA result recorded in chat handoff (consolidation pushed last).
