# PACK-EXPAND-015 handoff — legume completions to 16 trait slugs

**Mission:** PACK-EXPAND-015 (global mission namespace `PACK-EXPAND-*`, verified
unused at preflight; distinct from the historical phenotyping "Mission 015"
integration rehearsal).
**Branch:** `research/pack-expand-015-legume-completions`.
**Base:** `a6b1fac8704ad619ba211b6d6c3da6b376df7766` (`main`, PACK-EXPAND-014).
**Draft PR:** https://github.com/denishdholaria/bijmantra-library/pull/68
(against `main`, not merged).
**Approvals/merges:** none. Candidate research only.

## What was done

The PACK-EXPAND-014 coverage audit left exactly three packs below 16 distinct
trait slugs. This mission completed them from the original IBPGR manuals rather
than stretching the key-descriptor booklets:

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| cowpea | 14 / 56 records | seed shape 4.3.1; pod width 6.2.10 | 16 / 64 |
| common-bean | 12 / 48 records | terminal leaflet length 4.1.1; nodes to first inflorescence 4.2.1; flower buds per inflorescence 4.2.3; pod cross-section 4.2.8 | 16 / 64 |
| faba-bean | 15 / 60 records | leaflet size 4.1.3 | 16 / 64 |

Programme totals: **45 packs, 3,154 records, 0 packs below 16 slugs**. The
coverage audit for this state is `COVERAGE-AUDIT-015.json`.

## Files changed

- `crops/cowpea/0.1.0/`: new `sources/03-source.json`, 8 new records
  (suffixes 57–64, files 57–64), manifest, locks, report, README,
  ONTOLOGY-CROSSWALK.
- `crops/common-bean/0.1.0/`: new `sources/02-source.json`, 16 new records
  (suffixes 49–64, files 49–64), manifest, locks, report, README,
  ONTOLOGY-CROSSWALK.
- `crops/faba-bean/0.1.0/`: new `sources/02-source.json`, 4 new records
  (suffixes 61–64, files 61–64), manifest, locks, report, README,
  ONTOLOGY-CROSSWALK.
- `validation/test_pack_expand_015.py`: 6 new regression tests.
- `validation/test_pack_expand_001.py`, `validation/test_pack_expand_014.py`:
  append-only growth allowances (see VALIDATION-REPORT.md), original
  assertions retained.
- `reports/pack-expansion-015/`: this handoff, crop expansion report,
  validation report, expansion baseline, coverage audit 015, build scripts.

## Sources and rights

| Pack | Manual | Release | PDF SHA-256 |
| --- | --- | --- | --- |
| cowpea | IBPGR *Descriptors for cowpea* | 1983 | `652f8e7154b3b67af895c560cc8281aabba63e0bebb0bf64a18a221ff589f5a8` |
| common-bean | IBPGR *Phaseolus vulgaris descriptors* | 1982 | `3eb78298f72ba764ef18eb6a01d6d72a84949cae542e6505d0eaf772e0a72781` |
| faba-bean | IBPGR *Faba bean descriptors* | 1985 | `93f706c410eee3b99689be87bf6c522b30c5b0848059ed2ffdeb9494146fc958` |

All three source records are `licence_status: unverified`,
`redistribution_allowed: false`. No PDF is committed and no table/figure is
reproduced.

## Validation

See `VALIDATION-REPORT.md`. Summary: `validate.py` PASS (45 packs);
validation suite 146 tests OK; knowledge-operations 28 OK; CO ingestion 26 OK.
Pre-existing records are byte-unchanged (164 hashes checked). New records are
candidate, single-source, locator-bearing and lock-covered.

## Known caveats / review focus

1. **common-bean 4.1.1 has no printed unit.** The record intentionally omits
   `unit`; reviewers must decide the preferred unit convention (mm vs cm) and
   require studies to declare it. Do not silently add "mm".
2. **common-bean 4.2.1 node origin** (cotyledonary node counted or not) and
   **4.2.3 bud stage** are undefined by the source; the records require the
   study to declare both.
3. **cowpea 6.2.10 cross-reference** to "4.2.10" is a manual typo; read as
   4.2.7 and flagged in the pack report. Confirm with a reviewer.
4. **Sample size gaps** for cowpea seed shape, common-bean leaflet length and
   pod cross-section; cowpea pod width inherits the ten-pod 4.2.7 sample.
5. **No field replication, observer-agreement or comparability evidence** for
   the new methods. All `experimental_verification` values remain `none`.
6. **CO candidates are unapproved.** Cowpea seed shape/pod width look strong
   but need scale-edition reconciliation; common-bean PCS has a different
   state list; the other three additions have no local CO candidate.
7. The three manuals contain many further descriptors. Only the additions
   needed for the 16-slug cap were encoded; the rest were not assessed for
   novelty and are not rejected.

## Recommended next work

1. Independent scientist review of the three expansions, especially the
   unit/origin/stage caveats above.
2. A rights review of the three IBPGR manuals (`licence_status: unverified`).
3. Optional next retrieval mission: maize CIMMYT manual retrieval (previously
   bot-walled), then nutrient/postharvest protocol missions where the coverage
   audit still shows programme-level gaps.
4. No further strict-16 pack completions are required; all 45 packs now pass
   that threshold.
