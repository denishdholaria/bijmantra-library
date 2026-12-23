# PACK-EXPAND-030 handoff

**Mission:** PACK-EXPAND-030 — remaining grapevine evaluation and rootstock
descriptors from the IPGRI 1997 *Descriptors for grapevine (Vitis spp.)*.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Research date:** 2026-12-23.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-030` was verified unused **before** generation: the identifier
did not exist in `scientific-library`, no remote mission branch or open pull
request existed, live `origin/main` matched the local base commit
`b209a03acfde362e9fe58e5d939562fcaeda6c29`, the target pack
`scientific-library/phenotyping/crops/grape/0.1.0/` had 26 trait slugs / 104
records with suffixes 105–136 free, the report path
`scientific-library/phenotyping/reports/pack-expansion-030/` was free, and the
seed-standards / `GSS-###` stream was not touched. The live state was
rechecked immediately before commit/push; no competing branch or pull request
changed these paths.

No existing mission identifier, branch, report directory or record was reused.
The 104 pre-existing grape records, their earlier lock values and source 01
were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `b209a03acfde362e9fe58e5d939562fcaeda6c29` — PACK-EXPAND-029 direct commit |
| Working tree | clean and synced with `origin/main` before generation, aside from the new untracked 030 report directory |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-030 branch, report or PR |
| Target pack | grape `0.1.0` — 26 trait slugs / 104 records before this mission |
| Target record slots | suffixes 105–136 free |
| Source | reuse `sources/01-source.json` (IPGRI 1997); local full-manual PDF SHA-256 re-verified MATCH; no new source file |

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `b209a03acfde362e9fe58e5d939562fcaeda6c29`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-030` on `main`.

## What changed

### Pack records (32 new files, all appended)

`scientific-library/phenotyping/crops/grape/0.1.0/`

- 8 trait records, 8 method records, 8 scale records, 8 variable records —
  ID/file suffixes 105–136.
- Pre-existing 104 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 136; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 136 records; `coverage_domains` unchanged
  (`morphology`, `quality`, `phenology`, `yield-components`); 030 unresolved
  items and validation note recorded.
- `README.md`: refreshed to the 136-record / 34-trait total with Wave 3 /
  PACK-EXPAND-004 / PACK-EXPAND-020 / PACK-EXPAND-030 history, printed stages,
  grouped-state semantics, sampling caveats, CO_356 candidate-only note,
  legacy metadata disclosure and source-rights note.
- `ONTOLOGY-CROSSWALK.md`: 030 candidate lookup notes appended for all eight
  descriptors (CO_356:1000092, 1000248, 1000219, 1000234, 1000197, 1000196,
  1000195; no 7.1.2 non-fruit candidate found; CO_356:1000226 fruit-only
  scope warning; CO_356:1000153 pH exclusion; no mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-030/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, CO_356 candidates, legacy metadata and caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 104 records, source
  file hash, before/after counts, source verification and direct-to-main
  foundation metadata.
- `build_expand_030.py` — one-shot generator; asserts the 104-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_030.py` — nine regression tests.
- No earlier regression test needed changes; existing tests already tolerate
  append-only grape growth.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| grape | 26 trait slugs / 104 records | 8 traits / 32 records | 34 trait slugs / 136 records |

Added traits: 7.1.2 time of bud burst, non-fruit varieties
(`time-of-bud-burst-non-fruit-1997`); 7.1.3 inflorescences per shoot
(`inflorescences-per-shoot-1997`); 7.1.16 bunch weight [kg/ha]
(`bunch-weight-per-hectare-1997`); 7.1.17 sugar content of must
(`must-sugar-content-1997`); 7.1.18 total acid content of must
(`must-total-acid-content-1997`); 7.1.19 rootstock yield of canes/ha
(`rootstock-cane-yield-1997`); 7.1.20 rootstock formation of callus (upper
end) (`rootstock-callus-formation-1997`); 7.1.21 rootstock adventitious root
formation (`rootstock-adventitious-root-formation-1997`).

The grape pack now covers all 21 of the printed 7.1.1–7.1.21
evaluation/rootstock descriptors. Programme snapshot on this commit:
**45 packs, 3,746 records, 158 source files, 0 packs below 16 distinct trait
slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_030.py` | **OK** — 9 tests |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_004.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py` | **OK** — 23 tests |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 266 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-030.json` | 0 defects; 3,746 records / 158 sources / 45 packs |

## Source-reading record

IPGRI *Descriptors for grapevine (Vitis spp.)* (1997) was already in the pack
as source 01 (`sources/01-source.json`). The local full-manual PDF was
re-hashed and matched source 01's recorded SHA-256
(`9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a`). The
layout text was read for evaluation descriptors 7.1.2, 7.1.3, 7.1.16–7.1.21
(printed pp.39–43; PDF pp.44–48), printed stage brackets, references, state
lists, examples and the manual's general sampling rule. The CO_356 workbook
(`scientific-library/resources/CO_356.xlsx`, sha256
`28eae3dc6dec259730fb818c41e634a3a60ef3271869d512204953bef8d9406f`; 165
variable rows / 156 trait IDs) was inspected directly for crosswalk
candidates only.

Only paraphrases and descriptor/state facts needed for scales are recorded; no
table, figure or long quotation is reproduced. No source PDF or spreadsheet is
committed.

## Scientific and rights caveats

- **Stages as printed, never invented.** 7.1.2 uses BBCH 5-9 (bud burst);
  7.1.3 uses 61-68; 7.1.16–7.1.18 use 89; 7.1.19 uses 00; 7.1.20 and 7.1.21
  print no stage bracket, so no scope stage is declared for them.
- **7.1.2 restricted and parallel to 7.1.1.** Only varieties not for fruit
  production; starred (★) minimum/highly discriminating descriptor; no day
  thresholds or calendar anchor; do not pool with 7.1.1. The pre-existing
  7.1.1 method record (suffix 54) remains byte-unchanged and its statement
  that 7.1.2 was not encoded is superseded prospectively.
- **Grouped ordinal classes only.** All eight scales carry printed codes and
  no continuous unit. Do not convert codes to raw counts, treat defined
  thresholds as absent, interpolate classes or silently convert acid/yield
  units. Retain measured values and chosen units/methods alongside states.
- **Descriptor-specific caveats.** 7.1.3 prints fractional class boundaries
  1/1.1–2/2.1–3/>3 with no averaging rule; 7.1.16 prints only 3 low/5
  medium/7 high, no numeric thresholds, and a 1.3 hl/ha→kg/ha conversion
  factor; 7.1.17 prints approximate ~15/~18/~21% sugar labels and requires
  cluster yield and method in 7.2 Notes; 7.1.18 prints milliequivalent class
  values with tartaric/sulphuric acid columns, only state 1 with ≤ acid
  limits, averaged over healthy fully turgescent berries of all bunches of 10
  shoots; 7.1.19 prints stage 00 and headings 7.1.19.1/7.1.19.2 with no states
  or methods; 7.1.20 uses 25-30°C upper-end woody cuttings with method in 7.2
  Notes; 7.1.21 uses normal propagation conditions on woody cuttings with
  method in 7.2 Notes. Callus formation and adventitious rooting remain
  distinct outcomes.
- **Legacy metadata disclosed.** Records 01–16 use short locators without a
  PDF SHA and `source_release: "2010"`; records 17–64 (PACK-EXPAND-004) and
  65–104 (PACK-EXPAND-020) use full PDF SHA-256 locators and
  `source_release: "1997"`. All 104 are byte-unchanged. New 030 records
  (105–136) use full SHA-256 locators, `source_release: "1997"` and accessed
  date `2026-12-23`.
- **CO_356 candidates are unapproved.** No 7.1.2 non-fruit candidate found;
  `CO_356:1000226` is fruit-scope only. Seven other candidates use S1_9_by2
  with CO class Nominal and blank growth stage, conflicting with the source's
  ordered classes/stages/units; `CO_356:1000153` is pH, not total acid. No
  mapping or equivalence is accepted.
- **Rights remain unverified.** `redistribution_allowed: false`; no PDF,
  table or figure is committed.

## Approvals

- Scientific approval: **0**
- Licence/rights approval: **0**
- Regulatory approval: **0**
- Publication approval: **0**
- Reviewer verdicts: **0**
- Independent PR review: **not requested for this mission** (direct-to-main)

All new records are `status: candidate`, `evidence_class: verified-primary`,
with no reviewer field and no approval flag. Passing structural validation is
not scientific correctness or legal clearance.

## Suggested next work (not started)

1. Grape now covers all 21 printed 7.1.1–7.1.21 evaluation/rootstock
   descriptors; remaining manual content includes unused characterization
   6.1/6.2 descriptors and section 8+ abiotic stress and later sections, which
   can be targeted in later bounded missions.
2. Check remaining crop packs whose source manuals are already held locally
   for any unused primary characteristics, and examine documented gaps
   (CIMMYT bot-walled manuals, PPV&FRA unreachable portal, image-only soybean
   1984 PDF requiring visual/OCR reading) without circumventing controls.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-030` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `b209a03acfde362e9fe58e5d939562fcaeda6c29`
- Commit: the PACK-EXPAND-030 commit carrying this handoff on `main`
- Touched paths: grape pack (`crops/grape/0.1.0/records/` suffixes 105–136,
  `manifest.json`, `record-locks.sha256.json`, `report.json`, `README.md`,
  `ONTOLOGY-CROSSWALK.md`), 030 report directory (including generator and
  baseline), and `test_pack_expand_030.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
