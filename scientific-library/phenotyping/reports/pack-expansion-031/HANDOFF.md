# PACK-EXPAND-031 handoff

**Mission:** PACK-EXPAND-031 — quinoa characterization and abiotic-stress
descriptors from the 2013 *Descriptors for quinoa (Chenopodium quinoa Willd.)
and wild relatives* manual.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Research date:** 2026-12-23.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-031` was verified unused **before** generation: the identifier
did not exist in `scientific-library`, no remote mission branch or open pull
request existed, live `origin/main` matched the local base commit
`8c3ab13178da45786c47c80f99b54ff38800015e`, the target pack
`scientific-library/phenotyping/crops/quinoa/0.1.0/` had 26 trait slugs / 104
records with suffixes 105–144 free, the report path
`scientific-library/phenotyping/reports/pack-expansion-031/` was free, and the
seed-standards / `GSS-###` stream was not touched. The live state was
rechecked immediately before commit/push; no competing branch or pull request
changed these paths.

No existing mission identifier, branch, report directory or record was reused.
The 104 pre-existing quinoa records, their earlier lock values and source 01
were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `8c3ab13178da45786c47c80f99b54ff38800015e` — PACK-EXPAND-030 direct commit |
| Working tree | clean and synced with `origin/main` before generation |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-031 branch, report or PR |
| Remote branches | existing unrelated `research/gss-013-general-standards`, `research/pack-expand-015-legume-completions`, `research/pack-expand-016-sweetpotato-quality`, `research/pack-expand-017-sweetpotato-sensory` unchanged |
| Target pack | quinoa `0.1.0` — 26 trait slugs / 104 records before this mission |
| Target record slots | suffixes 105–144 free |
| Source | reuse `sources/01-source.json` (2013 manual, legacy release metadata); local full-manual PDF SHA-256 re-verified MATCH; no new source file |

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `8c3ab13178da45786c47c80f99b54ff38800015e`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-031` on `main`.

## What changed

### Pack records (40 new files, all appended)

`scientific-library/phenotyping/crops/quinoa/0.1.0/`

- 10 trait records, 10 method records, 10 scale records, 10 variable records —
  ID/file suffixes 105–144.
- Pre-existing 104 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 144; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 144 records; `coverage_domains` extended
  with `reproductive`; 031 unresolved items and validation note recorded.
- `README.md`: refreshed to the 144-record / 36-trait total with expansion
  history and candidate-only/no-mapping notice.
- `ONTOLOGY-CROSSWALK.md`: 031 candidate lookup notes appended for all ten
  descriptors (including CO_367:0000044, 0000083, 0000079, 0000087, 0000091
  candidates and none-found entries; CO_367:0000009 explicitly not a 7.6.1
  match; no mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-031/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, CO_367 candidates, legacy metadata and caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 104 records, source
  file hash, before/after counts, source verification and direct-to-main
  foundation metadata.
- `build_expand_031.py` — one-shot generator; asserts the 104-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_031.py` — nine regression tests.
- `test_pack_expand_021.py` — minimal append-only growth tolerance change:
  README literal `"104 records"` assertion became a regex matching the
  current record/trait total; no record, hash or lock assertions changed.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| quinoa | 26 trait slugs / 104 records | 10 traits / 40 records | 36 trait slugs / 144 records |

Added traits: 7.5.1 main stem shape (`main-stem-shape-2013`); 7.5.2 main stem
diameter [mm] (`main-stem-diameter-2013`); 7.5.4 presence of pigmented axils
(`pigmented-axils-presence-2013`); 7.5.5 presence of striae
(`stem-striae-presence-2013`); 7.6.1 presence of branching
(`branching-presence-2013`); 7.7.1 leaf shape (`leaf-shape-2013`); 7.7.2 leaf
margin (`leaf-margin-2013`); 7.8.1 male sterility
(`male-sterility-2013`); 9.2 reaction to high temperatures
(`reaction-to-high-temperatures-2013`); 9.4 reaction to high soil moisture
(`reaction-to-high-soil-moisture-2013`).

Programme snapshot on this commit: **45 packs, 3,786 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_031.py` | **OK** — 9 tests |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_004.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py scientific-library/phenotyping/validation/test_pack_expand_021.py scientific-library/phenotyping/validation/test_pack_expand_030.py` | **OK** — 40 tests |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 275 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-031.json` | 0 defects; 3,786 records / 158 sources / 45 packs |

## Source-reading record

The 2013 Bioversity International/FAO/PROINPA/INIAF/IFAD *Descriptors for
quinoa (Chenopodium quinoa Willd.) and wild relatives* was already in the pack
as source 01 (`sources/01-source.json`, legacy metadata untouched). The local
full-manual PDF was re-hashed and matched source 01's recorded SHA-256
(`ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d`). The
layout text was read for characterization descriptors 7.5.1–7.5.5, 7.6.1,
7.7.1–7.7.2 and 7.8.1 and evaluation descriptors 9.2/9.4 with the section 9
scale (printed pp.28–32 and 38–39). The CO_367 workbook
(`scientific-library/resources/CO_367.xlsx`, sha256
`a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`; 40
variable rows) was inspected directly for crosswalk candidates only.

Only paraphrases and descriptor/state facts needed for scales are recorded; no
table, figure or long quotation is reproduced. No source PDF or spreadsheet is
committed.

## Scientific and rights caveats

- **Stages as printed, never invented.** 7.5.1/7.5.2 at physiological
  maturity; 7.5.4 at flowering; 7.5.5 at plant flowering; 7.6.1 prints no
  stage; 7.7.1/7.7.2 at full flowering on mid third main-stem leaves from at
  least 10 plants; 7.8.1 at full flowering; 9.2 under natural conditions
  during warm season; 9.4 under natural conditions with no additional printed
  stage.
- **Scale semantics preserved.** Nominal codes are categorical (do not average
  as linear values): 7.5.1 1/2; 7.5.4 0/1/2 including state 2 Undetermined;
  7.5.5 0/1; 7.6.1 0/1; 7.7.1 1/2; 7.7.2 1/2/3 (not ordered severity);
  7.8.1 0 absent (stigma exsertion) / 1 present (absence of anthers). 7.5.2 is
  continuous millimetres with definitional minimum 0 and no printed numeric
  thresholds; 9.2/9.4 are ordinal susceptibility 1/3/5/7/9 with lower scores
  meaning lower susceptibility (greater tolerance) and natural conditions
  that must be clearly specified.
- **Descriptor-specific caveats.** 7.5.1 references printed Fig. 4 (not
  reproduced); 7.5.2 requires averaging at least 10 plants and names no
  measuring device, exact height or rounding; 7.5.5/7.6.1/7.8.1 give no
  sample size; 7.6.1 gives no branch definition and is not branchiness;
  7.7.1/7.7.2 share section 7.7's at-least-10-plant mid-third leaf rule; 7.8.1
  is not fertility confirmation and prints no bagging/pollen/seed-set
  protocol; 9.2/9.4 print no heat/soil-moisture thresholds, symptom
  definitions, sample sizes or observation intervals and must not be pooled
  with controlled-environment or pot assays.
- **Legacy metadata disclosed.** Records 01–16 use short locators without a
  PDF SHA and `source_release: "2010"`; records 17–64 (PACK-EXPAND-003) use
  legacy `-2010-` local-code tokens and `source_release: "IPGRI quinoa
  descriptors book (descriptor numbering as printed)"`; records 65–104
  (PACK-EXPAND-021) use `-2013-` tokens and `source_release: "2013"`. All 104
  are byte-unchanged. New 031 records (105–144) use full SHA-256 locators,
  `source_release: "2013"` and accessed date `2026-12-23`. Source 01 remains
  byte-unchanged (legacy release metadata retained).
- **CO_367 candidates are unapproved.** No mapping or equivalence accepted.
  Candidate lookups: 7.5.2 `CO_367:0000044`, 7.5.4 `CO_367:0000083`, 7.5.5
  `CO_367:0000079`, 7.7.1 `CO_367:0000087`, 7.7.2 `CO_367:0000091`. No direct
  candidate found for 7.5.1, 7.6.1, 7.8.1, 9.2 or 9.4; `CO_367:0000009`
  branchiness is not a 7.6.1 match. All candidates require scale/state-code,
  stage, sampling and method-detail review (`CO_367:0000083` omits state 2
  Undetermined; `CO_367:0000091` codes 1/3/5 versus source 1/2/3).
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

1. Quinoa still has unused descriptors in the same verified 2013 manual
   (7.5.3 main stem colour, 7.5.6 striae colour, 7.5.7 lodging, 7.6.2–7.6.3
   branch count/position, 7.7.3–7.7.9 leaf series, 7.8.2–7.8.7 panicle series,
   7.9 grain series, and later sections) suitable for later bounded missions.
2. Other hash-verified local manuals (bambara-groundnut, sesame) still have
   unused descriptors; documented retrieval gaps (CIMMYT bot-walled manuals,
   PPV&FRA unreachable portal, image-only soybean 1984 PDF requiring
   visual/OCR reading) remain untackled without circumventing controls.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-031` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `8c3ab13178da45786c47c80f99b54ff38800015e`
- Commit: the PACK-EXPAND-031 commit carrying this handoff on `main`
- Touched paths: quinoa pack (`crops/quinoa/0.1.0/records/` suffixes 105–144,
  `manifest.json`, `record-locks.sha256.json`, `report.json`, `README.md`,
  `ONTOLOGY-CROSSWALK.md`), mission reports under `reports/pack-expansion-031/`,
  and `validation/test_pack_expand_031.py` plus the minimal growth-tolerance
  edit to `validation/test_pack_expand_021.py`.
- Record/source preservation: 104 pre-existing records, earlier lock values
  and source 01 byte-unchanged; no source PDF or table committed.
- Validation: see `VALIDATION-REPORT.md` (031 9 tests; targeted earlier 40;
  full validation suite 275; knowledge-operations 28; co-ingestion 26;
  `validate.py` PASS; postmerge 0 defects / 3,786 records / 158 sources /
  45 packs).
- Conflicts/uncertainties: none with other agents; source rights remain
  unverified and CO_367 candidates remain unapproved reviewer questions.
- Merges/approvals: none; no PR created or merged; no approvals granted.
