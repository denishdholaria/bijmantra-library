# PACK-EXPAND-015 validation report (legume completions)

Commands run on branch `research/pack-expand-015-legume-completions` after the
three pack expansions and the mission test were written. Outputs below are the
actual tail lines from the final run; every command exited 0.

## Repository validator

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
```

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 146 tests — OK
(140 before this mission; +6 in test_pack_expand_015.py; two earlier
snapshot tests were relaxed to append-only growth — see below)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

No GSS or BTO validation was run: this branch intentionally changes only
phenotyping crop packs, and the GSS mission validators' scope guards fail on
any out-of-mission path by design. No file under `scientific-library/seed-standards/`,
`scientific-library/bayesian-optimisation/`, `AuMatiKaya/`, `Bijmantra-Cellular/`,
`bijmantraOrg/`, `Ambika/` or `brapi-genx/` is touched.

## New mission test: validation/test_pack_expand_015.py (6 tests)

- `test_counts_slugs_and_id_continuity` — each pack has 64 records, 16 distinct
  trait slugs, the expected source count (cowpea 3, common bean 2, faba bean
  2), and 4×N new PACK-EXPAND-015 records with contiguous ID suffixes starting
  at 57 / 49 / 61 and the expected trait codes.
- `test_preexisting_records_byte_unchanged` — every record listed in
  `EXPANSION-BASELINE.json` before the expansion still hashes to its captured
  byte value.
- `test_new_records_sound` — new records are candidate-only, cite exactly the
  new source, carry the manual SHA-256 and a descriptor locator, contain no
  approval token, and every variable's trait/method/scale references resolve
  in the same pack and ID family.
- `test_pack_reports_and_locks` — pack report counts and notes agree with the
  manifests; locks cover exactly the manifest files and match live bytes.
- `test_new_scale_semantics` — nominal/ordinal value lists, continuous units,
  and the deliberate absence of a unit for IBPGR 1982 leaflet length.
- `test_coverage_audit_015_matches_live` — COVERAGE-AUDIT-015.json covers all
  45 packs, reports zero packs below 16 slugs, and its slug/trait/total counts
  equal the live manifests.

## Adjustments to earlier mission tests (append-only growth)

Two earlier regression tests encoded programme-wide snapshots that PACK-EXPAND-015
legitimately changes. They were relaxed only where necessary, and their original
subject matter is still asserted:

- `test_pack_expand_001.py` — the 001 record-count expectations are now lower
  bounds; the test additionally asserts that exactly 4×N records carry the
  PACK-EXPAND-001 marker, that ID suffixes remain contiguous, and that all
  001-created continuous scales still have units. The unit assertion is scoped
  to PACK-EXPAND-001 records because the 1982 leaflet source prints no unit.
- `test_pack_expand_014.py` — the 014 coverage audit snapshot is still exact
  for all 42 packs untouched by 015; cowpea, common-bean and faba-bean are
  allowed to grow. The audit's below-16 set and the 45-pack universe remain
  asserted.

No existing record content, lock entry for an unchanged file, source record or
scientific definition was modified to make these tests pass.

## Structural checks performed

- `validate.py` re-read all 45 manifests, 3,154 records, sources and locks;
  no orphan files, ID collisions, broken references or lock mismatches.
- The 28 new files (7 traits × 4 chain records) use `schema_version` 0.1.0,
  `status: candidate`, `origin: bijmantra`, `evidence_class: verified-primary`,
  one source ID and one recorded locator each.
- Pre-existing bytes: the mission baseline stores SHA-256 values for all 164
  pre-expansion records in the three packs; the regression test re-hashes them.
- Manifest/lock agreement: the packs' `record-locks.sha256.json` was extended
  only with the 28 new files (plus two corrected new leaflet files after the
  unit review); no existing lock value was rewritten.

## Limits

Structural pass only. The validator cannot establish that a descriptor was
paraphrased correctly, that a scale is scientifically appropriate, that
different studies are comparable, or that any source may be redistributed.
Independent scientific and rights review remains required. Approvals: 0.
