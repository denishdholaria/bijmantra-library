# PACK-EXPAND-014 validation report (little-millet retrieval + coverage audit)

Commands run on `main` after the little-millet source closure and coverage
audit generation. Actual output recorded verbatim (tail lines); full runs exit 0.

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
(exit 0)
```

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 140 tests — OK
(includes 3 new tests in test_pack_expand_014.py; Wave-13 baseline was 137)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK): wheat-co321 5, planteome-releases
14, crop-ontology-workbooks (registry) 5, maize-co322 5, cotton-co358 17,
sainfoin-co369 3, plant-003-mapping-audit 4.

## New test file: validation/test_pack_expand_014.py (3 tests)

- `test_little_source_sha_closed` — source 1 sha256 field + locator/note
  present, licence unverified/false, report note appended, day-zero
  unresolved retained.
- `test_little_records_unchanged` — all 64 record files hash to locks at
  start commit `3a5836e` (embedded table); manifest/locks agree.
- `test_coverage_audit_matches_live` — COVERAGE-AUDIT-014.json covers all
  45 packs and its distinct-slug/trait-record/total counts match live
  manifests exactly; below-16 set is exactly common-bean/cowpea/faba-bean.

## Programme coverage audit (summary; full data in COVERAGE-AUDIT-014.json)

- 45 packs live. Distinct trait slugs: 42 packs at ≥16 (most exactly 16;
  deep packs higher: rice 32, finger-millet 30, sorghum 29, pearl-millet 26,
  cotton 25, pigeonpea 20, groundnut/maize/wheat 17).
- Below 16: common-bean 12, cowpea 14, faba-bean 15 — Wave-1 booklet bounds
  (key booklets carry fewer state-bearing descriptors; full manuals exist
  upstream, the same completion pattern as barley/banana/cassava).
- Heuristic domain pack-counts (indicative keyword method, roadmap §1):
  MOR 44, PHE 42, YLD 28, REP 23, ROT 16, HAR 14, QUA 13, GER 12, PHY 11,
  BIOt 10, ABI 9, BIO/NUT 4 each, POST/SPE 3 each. Gaps are concentrated in
  postharvest, nutrient, biomass and abiotic/biotic stress — largely because
  descriptor manuals list reactions without prescribed scales (recorded gaps
  per Phase C rule) and because stress protocols are retrieval-blocked
  (maize) or lab-assay based (deferred).

## GitHub Actions

Final-SHA result recorded in chat handoff (consolidation pushed last).
