# PACK-EXPAND-027 handoff

**Mission:** PACK-EXPAND-027 — strawberry stolon, leaf, petiole, stipule and
petal descriptors from UPOV TG/22/11.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Date:** 2026-12-22.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-027` was verified unused **before** any file was
created:

- `grep -R "PACK-EXPAND-027"` over `scientific-library` found no mission
  artefacts before the mission's own new files;
- `git ls-remote --heads origin | grep 027` showed no remote mission branch;
- `gh pr list --state open --json number,title,headRefName` returned `[]`;
- the live remote `origin/main` matched the local base commit
  `5c1781a244ad2a60ce2f646ec1c7719500a869a4` before generation;
- the target pack `scientific-library/phenotyping/crops/strawberry/0.1.0/`
  already existed, suffixes 65–112 were free (pre-existing records ended at
  suffix 64), and no new source file was needed;
- the report path `scientific-library/phenotyping/reports/pack-expansion-027/`
  was free;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was reused.
The 64 pre-existing strawberry records, their earlier lock values and source 01
were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `5c1781a244ad2a60ce2f646ec1c7719500a869a4` — PACK-EXPAND-026 direct commit |
| Working tree | clean and synced with `origin/main` before generation |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-027 branch, report or PR |
| Target pack | strawberry `0.1.0` — 16 trait slugs / 64 records before this mission |
| Target record slots | suffixes 65–112 free |
| Source | reuse `sources/01-source.json` (UPOV TG/22/11 Strawberry, 2023-08-31); local 40-page PDF SHA-256 re-verified MATCH; no new source file |

The live remote state was fetched before writing and rechecked before the
commit. No competing branch or pull request changed the strawberry pack, its
records, manifest, locks or the 027 report path.

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `5c1781a244ad2a60ce2f646ec1c7719500a869a4`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-027` on `main`.

## What changed

### Pack records (48 new files, all appended)

`scientific-library/phenotyping/crops/strawberry/0.1.0/`

- 12 trait records, 12 method records, 12 scale records, 12 variable records —
  ID/file suffixes 65–112.
- Pre-existing 64 records are byte-unchanged; embedded earlier lock values are
  unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 112; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 112 records; `coverage_domains` remains
  `["morphology", "quality", "reproductive", "phenology"]`; 027 unresolved
  items and validation note recorded.
- `README.md`: refreshed to the 112-record / 28-trait total with Wave 3 /
  PACK-EXPAND-004 / PACK-EXPAND-027 history, grouped-state, key/stage,
  asterisk, Ad. 5/11/18 absence, diagram-only incision depth, CO_372 lookup
  result, legacy metadata disclosure and source-rights note.
- `ONTOLOGY-CROSSWALK.md`: 027 candidate lookup notes appended for all twelve
  characteristics (CO_372 inspected in full; none-found or incompatible terms
  documented; char. 5 candidate-related variables still rejected for
  scale/stage/method differences; no mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-027/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, CO_372 cross-references, legacy metadata and caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 64 records, source
  file hash, before/after counts, source verification and direct-to-main
  foundation metadata.
- `build_expand_027.py` — one-shot generator; asserts the 64-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_027.py` — eight regression tests.
- `test_pack_expand_004.py` — era-004 suffix cutoff map extended to pin
  strawberry to suffixes ≤ 64 so the earlier assertions ignore 027 additions.
- `test_pack_expand_014.py` and `test_pack_expand_015.py` — `"strawberry"`
  added to the append-only post-snapshot growth sets.
- No expected SHA-256 or lock value was changed; no test was deleted.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| strawberry | 16 trait slugs / 64 records | 12 traits / 48 records | 28 trait slugs / 112 records |

Added traits: 5 plant number of stolons (`plant-stolon-number-upov22`, QN);
6 stolon intensity of anthocyanin coloration
(`stolon-anthocyanin-intensity-upov22`, QN); 9 leaf rugosity
(`leaf-rugosity-upov22`, QN); 10 leaf glossiness (`leaf-glossiness-upov22`,
QN); 11 terminal leaflet length in relation to width
(`terminal-leaflet-length-width-ratio-upov22`, QN); 12 terminal leaflet shape
of base (`terminal-leaflet-base-shape-upov22`, PQ); 13 terminal leaflet margin
(`terminal-leaflet-margin-upov22`, QN); 14 terminal leaflet depth of incisions
of margin (`terminal-leaflet-margin-incision-depth-upov22`, QN); 15 leaf
profile in cross-section (`leaf-cross-section-profile-upov22`, QN); 17 petiole
attitude of hairs (`petiole-hair-attitude-upov22`, QN); 18 stipule intensity
of anthocyanin coloration (`stipule-anthocyanin-intensity-upov22`, QN); 20
flower arrangement of petals (`flower-petal-arrangement-upov22`, QN).

Strawberry now covers 28 of the 44 characteristics of the UPOV TG/22/11 Table
of Characteristics; 16 remain unused (chars. 21, 22, 23, 24, 25, 29, 30, 31,
33, 34, 36, 37, 38, 39, 41, 44). Programme snapshot on this commit: **45 packs,
3,626 records, 158 source files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_027.py` | **OK** — 8 tests |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 241 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-027.json` | 0 defects; 3,626 records / 158 sources / 45 packs |

## Source-reading record

UPOV TG/22/11 Strawberry (2023-08-31) was already in the pack as source 01
(`sources/01-source.json`). The local 40-page PDF was re-hashed and matched
source 01's recorded SHA-256
(`f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f`). The text
layer was read for the Table of Characteristics (printed pp.8–19) and
Explanations 8.1/8.2 (printed pp.20–28), including keys (a)–(d) on p.20 and
the individual Ad. notes for the twelve selected characteristics (Ad. 6 p.20;
Ad. 9, 10 p.21; Ad. 12–15 p.22; Ad. 17, 20 p.23; no Ad. 5, 11 or 18 printed).
The Ad. 14 p.22 diagram was inspected as an image to confirm it prints arrows
without numeric cut-offs or unit. The CO_372 workbook
(`scientific-library/resources/CO_372.xlsx`, 132 variables) was also inspected
directly for crosswalk evidence.

Only paraphrases and the characteristic/state facts needed for scales are
recorded; no table, figure or long quotation is reproduced. No source PDF or
spreadsheet is committed.

## Scientific and rights caveats

- **Grouped UPOV states.** Eleven QN traits use grouped ordinal scales and one
  PQ trait (char. 12) uses a nominal scale; no numeric thresholds, measurement
  units, colour-chart codes or pigment concentrations are printed for these
  characteristics. Do not convert states to runner counts, pigment
  concentrations, gloss/reflectance values, leaflet ratio cut-offs, curvature
  angles, incision-depth millimetres, hair-angle degrees or petal-overlap
  measurements without declared study measurements. Retain measured values
  alongside states where taken.
- **Keys and stages.** Chars. 5 and 6 use key (c) at the end of bearing of
  non-remontant varieties; the source prints no timing for remontant varieties,
  so declare handling. Chars. 9–15, 17 and 18 use key (a): shortly before the
  beginning of fruit ripening, with leaf observations on fully developed
  leaves. Char. 20 uses key (b): full flower, excluding the terminal flower,
  and the first flush of flowers for remontant varieties.
- **Asterisk status.** Chars. 9, 10, 11, 17 and 20 are asterisked (*) in the
  Table of Characteristics; chars. 5, 6, 12, 13, 14, 15 and 18 are not.
- **Individual explanations.** Ad. 6 p.20 directs the middle third of the
  stolons; Ad. 9 p.21 diagrams five rugosity states; Ad. 10 p.21 directs the
  upper side of the leaf; Ad. 12 and Ad. 13 p.22 diagram base shapes and
  margin types; Ad. 14 p.22 diagrams depth of margin incisions with arrows but
  no numeric cut-offs or unit; Ad. 15 p.22 diagrams cross-section profiles;
  Ad. 17 p.23 diagrams hair attitudes; Ad. 20 p.23 diagrams petal
  arrangements. No Ad. 5, Ad. 11 or Ad. 18 is printed. No numeric stolon
  counts, pigment concentrations, gloss values, ratio cut-offs, angles,
  millimetres or overlap measurements are printed; do not invent them.
- **Legacy metadata disclosed.** Records 01–16 (Wave 3 pending-packs) use
  short locators without a PDF SHA and `source_release: "2010"`; records 17–64
  (PACK-EXPAND-004) include full PDF SHA-256 locators and
  `source_release: "TG/22/11 (2023-08-31)"`. All 64 are byte-unchanged. New
  027 records (65–112) use full SHA-256 locators,
  `source_release: "TG/22/11 (2023-08-31)"`, accessed date `2026-12-22` and
  `-upov22-` tokens.
- **CO_372 candidates are incompatible/none-found.** Full local workbook
  (132 variables) inspected; no mapping accepted. Char. 5 has candidate-related
  runner-number variables `CO_372:0000103`, `CO_372:0000131` and
  `CO_372:0000382`, all differing in scale/stage/method; nearest terms for
  other traits are fruit skin gloss `CO_372:0000033`, leaf pubescence
  `CO_372:0000413`, flower petal number `CO_372:0000173`, plant habit
  `CO_372:0000138`/`0000139` and fruit total anthocyanin `CO_372:0000079`;
  other traits are none-found. Details are in `ONTOLOGY-CROSSWALK.md`.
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

1. Strawberry still has 16 unused TG/22/11 characteristics (chars. 21, 22, 23,
   24, 25, 29, 30, 31, 33, 34, 36, 37, 38, 39, 41, 44); continue in bounded
   waves from the same hash-verified source 01.
2. Oat also has a local UPOV copy for hash verification; retain CIMMYT
   bot-walled and PPV&FRA unreachable sources as documented gaps; soybean 1984
   PDF is image-only and requires a visual/OCR decision.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-027` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `5c1781a244ad2a60ce2f646ec1c7719500a869a4`
- Commit: the PACK-EXPAND-027 commit carrying this handoff on `main`
- Touched paths: strawberry pack (`crops/strawberry/0.1.0/`), 027 report
  directory, `test_pack_expand_027.py`, and append-only growth tolerances in
  `test_pack_expand_004.py`, `test_pack_expand_014.py` and
  `test_pack_expand_015.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
