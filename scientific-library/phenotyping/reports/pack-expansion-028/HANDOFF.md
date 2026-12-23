# PACK-EXPAND-028 handoff

**Mission:** PACK-EXPAND-028 — remaining strawberry flower and fruit
descriptors from UPOV TG/22/11.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Research date:** 2026-12-22 (committed 2026-12-23 UTC).
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-028` was verified unused **before** any file was
created:

- `grep -R "PACK-EXPAND-028"` over `scientific-library` found no mission
  artefacts before the mission's own new files;
- `git ls-remote --heads origin | grep 028` showed no remote mission branch;
- `gh pr list --state open --json number,title,headRefName` returned `[]`;
- the live remote `origin/main` matched the local base commit
  `b2e2aeb467035f951204e32076641c730a159b1d` before generation;
- the target pack `scientific-library/phenotyping/crops/strawberry/0.1.0/`
  already existed, suffixes 113–176 were free (pre-existing records ended at
  suffix 112), and no new source file was needed;
- the report path `scientific-library/phenotyping/reports/pack-expansion-028/`
  was free;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was reused.
The 112 pre-existing strawberry records, their earlier lock values and source
01 were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `b2e2aeb467035f951204e32076641c730a159b1d` — PACK-EXPAND-027 direct commit |
| Working tree | clean and synced with `origin/main` before generation |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-028 branch, report or PR |
| Target pack | strawberry `0.1.0` — 28 trait slugs / 112 records before this mission |
| Target record slots | suffixes 113–176 free |
| Source | reuse `sources/01-source.json` (UPOV TG/22/11 Strawberry, 2023-08-31); local 40-page PDF SHA-256 re-verified MATCH; no new source file |

The live remote state was fetched before writing and rechecked before the
commit. No competing branch or pull request changed the strawberry pack, its
records, manifest, locks or the 028 report path.

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `b2e2aeb467035f951204e32076641c730a159b1d`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-028` on `main`.

## What changed

### Pack records (64 new files, all appended)

`scientific-library/phenotyping/crops/strawberry/0.1.0/`

- 16 trait records, 16 method records, 16 scale records, 16 variable records —
  ID/file suffixes 113–176.
- Pre-existing 112 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 176; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 176 records; `coverage_domains` remains
  `["morphology", "quality", "reproductive", "phenology"]`; 028 unresolved
  items and validation note recorded.
- `README.md`: refreshed to the 176-record / 44-trait total with Wave 3 /
  PACK-EXPAND-004 / PACK-EXPAND-027 / PACK-EXPAND-028 history, grouped-state
  semantics, keys (a)–(d) and no-key char. 44, asterisk status, Ad.
  21/23/29/30/31/33/34/36/37/38/39/41 and absent Ad. 22/24/25/44, QL 1/9
  encoding, CO_372 lookup results, legacy metadata disclosure and
  source-rights note.
- `ONTOLOGY-CROSSWALK.md`: 028 candidate lookup notes appended for all
  sixteen characteristics (CO_372 inspected in full; none-found or
  incompatible terms documented; no mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-028/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, CO_372 cross-references, legacy metadata and caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 112 records, source
  file hash, before/after counts, source verification and direct-to-main
  foundation metadata.
- `build_expand_028.py` — one-shot generator; asserts the 112-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_028.py` — eight regression tests.
- No earlier test file was changed for this mission: append-only strawberry
  tolerances introduced in 027 already cover growth past 112 records, and no
  expected SHA-256 or lock value was changed or test deleted.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| strawberry | 28 trait slugs / 112 records | 16 traits / 64 records | 44 trait slugs / 176 records |

Added traits: 21 flower size of calyx in relation to corolla
(`flower-calyx-size-relative-corolla-upov22`, QN); 22 flower stamen
(`flower-stamen-presence-upov22`, QL); 23 petal shape (`petal-shape-upov22`,
PQ); 24 petal ratio length/width (`petal-length-width-ratio-upov22`, QN); 25
petal colour of upper side (`petal-upper-side-colour-upov22`, PQ); 29 fruit
position of maximum width (`fruit-maximum-width-position-upov22`, QN); 30
fruit shape of apex (`fruit-apex-shape-upov22`, PQ); 31 fruit shape at calyx
end (`fruit-calyx-end-shape-upov22`, PQ); 33 fruit width of band without
achenes (`fruit-band-without-achenes-width-upov22`, QN); 34 fruit position of
achenes (`fruit-achene-position-upov22`, QN); 36 fruit density of achenes
(`fruit-achene-density-upov22`, QN); 37 fruit position of calyx attachment
(`fruit-calyx-attachment-position-upov22`, QN); 38 fruit attitude of sepals
(`fruit-sepal-attitude-upov22`, QN); 39 fruit diameter of calyx in relation to
diameter of fruit (`fruit-calyx-fruit-diameter-ratio-upov22`, QN); 41 fruit
colour of core (`fruit-core-colour-upov22`, PQ); 44 flowering runners
(`flowering-runners-upov22`, QL).

Strawberry now covers all 44 of the 44 characteristics of the UPOV TG/22/11
Table of Characteristics; none remain unused. Programme snapshot on this
commit: **45 packs, 3,690 records, 158 source files, 0 packs below 16 distinct
trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_028.py` | **OK** — 8 tests |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 249 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-028.json` | 0 defects; 3,690 records / 158 sources / 45 packs |

## Source-reading record

UPOV TG/22/11 Strawberry (2023-08-31) was already in the pack as source 01
(`sources/01-source.json`). The local 40-page PDF was re-hashed and matched
source 01's recorded SHA-256
(`f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f`). The text
layer was read for the Table of Characteristics (printed pp.8–19) and
Explanations 8.1/8.2 (printed pp.20–28), including keys (a)–(d) on p.20 and
the individual Ad. notes for the sixteen selected characteristics (Ad. 21,
23 p.24; Ad. 29 p.25; Ad. 30, 31, 33 p.26; Ad. 34, 36, 37, 38 p.27; Ad. 39, 41
p.28; no Ad. 22, 24, 25 or 44 printed). The CO_372 workbook
(`scientific-library/resources/CO_372.xlsx`, 132 variables) was also inspected
directly for crosswalk evidence.

Only paraphrases and the characteristic/state facts needed for scales are
recorded; no table, figure or long quotation is reproduced. No source PDF or
spreadsheet is committed.

## Scientific and rights caveats

- **Grouped UPOV states.** Nine new QN traits use grouped ordinal scales and
  five PQ traits use nominal scales; two QL traits (chars. 22, 44) use nominal
  printed notes 1 absent / 9 present. Do not recode QL notes to 0/1. No
  numeric thresholds, measurement units, colour-chart codes or pigment
  concentrations are printed for these characteristics. Do not convert states
  to calyx/corolla or calyx/fruit ratios, petal length/width cut-offs, petal
  colour codes, band-width millimetres, achene protrusion depths, achene
  density counts per area, calyx attachment depths, sepal attitude angles,
  core colour values or flowering-runner thresholds without a declared study
  measurement. Retain measured values alongside states where taken.
- **Keys and stages.** Chars. 21–25 use key (b): full flower, excluding the
  terminal flower, and the first flush of flowers for remontant varieties.
  Chars. 29–39 and 41 use key (d): picking ripeness, excluding terminal
  fruits of infructescences. Char. 44 prints no key in the Table of
  Characteristics; no timing is assumed and it must be declared.
- **Asterisk status.** Chars. 21, 22, 25, 34, 37, 38, 39 and 44 are
  asterisked (*) in the Table of Characteristics; chars. 23, 24, 29, 30, 31,
  33, 36 and 41 are not.
- **Individual explanations.** Ad. 21 p.24 diagrams the three calyx/corolla
  relations; no Ad. 22 is printed; Ad. 23 p.24 diagrams the four petal shapes;
  no Ad. 24 or Ad. 25 is printed; Ad. 29 p.25 diagrams the three maximum-width
  positions; Ad. 30 p.26 diagrams the five apex shapes; Ad. 31 p.26 diagrams
  the four calyx-end shapes and excludes the neck; Ad. 33 p.26 diagrams states
  1, 3, 5, 7 and 9 only; Ad. 34 p.27 directs observations on the central part
  of the fruit surface; Ad. 36 p.27 directs observations on the central part
  of the fruit by counting in a defined area [e.g. a 1 cm square] or visual
  assessment; Ad. 37 p.27 diagrams the three calyx attachment positions; Ad.
  38 p.27 diagrams the three sepal attitudes; Ad. 39 p.28 directs
  observations with the sepals held flat; Ad. 41 p.28 prints "See Ad. 40" and
  Ad. 40 p.28 states observations should be made excluding the core. No Ad.
  22, Ad. 24, Ad. 25 or Ad. 44 is printed. No numeric ratio cut-offs, angles,
  millimetres, densities or thresholds are printed; do not invent them.
- **Legacy metadata disclosed.** Records 01–16 (Wave 3 pending-packs) use
  short locators without a PDF SHA and `source_release: "2010"`; records 17–64
  (PACK-EXPAND-004) and 65–112 (PACK-EXPAND-027) include full PDF SHA-256
  locators and `source_release: "TG/22/11 (2023-08-31)"`. All 112 are
  byte-unchanged. New 028 records (113–176) use full SHA-256 locators,
  `source_release: "TG/22/11 (2023-08-31)"`, accessed date `2026-12-22` and
  `-upov22-` tokens.
- **CO_372 candidates are incompatible/none-found.** Full local workbook
  (132 variables) inspected; no mapping accepted. Rejected candidate-related
  older/coarser terms include calyx size `CO_372:0000005`, stamen
  presence/height `CO_372:0000095`, `CO_372:0000132`, `CO_372:0000400`,
  achene position `CO_372:0000052`, `CO_372:0000191`, calyx position
  `CO_372:0000013`, `CO_372:0000187`, calyx reflexion `CO_372:0000186`,
  `CO_372:0000185`, fruit flesh colour `CO_372:0000037`, bearing/flowering
  duration `CO_372:0000083`, `CO_372:0000189`, `CO_372:0000345`, runner number
  `CO_372:0000103`, `CO_372:0000131`, `CO_372:0000382` (trait
  `CO_372:0000104`), and overall fruit shape `CO_372:0000009`,
  `CO_372:0000163`. Petal shape/ratio/colour, band without achenes, achene
  density and flowering-runner presence are none-found. Details are in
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

1. Strawberry is now complete for all 44 TG/22/11 characteristics; no further
   strawberry TG/22/11 Table of Characteristics waves remain. Future
   strawberry work would need a different verified source or a documented
   revision, not more TG/22/11 characteristics.
2. Oat has a local UPOV copy for hash verification; retain CIMMYT bot-walled
   and PPV&FRA unreachable sources as documented gaps; soybean 1984 PDF is
   image-only and requires a visual/OCR decision.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-028` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `b2e2aeb467035f951204e32076641c730a159b1d`
- Commit: the PACK-EXPAND-028 commit carrying this handoff on `main`
- Touched paths: strawberry pack (`crops/strawberry/0.1.0/`), 028 report
  directory, `test_pack_expand_028.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
