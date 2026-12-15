# PACK-EXPAND-010 validation report (Phase C-2)

All commands run on `main` after the four crop commits (`9401664` rice …
`c8bcba2` wheat) and consolidation tests. Actual output recorded verbatim
(tail lines); full runs exit 0.

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
(exit 0)
```

Run after every per-crop commit — PASS each time, before pushing.

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 125 tests — OK
(includes 4 new tests in test_pack_expand_010.py; Wave-9 baseline was 121)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK): wheat-co321 5, planteome-releases
14, crop-ontology-workbooks (registry) 5, maize-co322 5, cotton-co358 17,
sainfoin-co369 3, plant-003-mapping-audit 4.

## Prior-wave test scoping (transparent)

Wave-10 additions to rice/sorghum/pigeonpea/wheat required era scoping in
`test_pack_expand_008.py` (exclude PACK-EXPAND-010 records; Wave-9 exclusion
already present) and `test_pack_expand_009.py` (exclude PACK-EXPAND-010
records; records_candidate checked against live manifest total). No
assertion for pre-Wave-10 records was weakened: lock hashes, audit
coverage, and suffix contiguity for their own eras are still asserted
exactly, and all three era suites pass (008: 5, 009: 4, 010: 4).

## New test file: validation/test_pack_expand_010.py (4 tests)

- `test_counts_and_id_continuity` — baseline/manifest/report/locks agree;
  new suffixes exactly the contiguous range after each pack's pre-Wave-10
  maximum; new local_codes disjoint from pre-existing codes.
- `test_prewave10_traits_audited_or_prior_wave` — every pre-Wave-10 trait
  record is in the Wave-8 claim audit or marked PACK-EXPAND-008/009.
- `test_preexisting_content_unchanged` — every record file at start commit
  `a8b4979` hashes to its embedded lock value.
- `test_new_records_sound` — candidate, no review/approval, licence
  unverified/false, locator protocol token + recomputed source SHA-256,
  refs resolve, numeric scales carry units, ordinal scales carry values.

## Source SHA re-verification (2026-12-15, this wave)

Retained downloads from Waves 8–9 re-hashed at consolidation; all MATCH
pack locators (no new retrieval needed this wave except re-reading
already-downloaded manuals/bulletin):

| Source | Bytes | SHA-256 recomputed | Result |
|---|---|---|---|
| Rice SES 5th ed. (rice source 1) | 1133079 | 1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002 | MATCH |
| Sorghum insect screening manual 1992 (source 2) | 3208100 | b0a65facddd5cd86109a27a8cce0dc89a314eb9e64386f11eb9e1895e991f585 | MATCH |
| Pigeonpea diseases bulletin 1981, scanned (source 6) | 2541351 | f24d77eb704a433f545cec4e2d4f22ea6434c63d9c2381e1cf12ec76ad34e312 | MATCH |
| Wheat CIMMYT field guide 2012 (source 1) | 4454908 | c7eddc010fb2f8631a45d093cfb01e24d384c0ffa219c2b5b5916205c7dcf8f9 | MATCH |

Deferred with reason: groundnut GRD incidence % — Frontiers 2022
Equation 1 is image-rendered in publisher HTML; formula/numerator could
not be text-verified, so no incidence trait was encoded (gap recorded in
generator DROPPED + crop report).

## GitHub Actions

Final-SHA Actions result is recorded in the mission chat handoff (this
consolidation commit is pushed last; check the `main` run for its SHA).
Intermediate per-crop runs are expected red on the unscoped Wave-9 test
until this consolidation lands (same pattern disclosed in Wave 9).
