# PACK-EXPAND-025 handoff

**Mission:** PACK-EXPAND-025 — apple leaf, flower and fruit quantitative
descriptors from UPOV TG/14/10.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Date:** 2026-12-22.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-025` was verified unused **before** any file was created:

- `grep -R "PACK-EXPAND-025"` over `scientific-library` found no mission
  artefacts before the mission's own new files;
- `git ls-remote --heads origin | grep 025` showed no remote mission branch;
- `gh pr list --state open --json number,title,headRefName` returned `[]`;
- the live remote `origin/main` matched the local base commit
  `868dcb81a470f221a54e10ec87ed7cbbecb768af` before generation;
- the target pack `scientific-library/phenotyping/crops/apple/0.1.0/` already
  existed, suffixes 113–160 were free (pre-existing records ended at suffix
  112), and no new source file was needed;
- the report path `scientific-library/phenotyping/reports/pack-expansion-025/`
  was free;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was reused.
The 112 pre-existing apple records, their earlier lock values and source 01
were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `868dcb81a470f221a54e10ec87ed7cbbecb768af` — PACK-EXPAND-024 direct commit |
| Working tree | clean and synced with `origin/main` before generation |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-025 branch, report or PR |
| Target pack | apple `0.1.0` — 28 trait slugs / 112 records before this mission |
| Target record slots | suffixes 113–160 free |
| Source | reuse `sources/01-source.json` (UPOV TG/14/10 Apple, 2023-10-24); local 48-page PDF SHA-256 re-verified MATCH; no new source file |

The live remote state was fetched before writing and rechecked before the
commit. No competing branch or pull request changed the apple pack, its
records, manifest, locks or the 025 report path.

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `868dcb81a470f221a54e10ec87ed7cbbecb768af`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-025` on `main`.

## What changed

### Pack records (48 new files, all appended)

`scientific-library/phenotyping/crops/apple/0.1.0/`

- 12 trait records, 12 method records, 12 scale records, 12 variable records —
  ID/file suffixes 113–160.
- Pre-existing 112 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 160; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 160 records; `coverage_domains` remains
  `["morphology", "quality", "reproductive", "phenology"]` (all four already
  covered); 025 unresolved items and validation note recorded.
- `README.md`: refreshed to the 160-record / 40-trait total with Wave 3 /
  PACK-EXPAND-004 / PACK-EXPAND-024 / PACK-EXPAND-025 history, grouped-state
  and conditional-key caveats, CO_370 lookup result, legacy metadata
  disclosure and source-rights note.
- `ONTOLOGY-CROSSWALK.md`: 025 candidate lookup notes appended for all twelve
  characteristics (CO_370 inspected in full; none-found with nearest
  incompatible terms documented; no mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-025/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, remaining descriptors, caveats and CO_370 cross-references.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 112 records, source
  file hash, before/after counts, source verification and direct-to-main
  foundation metadata.
- `build_expand_025.py` — one-shot generator; asserts the 112-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_025.py` — eight regression tests.
- No earlier test was changed; the 024-era append-only tolerances already
  cover apple growth.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| apple | 28 trait slugs / 112 records | 12 traits / 48 records | 40 trait slugs / 160 records |

Added traits: 7 leaf blade length (`leaf-blade-length-upov14`, QN); 9 leaf
blade length/width ratio (`leaf-blade-length-width-ratio-upov14`, QN); 11 leaf
blade glossiness (`leaf-blade-glossiness-upov14`, QN); 15 leaf blade/petiole
length ratio (`leaf-petiole-length-ratio-upov14`, QN); 16 petiole extent of
anthocyanin colouration from base (`petiole-anthocyanin-extent-upov14`, QN);
19 flower stigma position relative to anthers
(`flower-stigma-position-upov14`, QN); 20 flower anthocyanin colouration at
base of filament (`flower-filament-anthocyanin-upov14`, QN); 21 young fruit
relative area of over colour (`young-fruit-over-colour-area-upov14`, QN);
27 fruit ribbing (`fruit-ribbing-upov14`, QN); 28 fruit crowning at calyx end
(`fruit-calyx-crowning-upov14`, QN); 31 fruit intensity of over colour
(`fruit-over-colour-intensity-upov14`, QN); 34 fruit conspicuousness of
stripes (`fruit-stripe-conspicuousness-upov14`, QN).

Programme snapshot on this commit: **45 packs, 3,534 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_025.py` | **OK** — 8 tests |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 225 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-025.json` | 0 defects; 3,534 records / 158 sources / 45 packs |

## Source-reading record

UPOV TG/14/10 Apple (2023-10-24) was already in the pack as source 01
(`sources/01-source.json`). The local 48-page PDF was re-hashed and matched
source 01's recorded SHA-256
(`905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16`). The text
layer was read for the Table of Characteristics (printed pp.8–26) and
Explanations 8.1/8.2 (printed pp.26–35), including keys (a)–(f) and the
individual Ad. notes for the twelve selected characteristics. Printed p.28
was also rendered and visually checked for the Ad. 7 leaf-measurement diagram
(blade width, blade length and petiole length marked; no numeric unit). The
CO_370 workbook (`scientific-library/resources/CO_370.xlsx`, 53 variables) was
also inspected directly for crosswalk evidence.

Only paraphrases and the characteristic/state facts needed for scales are
recorded; no table, figure or long quotation is reproduced. No source PDF or
spreadsheet is committed.

## Scientific and rights caveats

- **Grouped UPOV states.** All twelve 025 scales are grouped ordinal QN
  states; no numeric thresholds or measurement units are printed for these
  characteristics. Do not convert states to millimetres, percentages, angles,
  ratios or scores without declared study measurements. Retain measured
  values alongside states where taken.
- **Key (c) leaf sampling.** Chars. 7, 9, 11, 15 and 16 use fully developed
  leaves from the middle third of vigorous vegetative current-season shoots at
  stages 71–77. Ad. 7 (p.28) diagrams leaf blade width, leaf blade length and
  petiole length with no numeric unit; chars. 9 and 15 refer to Ad. 7. Chars.
  11 and 16 print no individual explanation; declare lighting, leaf position,
  sample number and scoring basis.
- **Key (d) flower timing and Ad. 20.** Chars. 19 (stages 60–65) and 20
  (stages 65–69) use second or subsequent flowers at the start of anther
  dehiscence. Ad. 20 also says observations should be made just after petal
  drop; preserve both printed instructions, declare the timing used and do not
  silently reconcile them. Char. 19 has three ordered states below/same
  level/above; char. 20 has five states from absent or very weak to very
  strong.
- **Young fruit (char. 21).** No key is printed; observe at stages 73–74. Nine
  grouped states run from absent or very small to very large; no Ad. 21 is
  printed. Keep distinct from mature-fruit over-colour area (char. 32) and do
  not algebraically map the scales.
- **Mature fruit (chars. 27, 28, 31, 34).** Key (e) ripe-for-eating fruits at
  stage 89; char. 31 also uses key (f) (over colour is the second colour
  flush over ground colour) and prints no absent/not-visible state. The source
  does not state bloom removal for char. 31. Chars. 27, 28 and 34 have
  absent or weak as state 1; char. 34 prints key (e) only. No Ad. notes are
  printed for these four; declare sampling, lighting, viewing conditions and
  assessment basis.
- **No invented units or states.** Do not invent numeric cut-offs, gloss
  units, reflectance scores, pigment concentrations, percentage area cut-offs,
  stripe counts, rib counts, angles, contrast scores or absent states.
- **Legacy metadata disclosed.** Records 01–16 (Wave 3 pending-packs) use
  short locators without a PDF SHA and `source_release: "2010"`; records
  17–64 (PACK-EXPAND-004) and 65–112 (PACK-EXPAND-024) include full PDF
  SHA-256 locators and `source_release: "TG/14/10 (2023-10-24)"`. All 112 are
  byte-unchanged. New 025 records use full SHA-256 locators,
  `source_release: "TG/14/10 (2023-10-24)"`, accessed date `2026-12-22` and
  `-upov14-` tokens.
- **CO_370 candidates are incompatible/none-found.** Full local workbook
  (53 variables) inspected; no mapping accepted. Sorter red-colour class
  counts (`CO_370:0000868–0000896`), fruit-size class counts
  (`CO_370:0000899–0000918`), flowering dates (`CO_370:0000924`,
  `CO_370:0000928`, `CO_370:0000931`) and russeting score
  (`CO_370:0000921`) differ in scale and/or concept; details are in
  `ONTOLOGY-CROSSWALK.md`.
- **Rights remain unverified.** `redistribution_allowed: false`; no PDF, table
  or figure is committed.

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

1. Continue apple from the same verified TG/14/10 source with the 11 remaining
   characteristics (fruit russet areas around stalk attachment, cheeks and eye
   basin; fruit lenticel number; stalk cavity depth; calyx eye; eye-basin depth
   and width; secondary flesh colour and its extent; pinkish/reddish
   flesh-colour distribution) in a bounded subsequent batch, preserving grouped
   scales and printed conditionality.
2. Continue other verified-source 16-slug packs with accessible manuals (one
   crop per mission): strawberry and oat local UPOV copies are available for
   future verification; retain CIMMYT bot-walled and PPV&FRA unreachable
   sources as documented gaps; soybean 1984 PDF is image-only and requires a
   visual/OCR decision.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-025` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `868dcb81a470f221a54e10ec87ed7cbbecb768af`
- Commit: the PACK-EXPAND-025 commit carrying this handoff on `main`
- Touched paths: apple pack (`crops/apple/0.1.0/`), 025 report directory, and
  `test_pack_expand_025.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
