# PACK-EXPAND-040 handoff

**Mission:** PACK-EXPAND-040 — ten 2004 sesame descriptors (petiole lengths,
petiole colour/hairiness/hair shape; extra-floral nectary development and
nectar colour; nodes to first flower; corolla length) from the *Descriptors
for sesame (Sesamum spp.)* manual.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Research date:** 2026-12-24.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-040` was verified unused **before** generation: the identifier
did not exist in `scientific-library`, no remote mission branch, report
directory or open pull request existed, live `origin/main` matched the local
base at preflight (`d21a06cb4a92c1d51b68fd6bd338f14a50d38788`), the target pack
`scientific-library/phenotyping/crops/sesame/0.1.0/` had 56 trait
slugs / 224 records with suffixes 225–264 free, and the seed-standards /
`GSS-###` stream was not touched. No competing branch or pull request changed
these paths. Live remote state was rechecked immediately before commit/push.

No existing mission identifier, branch, report directory or record was reused.
The 224 pre-existing sesame records, their earlier lock values and source
`ipgri2004.json` were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` at preflight | `d21a06cb4a92c1d51b68fd6bd338f14a50d38788` — PACK-EXPAND-039 |
| Working tree | clean before mission files were created; no other agents' changes present |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-040 branch, report or PR |
| Remote branches | existing unrelated `research/gss-013-general-standards`, `research/pack-expand-015-legume-completions`, `research/pack-expand-016-sweetpotato-quality`, `research/pack-expand-017-sweetpotato-sensory` unchanged |
| Target pack | sesame `0.1.0` — 56 trait slugs / 224 records before this mission |
| Target record slots | suffixes 225–264 free |
| Source | reuse `sources/ipgri2004.json` (2004 manual, legacy metadata); local full-manual PDF SHA-256 re-verified MATCH; no new source file |

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `d21a06cb4a92c1d51b68fd6bd338f14a50d38788`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-040` on `main`.

## What changed

### Pack records (40 new files, all appended)

`scientific-library/phenotyping/crops/sesame/0.1.0/`

- 10 trait records, 10 method records, 10 scale records, 10 variable records —
  ID/file suffixes 225–264.
- Pre-existing 224 records are byte-unchanged; embedded earlier lock values
  are unchanged; source `ipgri2004.json` is byte-unchanged.
- `manifest.json`: record list extended to 264; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: record total updated to 264; `coverage_domains` unchanged
  (six new traits map to existing `morphology`, four to existing `morphology`
  and `reproductive`); 040 unresolved items and validation note recorded.
- `README.md`: refreshed to the 264-record / 66-trait total with expansion
  history (including the 224-record / 56-trait and earlier snapshots) and
  updated candidate-only/no-mapping and legacy metadata caveats.
- `ONTOLOGY-CROSSWALK.md`: 040 entries appended for all ten descriptors
  recording index absent (not searched) because no local sesame CO workbook
  exists; no mapping accepted.

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-040/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, CO absence and legacy metadata caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 224 records, source
  file hash, before/after counts, source verification, CO workbook absence
  and direct-to-main foundation metadata.
- `build_expand_040.py` — one-shot generator; asserts the 224-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.
- This `HANDOFF.md`.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_040.py` — nine regression tests.
- No earlier test file was modified for this mission.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sesame | 56 trait slugs / 224 records | 10 traits / 40 records | 66 trait slugs / 264 records |

Added traits: 7.4.17 Petiole length of basal leaf [cm]
(`basal-leaf-petiole-length-2004`); 7.4.18 Petiole length at middle
(mid-level/mid-height) leaf [cm] (`middle-leaf-petiole-length-2004`); 7.4.19
Petiole length of top leaf [cm] (`top-leaf-petiole-length-2004`); 7.4.20
Petiole colour (`petiole-colour-2004`); 7.4.21 Petiole hairiness
(`petiole-hairiness-2004`); 7.4.22 Shape of petiole hair
(`petiole-hair-shape-2004`); 7.5.4 Extra-floral nectary development
(`extra-floral-nectary-development-2004`); 7.5.5 Extra-floral nectar colour
(`extra-floral-nectar-colour-2004`); 7.5.6 Number of nodes to first flower
(`nodes-to-first-flower-2004`); 7.5.7 Corolla length [mm]
(`corolla-length-2004`).

Programme snapshot on this commit: **45 packs, 4,114 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_040.py` | **OK** — 9 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_007.py ... test_pack_expand_040.py` (13 files) | **OK** — 99 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 356 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-040.json` | **0 defects**; 4,114 records / 158 sources / 45 packs; 4,114 unique ID/version pairs; all locks verified; minimum pack records 64 |

## Source-reading record

The 2004 IPGRI *Descriptors for sesame (Sesamum spp.)* was already in the pack
as source 01 (`sources/ipgri2004.json`, legacy metadata untouched). The local
full-manual PDF was re-hashed and matched source 01's recorded SHA-256
(`b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9`). The
layout text was read for characterization descriptors 7.4.17–7.4.22 (printed
p.37, PDF page 49) and 7.5.4–7.5.7 (printed p.38, PDF page 50). Figure pages
were confirmed by caption: Fig. 6 and Fig. 7 printed p.31, Fig. 10 printed
p.33, Fig. 17 printed p.38. No local sesame CO workbook exists among the 38
tracked `scientific-library/resources/CO_*.xlsx` workbooks (checked
2026-12-24).

Only paraphrases and descriptor/state facts needed for scales are recorded; no
table, figure or long quotation is reproduced. No source PDF or spreadsheet is
committed.

## Scientific and rights caveats

- **Stages and scopes as printed, never invented.** No stage is printed for any
  of the ten 040 descriptors, so none is asserted. `Observed on fully-formed,
  mature, leaves` (7.4.20) is a leaf condition and `Observed on the main stem`
  (7.5.6) is a scope, not plant stages. The section 7 preamble's notes (most
  observations at maximum vegetative growth stage/50% flowering unless
  otherwise specified; quantitative mean of at least five measurements per
  accession) are disclosed in method assumptions, not stored as stage.
- **Scale semantics preserved.** Nominal 7.4.20 [1,2,3,4,99] (green, greenish
  purple, purple, pink, 99 other in descriptor 7.8 Remarks; 99 is an other
  category, not a quantity), 7.4.22 [1,2,3] (short and straight, medium and
  straight, long and bent) and 7.5.5 [1,2,3] (light yellow, yellow, purple);
  ordinal 7.4.21 [0,3,5,7] (glabrous, weak or sparse, medium, strong or
  profuse; no intermediate codes) and 7.5.4 [1,2,3,4] (rudimentary, small,
  medium, large; ordered development/size classes, not linear measurements);
  continuous 7.4.17–7.4.19 in `cm` and 7.5.7 in `mm` with definitional minimum
  0 and no printed maximum; integer 7.5.6 with definitional minimum 0 and unit
  `nodes` (no unit printed). Do not average categorical or ordinal codes,
  interpolate states, convert ordinal codes to linear dimensions/degrees or
  treat 99 as a quantity without declared method.
- **Descriptor-specific caveats.** 7.4.17–7.4.19 print means of five leaves
  from the basal portion of the main stem, middle portion, or top of the main
  stem at five cm below the apex, with no stage, portion boundaries, source
  plant count, leaf positions/ages, petiole endpoints, fresh/dried state,
  instrument or rounding; the printed five-leaf means must be reconciled with
  the preamble default. 7.4.20 prints only the fully-formed mature leaf
  condition and states, with no lighting, colour reference, sample size or
  reviewer rule. 7.4.21 prints Fig. 6 (p.31) and Fig. 10 (p.33) with no stage,
  lighting, magnification, surface, density thresholds or sampling; 7.4.22
  prints Fig. 7 (p.31) with no stage, magnification, length thresholds or
  definition of bent. 7.5.4 prints Fig. 17 (p.38) and printed cross-reference
  (4.2.7) with no nectary location/organ, stage, lighting, magnification, size
  thresholds or sampling; 7.5.5 prints only the three nectar colours with no
  location, stage, secretion stage, lighting or colour reference; 7.5.6
  prints printed cross-reference (4.2.10) and main-stem scope with no starting
  node, node-counting rule, first-flower definition, stage, sample size,
  averaging basis or observer rule; 7.5.7 prints `Average of five fully
  developed flowers` with no definition of fully developed, flower position/
  age, sample plant count, corolla endpoints, calyx inclusion, fresh/dried
  state, stage, instrument or rounding, and the average-of-five must be
  reconciled with the preamble default.
- **Legacy metadata disclosed.** Records 01–16 (Mission 030) use short
  locators without a PDF SHA; records 17–64 (PACK-EXPAND-007) include the full
  PDF SHA-256 and locators with accessed date `2026-12-14`; records 65–104
  (PACK-EXPAND-023) use full SHA-256 locators, source_release `2004` and
  accessed date `2026-12-22`; records 105–144 (PACK-EXPAND-037), 145–184
  (PACK-EXPAND-038), 185–224 (PACK-EXPAND-039) and 225–264 (PACK-EXPAND-040)
  use `-2004-` tokens, source_release `2004`, accessed date `2026-12-24` and
  full PDF SHA-256 locators. All 224 pre-existing records remain byte-unchanged;
  source `ipgri2004.json` remains byte-unchanged.
- **CO mapping not accepted.** No local sesame workbook exists; crosswalk
  entries record index absent (not searched), not an external absence claim.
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

1. Remaining sesame manual descriptors include 7.5.1 days to flower
   initiation; 7.5.8–7.5.22 inflorescence descriptors (calyx colour/lobe/
   hairiness/hair shape; corolla hairiness/hair shape; interior corolla
   colour/pigmentation; lower lip colour; longest lip length; foveola; anther
   filament colour; anther connective tip gland; style length; 7.5.14 already
   encoded); remaining 7.6 capsule descriptors; 7.7.1 seed coat texture, 7.7.3
   seed shape, 7.7.4 seed coat percentage and 7.7.5 1000-seed weight;
   evaluation 8.2.2 amino acid composition, 8.2.4 oil composition, 8.2.5 oil
   stability, 8.3.2 micronutrients content and 8.3.3 anti-nutritional factors;
   and sections 9–14 stress, marker and cytological descriptors.
2. Other hash-verified local manuals (e.g. apple, coconut, grape, lentil, oat,
   quinoa, strawberry) still have unused descriptors; documented retrieval
   gaps (CIMMYT bot-walled manuals, PPV&FRA unreachable portal, image-only
   soybean 1984 PDF requiring visual/OCR reading) remain untackled without
   circumventing controls.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-040` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Preflight base: `d21a06cb4a92c1d51b68fd6bd338f14a50d38788`
- Base commit: `d21a06cb4a92c1d51b68fd6bd338f14a50d38788` (live `origin/main`
  before commit)
- Commit: the PACK-EXPAND-040 commit carrying this handoff on `main`
- Touched paths: sesame pack (`crops/sesame/0.1.0/records/` suffixes 225–264,
  `manifest.json`, `record-locks.sha256.json`, `report.json`, `README.md`,
  `ONTOLOGY-CROSSWALK.md`), mission reports under
  `reports/pack-expansion-040/`, and `validation/test_pack_expand_040.py`. No
  earlier test file was changed.
- Record/source preservation: 224 pre-existing records, earlier lock values
  and source `ipgri2004.json` byte-unchanged; no source PDF or table
  committed.
- Validation: see `VALIDATION-REPORT.md` (040 9 tests; targeted earlier 99;
  full validation suite 356; knowledge-operations 28; co-ingestion 26;
  `validate.py` PASS; postmerge 0 defects / 4,114 records / 158 sources /
  45 packs).
- Conflicts/uncertainties: none open on this mission's paths; source rights
  remain unverified; CO lookups record index absent; remaining manual
  descriptors are not started.
- Merges/approvals: none; no PR created or merged; no approvals granted.
