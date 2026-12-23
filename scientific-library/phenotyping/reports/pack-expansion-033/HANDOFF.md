# PACK-EXPAND-033 handoff

**Mission:** PACK-EXPAND-033 — quinoa stem, branch, panicle and grain
descriptors from the 2013 *Descriptors for quinoa (Chenopodium quinoa Willd.)
and wild relatives* manual.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Research date:** 2026-12-23.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-033` was verified unused **before** generation: the identifier
did not exist in `scientific-library`, no remote mission branch, report
directory or open pull request existed, live `origin/main` matched the local
base commit `2ede2488cc075756e8bd0b41d2f73d615e95a291`, the target pack
`scientific-library/phenotyping/crops/quinoa/0.1.0/` had 46 trait slugs / 184
records with suffixes 185–224 free, and the seed-standards / `GSS-###` stream
was not touched. The live state was rechecked immediately before
commit/push; no competing branch or pull request changed these paths.

No existing mission identifier, branch, report directory or record was reused.
The 184 pre-existing quinoa records, their earlier lock values and source 01
were preserved byte-unchanged. A concurrent uncommitted change to
`scientific-library/phenotyping/research-jobs/CROP-PRIORITIZATION.md` was
present in the working tree during this mission; it belongs to another
agent's work, was not modified, staged or committed here, and was left
untouched.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `2ede2488cc075756e8bd0b41d2f73d615e95a291` — PLANT-003 source-integrity work |
| Working tree | uncommitted concurrent CROP-PRIORITIZATION.md change present; no 033 files before generation |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-033 branch, report or PR |
| Remote branches | existing unrelated `research/gss-013-general-standards`, `research/pack-expand-015-legume-completions`, `research/pack-expand-016-sweetpotato-quality`, `research/pack-expand-017-sweetpotato-sensory` unchanged |
| Target pack | quinoa `0.1.0` — 46 trait slugs / 184 records before this mission |
| Target record slots | suffixes 185–224 free |
| Source | reuse `sources/01-source.json` (2013 manual, legacy release metadata); local full-manual PDF SHA-256 re-verified MATCH; no new source file |

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `2ede2488cc075756e8bd0b41d2f73d615e95a291`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-033` on `main`.

## What changed

### Pack records (40 new files, all appended)

`scientific-library/phenotyping/crops/quinoa/0.1.0/`

- 10 trait records, 10 method records, 10 scale records, 10 variable records —
  ID/file suffixes 185–224.
- Pre-existing 184 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 224; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: record total updated to 224; 033 unresolved items and
  validation note recorded (`harvestability` and `quality` were already in
  `coverage_domains`).
- `README.md`: refreshed to the 224-record / 56-trait total with expansion
  history and candidate-only/no-mapping notice; earlier 184/46 and 144/36
  historical phrases retained for append-only tests.
- `ONTOLOGY-CROSSWALK.md`: 033 candidate lookup notes appended for all ten
  descriptors (`CO_367:0000025` candidate only for 7.5.7;
  `CO_367:0000063` candidate only for 7.8.7; `CO_367:0000129` candidate only
  for 7.9.7; none-found for 7.5.6, 7.6.3, 7.9.2, 7.9.3, 7.9.5, 7.9.9 and
  7.9.11 with non-matches disclosed; no mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-033/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, CO_367 candidates, legacy metadata and caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 184 records, source
  file hash, before/after counts, source verification and direct-to-main
  foundation metadata.
- `build_expand_033.py` — one-shot generator; asserts the 184-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.
- This `HANDOFF.md`.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_033.py` — nine regression tests.
- No earlier test file was modified for this mission.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| quinoa | 46 trait slugs / 184 records | 10 traits / 40 records | 56 trait slugs / 224 records |

Added traits: 7.5.6 striae colour (`striae-colour-2013`); 7.5.7 plant lodging
[%] (`plant-lodging-percent-2013`); 7.6.3 position of primary branches
(`position-of-primary-branches-2013`); 7.8.7 panicle density
(`panicle-density-2013`); 7.9.2 perigonium appearance
(`perigonium-appearance-2013`); 7.9.3 perigonium colour
(`perigonium-colour-2013`); 7.9.5 grain thickness [mm]
(`grain-thickness-2013`); 7.9.7 grain hectolitre weight [g/cm³]
(`grain-hectolitre-weight-2013`); 7.9.9 pericarp aspect
(`pericarp-aspect-2013`); 7.9.11 episperm appearance
(`episperm-appearance-2013`).

Programme snapshot on this commit: **45 packs, 3,866 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_033.py` | **OK** — 9 tests |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_020.py ... test_pack_expand_032.py` | **OK** — 58 tests |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 293 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-033.json` | **0 defects**; 3,866 records / 158 sources / 45 packs; 3,866 locks verified |

## Source-reading record

The 2013 Bioversity International/FAO/PROINPA/INIAF/IFAD *Descriptors for
quinoa (Chenopodium quinoa Willd.) and wild relatives* was already in the pack
as source 01 (`sources/01-source.json`, legacy metadata untouched). The local
full-manual PDF was re-hashed and matched source 01's recorded SHA-256
(`ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d`). The
layout text was read for characterization descriptors 7.5.6, 7.5.7/7.5.7.1,
7.6.3 (printed p.30), 7.8.7 (p.33), 7.9.2, 7.9.3, 7.9.5 (p.34), 7.9.7, 7.9.9
and 7.9.11 (p.35), with section 7.5 Stem, 7.6 Branching, 7.8 and 7.9 heading
context. The CO_367 workbook (`scientific-library/resources/CO_367.xlsx`,
sha256 `a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`;
41 variable/data rows) was inspected directly for crosswalk candidates only.

Only paraphrases and descriptor/state facts needed for scales are recorded; no
table, figure or long quotation is reproduced. No source PDF or spreadsheet is
committed.

## Scientific and rights caveats

- **Stages and scopes as printed, never invented.** 7.5.6 at full flowering on
  striae in middle part of mid third (section 7.5 Stem context); 7.9.2 at
  physiological maturity on perigonium. 7.5.7, 7.6.3, 7.8.7, 7.9.3, 7.9.5,
  7.9.7, 7.9.9 and 7.9.11 print no stage, so no stage key is asserted.
- **Scale semantics preserved.** Nominal states are categorical (do not
  average codes as linear values): 7.5.6 1/2/3/4/99; 7.6.3 1/2; 7.8.7
  1/2/3 (minimum descriptor); 7.9.2 1/2; 7.9.3 1–15 + 99; 7.9.9 1/2; 7.9.11
  1/2. 7.5.7 is continuous % ratio with definitional bounds 0 and 100; 7.9.5
  is continuous mm (mean of 20 grains excluding perigonium); 7.9.7 is
  continuous g/cm³ from grain weight in a known volume; all three have
  definitional minimum 0 and no printed threshold.
- **Descriptor-specific caveats.** 7.5.6 prints "descriptor 7.9, Remarks"
  while the manual's collector remarks are 7.10 (discrepancy preserved);
  7.5.7.1 phenological phase is required but prints no states/vocabulary and
  is not modeled as a separate scale; 7.6.3 prints no stage/branch definition;
  7.8.7 prints no stage/panicle part/density definition; 7.9.2 state 2 closed
  "completely covers the grain"; 7.9.3 prints coffee shade series and 99
  elaborated in 7.10 Remarks with no stage/colour chart; 7.9.5 prints no
  stage/device/orientation/hydration/rounding; 7.9.7 prints only "Grain
  weight in a known volume" and [g/cm³] with no stage/sample/volume/device/
  moisture and must not be silently converted to kg/hL; 7.9.9 states are
  literal "1 Ashen / 2 Sucrose" and state 2 must not be interpreted as a
  sucrose-content measurement; 7.9.11 is literal "vitreous (translucent
  hyaline) / opaque" with no stage/preparation. Keep grain layer traits
  distinct.
- **Legacy metadata disclosed.** Records 01–16 use short locators without a
  PDF SHA and `source_release: "2010"`; records 17–64 (PACK-EXPAND-003) use
  legacy `-2010-` tokens and `source_release: "IPGRI quinoa descriptors book
  (descriptor numbering as printed)"`; records 65–104 (PACK-EXPAND-021),
  105–144 (PACK-EXPAND-031) and 145–184 (PACK-EXPAND-032) use `-2013-` tokens
  and `source_release: "2013"`. All 184 are byte-unchanged. New 033 records
  (185–224) use full SHA-256 locators, `-2013-` tokens,
  `source_release: "2013"` and accessed date `2026-12-23`. Source 01 remains
  byte-unchanged (legacy release metadata retained).
- **CO_367 candidates are unapproved.** No mapping or equivalence accepted.
  Candidate `CO_367:0000025` applies at most to 7.5.7 with continuous-versus-
  ordinal and stage/definition conflicts; `CO_367:0000063` at most to 7.8.7
  with three-nominal-versus-four-ordinal and unmet-stage conflicts;
  `CO_367:0000129` at most to 7.9.7 with g-versus-g/cm³, stage and sampling
  conflicts. No direct candidate was found for the other seven descriptors,
  with explicit non-matches recorded. All require human verification.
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
   (for example 7.9.12 episperm colour, 8.12 harvest index and 8.14/8.14.1
   seed protein composition/essential amino acids) suitable for later bounded
   missions. Note the printed 8.12 harvest-index formula and 8.14.1
   "Thryptophan" spelling require careful human-readable disclosure and no
   silent formula correction.
2. Other hash-verified local manuals (bambara-groundnut, sesame) still have
   unused descriptors; documented retrieval gaps (CIMMYT bot-walled manuals,
   PPV&FRA unreachable portal, image-only soybean 1984 PDF requiring
   visual/OCR reading) remain untackled without circumventing controls.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-033` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `2ede2488cc075756e8bd0b41d2f73d615e95a291`
- Commit: the PACK-EXPAND-033 commit carrying this handoff on `main`
- Touched paths: quinoa pack (`crops/quinoa/0.1.0/records/` suffixes 185–224,
  `manifest.json`, `record-locks.sha256.json`, `report.json`, `README.md`,
  `ONTOLOGY-CROSSWALK.md`), mission reports under `reports/pack-expansion-033/`,
  and `validation/test_pack_expand_033.py`. No earlier test file was changed.
- Record/source preservation: 184 pre-existing records, earlier lock values
  and source 01 byte-unchanged; no source PDF or table committed.
- Validation: see `VALIDATION-REPORT.md` (033 9 tests; targeted earlier 58;
  full validation suite 293; knowledge-operations 28; co-ingestion 26;
  `validate.py` PASS; postmerge 0 defects / 3,866 records / 158 sources /
  45 packs).
- Conflicts/uncertainties: concurrent working-tree change to
  `research-jobs/CROP-PRIORITIZATION.md` preserved untouched and not
  committed; source rights remain unverified; CO_367 candidates remain
  unapproved human questions; 7.9.9 "Sucrose" and 7.5.6 7.9-Remarks strings
  preserved verbatim as printed.
- Merges/approvals: none; no PR created or merged; no approvals granted.
