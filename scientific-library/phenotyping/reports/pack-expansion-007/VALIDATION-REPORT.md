# PACK-EXPAND-007 validation report

All commands run on `main` after the nine crop expansion commits
(`331b084` chickpea … `83bac90` proso-millet) and the transparent
foxtail SHA correction (`8dc254e`), plus the consolidation test file.
Actual output recorded verbatim (tail lines); full runs exit 0.

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
(exit 0)
```

Run after every per-crop expansion commit and again after the foxtail
correction — PASS each time, before pushing.

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 112 tests — OK
(includes 4 new tests in test_pack_expand_007.py; Wave-6 baseline was 108)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK): wheat-co321 5, planteome-releases
14, crop-ontology-workbooks (registry) 5, maize-co322 5, cotton-co358 17
(3 more than Wave-6 baseline — CO358-004 PR #64 merged since), sainfoin-co369 3,
plant-003-mapping-audit 4.

## New test file: validation/test_pack_expand_007.py (4 tests)

- `test_counts_and_id_continuity` — every pack 64 records / 16 distinct
  trait slugs; IDs exactly 1..64 continuing each pack's own prefix;
  baseline/report/locks agree with file hashes.
- `test_v1_identity_vs_wave4_and_no_duplicates` — these Mission-era thin
  packs have no Wave-4 matrix rows (asserted count fallback: pre-existing
  record count equals baseline `before_records`); (id, version) pairs and
  local_codes unique and disjoint from v1 codes.
- `test_preexisting_content_unchanged` — every pre-existing record file
  hashes to its lock value at start commit `66e7cd1` (embedded table);
  this is the v1 content-integrity proof for thin packs.
- `test_new_records_sound` — candidate, no review/approval, licence
  unverified/false, descriptor token (or `characteristic`/`char.` for
  Indian mustard DUS) + recomputed source SHA-256 in every locator,
  variable refs resolve, ordinal/nominal scales carry allowed values and
  numeric scales carry units (this run of the SHA re-check caught a
  one-hex-digit transcription error in the foxtail locators — corrected
  transparently in `8dc254e`, see HANDOFF).

## Source SHA re-verification (2026-12-14, this wave)

Each pack's already-registered source was re-fetched; SHA-256 computed on
the retrieved bytes (thin-pack source files predate the SHA-locator
convention, so new locators embed the computed SHA). Recomputed again
from the retained downloads at consolidation:

| Source | Bytes | SHA-256 recomputed | Pack locator | Result |
|---|---|---|---|---|
| Chickpea key descriptors (CGSpace 10568/73371) | 119242 | ecedfcf9f0978ba8abd1bcca2d540a21b0f3f0e37093234f2752317923d044d3 | same | MATCH |
| Sesame IPGRI descriptors (CGSpace 10568/72609) | 591629 | b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9 | same | MATCH |
| Indian mustard PPV&FRA DUS guideline | 2703742 | 1658b374e02905a80c988e011f9f7bcffb5dca4c8fab99cd2d651a15fff51b9e | same | MATCH |
| Barnyard millet IBPGR descriptors (CGSpace 10568/72873) | 234356 | 86aefec5c0719ac310dec55cd5b35912b5c3c0a4e1f0d5373d918ac172d6895a | same | MATCH |
| Foxtail millet key descriptors 2023 (ICRISAT OAR 12649) | 1746348 | a9bfbf8ea1874017f2d2fb8da2ed9429bb2b988d4b05af6ba28d0ff4fd06a5cf | corrected in `8dc254e` (was `…ed9529…`, one hex digit) | MATCH after correction |
| Soybean IBPGR descriptors 1984 (CGSpace 10568/72944, scanned) | 362171 | cbfd0951074b94fe8e6ae71f5418ddaf2c733c0b62e753f0402257d6cdbf0aa6 | same | MATCH |
| Kodo millet IBPGR descriptors 1983 (CGSpace 10568/73434, scanned) | 4410526 | 4813027ee68be3d393af2ca1f4a7c5fc77a93c1e0822dbad4331233fe20d9b26 | same | MATCH |
| Panicum descriptors 1985 (CGSpace 10568/73380, scanned; shared little/proso) | 3058511 | 1e158445826b5b5098008981c600f2fa9cdce86244445b14f6c4e77e647ce652 | same (both packs) | MATCH |

Scanned PDFs (soybean, kodo, Panicum 1985) have no text layer; descriptor
texts were read from rendered page images and printed pagination is cited
in every locator.

## GitHub Actions

Final-SHA Actions result is recorded in the mission chat handoff (this
consolidation commit is pushed last; check the `main` run for its SHA).
