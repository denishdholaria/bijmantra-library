# PACK-EXPAND-032 handoff

**Mission:** PACK-EXPAND-032 — quinoa remaining leaf and panicle descriptors
from the 2013 *Descriptors for quinoa (Chenopodium quinoa Willd.) and wild
relatives* manual.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Research date:** 2026-12-23.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-032` was verified unused **before** generation: the identifier did not
exist in `scientific-library`, no remote mission branch or open pull request
existed, live `origin/main` matched the local base commit
`f682ed22df1e380d79f361d607adda7225c1efe5`, the target pack
`scientific-library/phenotyping/crops/quinoa/0.1.0/` had 36 trait slugs / 144
records with suffixes 145–184 free, the report path
`scientific-library/phenotyping/reports/pack-expansion-032/` was free, and the
seed-standards / `GSS-###` stream was not touched. The live state was
rechecked immediately before commit/push; no competing branch or pull request
changed these paths.

No existing mission identifier, branch, report directory or record was reused.
The 144 pre-existing quinoa records, their earlier lock values and source 01
were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `f682ed22df1e380d79f361d607adda7225c1efe5` — PACK-EXPAND-031 direct commit |
| Working tree | clean and synced with `origin/main` before generation |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-032 branch, report or PR |
| Remote branches | existing unrelated `research/gss-013-general-standards`, `research/pack-expand-015-legume-completions`, `research/pack-expand-016-sweetpotato-quality`, `research/pack-expand-017-sweetpotato-sensory` unchanged |
| Target pack | quinoa `0.1.0` — 36 trait slugs / 144 records before this mission |
| Target record slots | suffixes 145–184 free |
| Source | reuse `sources/01-source.json` (2013 manual, legacy release metadata); local full-manual PDF SHA-256 re-verified MATCH; no new source file |

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `f682ed22df1e380d79f361d607adda7225c1efe5`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-032` on `main`.

## What changed

### Pack records (40 new files, all appended)

`scientific-library/phenotyping/crops/quinoa/0.1.0/`

- 10 trait records, 10 method records, 10 scale records, 10 variable records —
  ID/file suffixes 145–184.
- Pre-existing 144 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 184; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: record total updated to 184; 032 unresolved items and
  validation note recorded (domains already included `morphology`).
- `README.md`: refreshed to the 184-record / 46-trait total with expansion
  history and candidate-only/no-mapping notice.
- `ONTOLOGY-CROSSWALK.md`: 032 candidate lookup notes appended for all ten
  descriptors (CO_367:0000071/0000072/0000073/0000074 candidate only for
  7.8.2 and 7.8.3 with stage/category conflicts; none-found for the other
  eight; CO_367:0000091, 0000075 and 0000041 explicitly non-matches; no
  mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-032/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, CO_367 candidates, legacy metadata and caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 144 records, source
  file hash, before/after counts, source verification and direct-to-main
  foundation metadata.
- `build_expand_032.py` — one-shot generator; asserts the 144-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.
- This `HANDOFF.md`.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_032.py` — nine regression tests.
- No earlier test file was modified for this mission.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| quinoa | 36 trait slugs / 144 records | 10 traits / 40 records | 46 trait slugs / 184 records |

Added traits: 7.7.3 number of teeth on leaf blade
(`number-of-teeth-on-leaf-blade-2013`); 7.7.4 petiole length [cm]
(`petiole-length-2013`); 7.7.5 maximum leaf length [cm]
(`maximum-leaf-length-2013`); 7.7.6 maximum leaf width [cm]
(`maximum-leaf-width-2013`); 7.7.7 petiole colour
(`petiole-colour-2013`); 7.7.8 leaf lamina colour
(`leaf-lamina-colour-2013`); 7.7.9 leaf granules colour
(`leaf-granules-colour-2013`); 7.8.2 panicle colour at flowering
(`panicle-colour-at-flowering-2013`); 7.8.3 panicle colour at physiological
maturity (`panicle-colour-at-physiological-maturity-2013`); 7.8.6 panicle
width [cm] (`panicle-width-2013`).

Programme snapshot on this commit: **45 packs, 3,826 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_032.py` | **OK** — 9 tests |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_020.py ... test_pack_expand_031.py` | **OK** — 49 tests |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 284 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-032.json` | **0 defects**; 3,826 records / 158 sources / 45 packs; 3,826 locks verified |

## Source-reading record

The 2013 Bioversity International/FAO/PROINPA/INIAF/IFAD *Descriptors for
quinoa (Chenopodium quinoa Willd.) and wild relatives* was already in the pack
as source 01 (`sources/01-source.json`, legacy metadata untouched). The local
full-manual PDF was re-hashed and matched source 01's recorded SHA-256
(`ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d`). The
layout text was read for characterization descriptors 7.7.3–7.7.9, 7.8.2,
7.8.3 and 7.8.6 with section 7.7 preamble and section 7.8 heading context
(printed pp.31–33). The CO_367 workbook
(`scientific-library/resources/CO_367.xlsx`, sha256
`a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`; 41
variable/data rows) was inspected directly for crosswalk candidates only.

Only paraphrases and descriptor/state facts needed for scales are recorded; no
table, figure or long quotation is reproduced. Printed Fig. 5 is not
reproduced or committed. No source PDF or spreadsheet is committed.

## Scientific and rights caveats

- **Stages and scopes as printed, never invented.** Section 7.7 preamble
  gives full flowering and mid third leaves of main stem selected from at
  least 10 plants; 7.7.3 descriptor text instead says average of at least 10
  basal leaves (one leaf per plant) and the conflict is preserved; 7.7.9 is
  observed at full flowering; 7.8.2 is at flowering; 7.8.3 and 7.8.6 are at
  physiological maturity.
- **Scale semantics preserved.** Nominal states are categorical (do not
  average codes as linear values): 7.7.7/7.7.8 1/2/3; 7.7.9 0/1/2/3/4;
  7.8.2 1/2/3/4; 7.8.3 1–14 + 99. 7.7.3 is continuous teeth per leaf (mean of
  counts can be fractional); 7.7.4/7.7.5/7.7.6/7.8.6 are continuous cm; all
  five have definitional minimum 0 and no printed numeric maximum or
  thresholds.
- **Descriptor-specific caveats.** 7.7.3 prints no tooth-counting rule,
  magnification or rounding; 7.7.4–7.7.6 rely on printed Fig. 5 (not
  reproduced) and print no device/exact endpoint/plane/rounding; 7.7.7/7.7.8
  print no separate stage, sample size, organ section, lighting or colour
  chart; 7.7.9 prints no granule definition, magnification, leaf surface or
  sample beyond the preamble; 7.8.2 state 4 is purple-and-red mixture only;
  7.8.3 keeps compound red-and-white/red-and-pink/red-and-yellow/red-and-green
  states intact and elaborates 99 other in 7.10 Remarks; 7.8.2/7.8.3/7.8.6
  print no sample size, panicle part, lighting or colour chart, and 7.8.6
  requires maximum main-panicle width averaged over at least 10 plants with
  no device/plane/rounding printed.
- **Legacy metadata disclosed.** Records 01–16 use short locators without a
  PDF SHA and `source_release: "2010"`; records 17–64 (PACK-EXPAND-003) use
  legacy `-2010-` local-code tokens and `source_release: "IPGRI quinoa
  descriptors book (descriptor numbering as printed)"`; records 65–104
  (PACK-EXPAND-021) and 105–144 (PACK-EXPAND-031) use `-2013-` tokens and
  `source_release: "2013"`. All 144 are byte-unchanged. New 032 records
  (145–184) use full SHA-256 locators, `-2013-` tokens,
  `source_release: "2013"` and accessed date `2026-12-23`. Source 01 remains
  byte-unchanged (legacy release metadata retained).
- **CO_367 candidates are unapproved.** No mapping or equivalence accepted.
  Candidate `CO_367:0000071` (trait 0000072, method 0000073, scale 0000074)
  applies at most to 7.8.2 and 7.8.3, with stage/category/code conflicts
  requiring human review. No direct candidate was found for the other eight
  descriptors; `CO_367:0000091`, 0000075 and 0000041 are explicit
  non-matches. All require human verification.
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
   (for example 7.5.6, 7.5.7/7.5.7.1, 7.6.3, 7.8.7, remaining 7.9 grain
   descriptors, 8.12 and 8.14/8.14.1) suitable for later bounded missions.
2. Other hash-verified local manuals (bambara-groundnut, sesame) still have
   unused descriptors; documented retrieval gaps (CIMMYT bot-walled manuals,
   PPV&FRA unreachable portal, image-only soybean 1984 PDF requiring
   visual/OCR reading) remain untackled without circumventing controls.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-032` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `f682ed22df1e380d79f361d607adda7225c1efe5`
- Commit: the PACK-EXPAND-032 commit carrying this handoff on `main`
- Touched paths: quinoa pack (`crops/quinoa/0.1.0/records/` suffixes 145–184,
  `manifest.json`, `record-locks.sha256.json`, `report.json`, `README.md`,
  `ONTOLOGY-CROSSWALK.md`), mission reports under `reports/pack-expansion-032/`,
  and `validation/test_pack_expand_032.py`. No earlier test file was changed.
- Record/source preservation: 144 pre-existing records, earlier lock values
  and source 01 byte-unchanged; no source PDF or table committed.
- Validation: see `VALIDATION-REPORT.md` (032 9 tests; targeted earlier 49;
  full validation suite 284; knowledge-operations 28; co-ingestion 26;
  `validate.py` PASS; postmerge 0 defects / 3,826 records / 158 sources /
  45 packs).
- Conflicts/uncertainties: none with other agents; 7.7.3 leaf-position
  conflict preserved as a source caveat; source rights remain unverified and
  CO_367 candidates remain unapproved reviewer questions.
- Merges/approvals: none; no PR created or merged; no approvals granted.
