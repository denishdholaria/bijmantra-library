# PACK-EXPAND-026 handoff

**Mission:** PACK-EXPAND-026 — final apple fruit descriptors from UPOV
TG/14/10.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Date:** 2026-12-22.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-026` was verified unused **before** any file was created:

- `grep -R "PACK-EXPAND-026"` over `scientific-library` found no mission
  artefacts before the mission's own new files;
- `git ls-remote --heads origin | grep 026` showed no remote mission branch;
- `gh pr list --state open --json number,title,headRefName` returned `[]`;
- the live remote `origin/main` matched the local base commit
  `e3879908f92a128f20cff0bc98b6b697f2e0318c` before generation;
- the target pack `scientific-library/phenotyping/crops/apple/0.1.0/` already
  existed, suffixes 161–204 were free (pre-existing records ended at suffix
  160), and no new source file was needed;
- the report path `scientific-library/phenotyping/reports/pack-expansion-026/`
  was free;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was reused.
The 160 pre-existing apple records, their earlier lock values and source 01
were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `e3879908f92a128f20cff0bc98b6b697f2e0318c` — PACK-EXPAND-025 direct commit |
| Working tree | clean and synced with `origin/main` before generation |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-026 branch, report or PR |
| Target pack | apple `0.1.0` — 40 trait slugs / 160 records before this mission |
| Target record slots | suffixes 161–204 free |
| Source | reuse `sources/01-source.json` (UPOV TG/14/10 Apple, 2023-10-24); local 48-page PDF SHA-256 re-verified MATCH; no new source file |

The live remote state was fetched before writing and rechecked before the
commit. No competing branch or pull request changed the apple pack, its
records, manifest, locks or the 026 report path.

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `e3879908f92a128f20cff0bc98b6b697f2e0318c`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-026` on `main`.

## What changed

### Pack records (44 new files, all appended)

`scientific-library/phenotyping/crops/apple/0.1.0/`

- 11 trait records, 11 method records, 11 scale records, 11 variable records —
  ID/file suffixes 161–204.
- Pre-existing 160 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 204; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 204 records; `coverage_domains` remains
  `["morphology", "quality", "reproductive", "phenology"]`; 026 unresolved
  items and validation note recorded.
- `README.md`: refreshed to the 204-record / 51-trait total with Wave 3 /
  PACK-EXPAND-004 / PACK-EXPAND-024 / PACK-EXPAND-025 / PACK-EXPAND-026
  history, russet/lenticel/section/flesh-colour caveats, CO_370 lookup result,
  legacy metadata disclosure and source-rights note.
- `ONTOLOGY-CROSSWALK.md`: 026 candidate lookup notes appended for all eleven
  characteristics (CO_370 inspected in full; none-found with nearest
  incompatible terms documented; no mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-026/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, CO_370 cross-references and caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 160 records, source
  file hash, before/after counts, source verification and direct-to-main
  foundation metadata.
- `build_expand_026.py` — one-shot generator; asserts the 160-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_026.py` — eight regression tests.
- No earlier test was changed; the 024-era append-only tolerances and earlier
  lower-bound snapshots already cover apple growth.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| apple | 40 trait slugs / 160 records | 11 traits / 44 records | 51 trait slugs / 204 records |

Added traits: 35 fruit area of russet around stalk attachment
(`fruit-russet-stalk-attachment-upov14`, QN); 36 fruit area of russet on
cheeks (`fruit-russet-cheeks-upov14`, QN); 37 fruit area of russet around eye
basin (`fruit-russet-eye-basin-upov14`, QN); 38 fruit number of lenticels
(`fruit-lenticel-number-upov14`, QN); 40 fruit depth of stalk cavity
(`fruit-stalk-cavity-depth-upov14`, QN); 41 fruit calyx eye
(`fruit-calyx-eye-upov14`, QN); 42 fruit depth of eye basin
(`fruit-eye-basin-depth-upov14`, QN); 43 fruit width of eye basin
(`fruit-eye-basin-width-upov14`, QN); 46 fruit secondary color of flesh
(`fruit-flesh-secondary-colour-upov14`, PQ); 47 fruit extent of secondary
color of flesh (`fruit-flesh-secondary-colour-extent-upov14`, QN); 48 flesh
color distribution of pinkish or reddish coloration
(`fruit-flesh-reddish-distribution-upov14`, PQ).

Apple now covers all 51 characteristics of the UPOV TG/14/10 Table of
Characteristics. Programme snapshot on this commit: **45 packs, 3,578
records, 158 source files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_026.py` | **OK** — 8 tests |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 233 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-026.json` | 0 defects; 3,578 records / 158 sources / 45 packs |

## Source-reading record

UPOV TG/14/10 Apple (2023-10-24) was already in the pack as source 01
(`sources/01-source.json`). The local 48-page PDF was re-hashed and matched
source 01's recorded SHA-256
(`905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16`). The text
layer was read for the Table of Characteristics (printed pp.8–26) and
Explanations 8.1/8.2 (printed pp.26–35), including key (e) on p.26 and the
individual Ad. notes for the eleven selected characteristics (Ad. 35–38,
pp.32–33; Ad. 40, 42 and 43, p.34; Ad. 45–48, p.35; no Ad. 41 printed). The
CO_370 workbook (`scientific-library/resources/CO_370.xlsx`, 53 variables) was
also inspected directly for crosswalk evidence.

Only paraphrases and the characteristic/state facts needed for scales are
recorded; no table, figure or long quotation is reproduced. No source PDF or
spreadsheet is committed.

## Scientific and rights caveats

- **Grouped UPOV states.** Nine QN traits use grouped ordinal scales and two
  PQ traits use nominal scales; no numeric thresholds, measurement units,
  colour-chart codes or pigment concentrations are printed for these
  characteristics. Do not convert states to millimetres, percentages, counts,
  densities, angles or scores without declared study measurements. Retain
  measured values alongside states where taken.
- **Key (e) stage 89.** All eleven traits use ripe-for-eating fruits at stage
  89. Keep these distinct from earlier fruit stages (young fruit stages 73–74,
  green fruit) and from one-year-old shoot characteristics.
- **Russet areas (chars. 35–37).** Three states (absent or small, medium,
  large) with no percentage cut-offs. Ad. 35 defines russet as a dull brown
  rough finish on the skin and refers to Ad. 40. Ad. 36 observes the outer
  fruit skin between stalk cavity and eye basin (Ad. 40 lines e–f and a–b).
  Ad. 37 refers to Ad. 35 and Ad. 40. Declare lighting, fruit orientation,
  whether fruit was sectioned, sample number and scoring basis.
- **Lenticel number (char. 38).** Ad. 38 directs the central part of the fruit
  and allows either counting in a defined area (example 1 cm²) or visual
  density assessment; declare method, defined area, lighting, orientation and
  sample number. Do not confuse with shoot lenticels or lenticel-rot disorder
  counts.
- **Sectioned cavity / eye-basin traits (chars. 40, 42, 43).** Ad. 40 requires
  cutting through the central axis with a knife or scalpel, uses lines a–b and
  e–f at right angles to the fruit axis, marks e–g/f–h for stalk-cavity depth,
  a–c/b–d for eye-basin depth and a–b for eye-basin width, and uses the larger
  side for asymmetric or irregular sections. No numeric depth or width unit or
  cut-offs are printed; retain measurements alongside states.
- **Calyx eye (char. 41).** Closed, partially open, fully open. No Ad. 41 is
  printed; declare viewing angle, lighting, sample number and scoring basis.
- **Flesh colour (chars. 46–48).** Ad. 46 and Ad. 47 refer to Ad. 45: main
  colour is the largest surface area, secondary colour is the second largest,
  and the darker colour is treated as main where areas are too similar to
  decide reliably. Char. 46 has eight PQ colour states; char. 47 has five QN
  extent states and prints no explicit exclusion for fruits lacking secondary
  flesh colour (declare handling without inventing an extra state); char. 48
  has five PQ distribution states and is observed in cross section (Ad. 48).
  No colour-chart codes or pigment concentrations are printed.
- **Legacy metadata disclosed.** Records 01–16 (Wave 3 pending-packs) use
  short locators without a PDF SHA and `source_release: "2010"`; records
  17–64 (PACK-EXPAND-004), 65–112 (PACK-EXPAND-024) and 113–160
  (PACK-EXPAND-025) include full PDF SHA-256 locators and
  `source_release: "TG/14/10 (2023-10-24)"`. All 160 are byte-unchanged. New
  026 records use full SHA-256 locators,
  `source_release: "TG/14/10 (2023-10-24)"`, accessed date `2026-12-22` and
  `-upov14-` tokens.
- **CO_370 candidates are incompatible/none-found.** Full local workbook
  (53 variables) inspected; no mapping accepted. Russeting score
  `CO_370:0000921`, lenticel-rot count `CO_370:0000956`, size-class counts
  `CO_370:0000899–0000918`, quality variables (firmness, starch, acidity,
  sugar, juiciness, eating quality) and flesh-browning count `CO_370:0000971`
  differ in scale and/or concept; details are in `ONTOLOGY-CROSSWALK.md`.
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

1. Apple TG/14/10 coverage is complete (51/51 characteristics). No further
   apple expansion from this source is planned.
2. Continue other verified-source 16-slug packs with accessible manuals (one
   crop per mission): strawberry and oat local UPOV copies are available for
   future hash verification; retain CIMMYT bot-walled and PPV&FRA unreachable
   sources as documented gaps; soybean 1984 PDF is image-only and requires a
   visual/OCR decision.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-026` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `e3879908f92a128f20cff0bc98b6b697f2e0318c`
- Commit: the PACK-EXPAND-026 commit carrying this handoff on `main`
- Touched paths: apple pack (`crops/apple/0.1.0/`), 026 report directory, and
  `test_pack_expand_026.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
