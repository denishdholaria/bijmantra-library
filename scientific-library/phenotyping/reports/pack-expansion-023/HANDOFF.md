# PACK-EXPAND-023 handoff

**Mission:** PACK-EXPAND-023 — sesame evaluation and seed-quality descriptor
completion.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Date:** 2026-12-22.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-023` was verified unused **before** any file was created:

- `grep -R "PACK-EXPAND-023"` over `scientific-library` found no mission
  artefacts;
- no local or remote branch contained `023` (`git ls-remote --heads origin`
  showed only `main`/older merged branches plus the pre-existing
  `research/pack-expand-017-sweetpotato-sensory`);
- `gh pr list --state open` returned no pull requests;
- the target path `scientific-library/phenotyping/crops/sesame/0.1.0/` already
  existed, suffixes 65–104 were free (007-era records ended at suffix 64), and
  no new source file was needed;
- the report path `scientific-library/phenotyping/reports/pack-expansion-023/`
  was free;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was reused.
The 64 pre-existing sesame records, their earlier lock values and source 01
were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `a96667f3c47db78907072ccf18fedbbfec82ace2` — PACK-EXPAND-022 direct commit |
| Working tree | clean and synced with `origin/main` before generation |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-023 branch, report or PR |
| Target pack | sesame `0.1.0` — 16 trait slugs / 64 records before this mission |
| Target record slots | suffixes 65–104 free |
| Source | reuse `sources/ipgri2004.json` (2004 full manual); local 76-page PDF SHA-256 re-verified MATCH; no new source file |

The live remote state was fetched before writing and rechecked before the
commit. No competing branch or pull request changed the sesame pack, its
records, manifest, locks or the 023 report path.

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `a96667f3c47db78907072ccf18fedbbfec82ace2`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-023` on `main`.

## What changed

### Pack records (40 new files, all appended)

`scientific-library/phenotyping/crops/sesame/0.1.0/`

- 10 trait records, 10 method records, 10 scale records, 10 variable records —
  ID/file suffixes 65–104.
- Pre-existing 64 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended; source list unchanged (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 104 records; coverage domains extended with
  `harvestability` and `biomass`; 023 unresolved items and validation note
  recorded (lodging ordinals, underspecified sampling, unprinted quality
  methods, verbatim units, legacy locators, absent sesame CO workbook, partial
  supersession of the earlier no-oil-records note).
- `README.md`: refreshed from the stale 16-record summary to current 104-record
  totals with Mission 030 / PACK-EXPAND-007 / PACK-EXPAND-023 history and
  caveats.
- `ONTOLOGY-CROSSWALK.md`: 023 candidate lookup notes added (ten descriptors
  marked index absent, not searched; no mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-023/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, remaining
  descriptors, caveats and cross-references.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 64 records, source file
  hash, before/after counts, source verification and direct-to-main foundation
  metadata.
- `build_expand_023.py` — one-shot generator; asserts the 64-record pre-state
  and existing lock values before writing.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_023.py` — eight regression tests.
- `test_pack_expand_007.py` — append-only `POST_007_GROWTH = {"sesame"}`
  tolerance; exact checks retained for all other packs and 007-era hashes.
- `test_pack_expand_014.py` — `post_014_growth` adds `sesame`.
- `test_pack_expand_015.py` — `post_015_growth` adds `sesame`.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sesame | 16 trait slugs / 64 records | 10 traits / 40 records | 26 trait slugs / 104 records |

Added evaluation/quality descriptors: 8.1.1 days to emergence, 8.1.3 stem
height from base to first branch, 8.1.4 distance from base of lowest branch to
first capsule, 8.1.5 lodging susceptibility (ordinal 0/3/5/7), 8.1.6 biomass
yield per plant, 8.1.7 seed yield per plant, 8.1.8 harvest index, 8.2.1 seed
crude protein content, 8.2.3 oil content and 8.3.1 dry matter content.

Programme snapshot on this commit: **45 packs, 3,438 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_023.py` | **OK** — 8 tests |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 209 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-023.json` | 3,438 records / 158 sources / 45 packs |

## Source-reading record

The 2004 *Descriptors for sesame (Sesamum spp.)* was already in the pack as
source 01 (`sources/ipgri2004.json`). The local 76-page PDF was re-hashed and
matched source 01's recorded SHA-256
(`b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9`). The text
layer was read for the English evaluation section 8.1–8.3 (printed pp.46–47):

- 8.1.1 Days to emergence [d]: number of days from planting or first irrigation
  until 50% seedling emergence.
- 8.1.3 Stem height from base to first branch [cm]: mean height of five random
  plants from the middle of the plot.
- 8.1.4 Distance from base of lowest branch to first capsule [cm]: mean of
  five random plants from the middle of the plot.
- 8.1.5 Lodging susceptibility [%]: scored at seed maturity (percentage of
  plants lodged) with states 0 none (all plants standing), 3 low, 5 medium,
  7 high.
- 8.1.6 Biomass yield per plant [g]: mean yield from five randomly selected
  plants at physiological maturity.
- 8.1.7 Seed yield per plant [g]: average seed yield from five randomly
  selected plants.
- 8.1.8 Harvest index [%]: ratio of total grain to total biological yield
  taken from randomly selected plants in a row.
- 8.2.1 Seed crude protein content [g/100g DW]: name and unit only printed.
- 8.2.3 Oil content [% DW]: briefly indicate the estimation method with
  relevant reference(s).
- 8.3.1 Dry matter content [g/100g DW]: name and unit only printed.

Only paraphrases and the descriptor/unit facts needed for scales are
recorded; no table, figure or long quotation is reproduced.

## Scientific and rights caveats

- **Lodging susceptibility is ordinal.** The printed `[%]` heading and
  percentage-of-plants-lodged wording do not define numeric cut-offs; only
  0/3/5/7 states exist. Do not treat the record as a continuous percentage or
  interpolate unprinted codes.
- **Sampling protocols are underspecified** (day-zero/50% emergence rule,
  stage for 8.1.3, branch/capsule definitions, lodged-plant definition,
  biomass parts and moisture basis, seed yield stage/moisture, harvest-index
  plant number and grain/biological yield definitions). Each method record
  lists declarations required per study.
- **Quality methods are unprinted.** 8.2.1 protein, 8.2.3 oil and 8.3.1 dry
  matter prescribe no assay or drying method; 8.2.3 requires the recorder to
  state method and references. Units are verbatim; 8.3.1's `g/100g DW` basis is
  ambiguous. Do not impute methods, conversion factors or moisture formulas from
  other crops.
- **No invented bounds.** Nine continuous scales carry minimum 0 and no
  maximum. Declare measurement instrument, precision and rounding; do not pool
  distinct yield/height/quality traits without a declared design.
- **Legacy metadata disclosed.** Records 01–16 (Mission 030) use short
  descriptor locators without a PDF SHA; records 17–64 (PACK-EXPAND-007)
  include full PDF SHA-256 locators. All 64 remain byte-unchanged; source 01
  unchanged. New 023 records use `-2004-` tokens, `source_release: "2004"` and
  full SHA-256 locators.
- **CO candidates are unavailable locally.** The tracked workbook registry has
  no sesame crop-ontology workbook; crosswalk records index absent (not
  searched), not external absence. No mapping is accepted.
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

1. Continue sesame from the same verified 2004 source: remaining characterization
   descriptors (seedling 7.1, seed shape 7.7.3, seed coat percentage 7.7.4,
   1000-seed weight 7.7.5), seed-quality 8.2.2 amino acids, 8.2.4 oil
   composition, 8.2.5 oil stability, 8.3.2 micronutrients, 8.3.3 anti-nutritional
   factors, then abiotic stress 9.1–9.8 and biotic stress 10.
2. Continue other 16-slug packs with accessible manuals (one crop per mission):
   coconut (only 5 pp available — verify completeness before expanding), then
   the remaining packs; retain CIMMYT bot-walled and PPV&FRA unreachable sources
   as documented gaps; soybean 1984 PDF is image-only and requires a
   visual/OCR decision.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-023` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `a96667f3c47db78907072ccf18fedbbfec82ace2`
- Commit: the PACK-EXPAND-023 commit carrying this handoff on `main`
- Touched paths: sesame pack (`crops/sesame/0.1.0/`), 023 report directory,
  `test_pack_expand_023.py`, and append-only snapshot tolerance in
  `test_pack_expand_007.py`, `test_pack_expand_014.py` and
  `test_pack_expand_015.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
