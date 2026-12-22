# PACK-EXPAND-024 handoff

**Mission:** PACK-EXPAND-024 — apple characterization descriptors from UPOV
TG/14/10.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Date:** 2026-12-22.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-024` was verified unused **before** any file was created:

- `grep -R "PACK-EXPAND-024"` over `scientific-library` found no mission
  artefacts (outside the mission's own new report directory);
- `git ls-remote --heads origin | grep 024` showed no remote mission branch;
  the live remote contained only `main` and older merged branches plus the
  pre-existing `research/pack-expand-017-sweetpotato-sensory`;
- `gh pr list --state open --json number,title,headRefName` returned `[]`;
- the target path `scientific-library/phenotyping/crops/apple/0.1.0/` already
  existed, suffixes 65–112 were free (pre-existing records ended at suffix 64),
  and no new source file was needed;
- the report path `scientific-library/phenotyping/reports/pack-expansion-024/`
  was free;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was reused.
The 64 pre-existing apple records, their earlier lock values and source 01 were
preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `562d658a2f55250183583b0e225cd15fa4355268` — PACK-EXPAND-023 direct commit |
| Working tree | clean and synced with `origin/main` before generation (apart from the new 024 draft directory) |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-024 branch, report or PR |
| Target pack | apple `0.1.0` — 16 trait slugs / 64 records before this mission |
| Target record slots | suffixes 65–112 free |
| Source | reuse `sources/01-source.json` (UPOV TG/14/10 Apple, 2023-10-24); local 48-page PDF SHA-256 re-verified MATCH; no new source file |

The live remote state was fetched before writing and rechecked before the
commit. No competing branch or pull request changed the apple pack, its
records, manifest, locks or the 024 report path.

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `562d658a2f55250183583b0e225cd15fa4355268`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-024` on `main`.

## What changed

### Pack records (48 new files, all appended)

`scientific-library/phenotyping/crops/apple/0.1.0/`

- 12 trait records, 12 method records, 12 scale records, 12 variable records —
  ID/file suffixes 65–112.
- Pre-existing 64 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 112; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 112 records; `coverage_domains` remains
  `["morphology", "quality", "reproductive", "phenology"]` (all four already
  covered); 024 unresolved items and validation note recorded.
- `README.md`: refreshed from the stale 64-record summary to current
  112-record totals with Wave 3 / PACK-EXPAND-004 / PACK-EXPAND-024 history,
  grouped-state/conditional-key caveats, CO_370 lookup result, legacy metadata
  disclosure and source-rights note.
- `ONTOLOGY-CROSSWALK.md`: 024 candidate lookup notes added for all twelve
  characteristics (CO_370 inspected in full; none-found with nearest
  incompatible terms documented; no mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-024/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, remaining descriptors, caveats and CO_370 cross-references.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 64 records, source file
  hash, before/after counts, source verification and direct-to-main foundation
  metadata.
- `build_expand_024.py` — one-shot generator; asserts the 64-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_024.py` — eight regression tests.
- `test_pack_expand_004.py` — append-only `cutoff["apple"] = 64` tolerance;
  exact checks retained for other packs and pre-024 hashes.
- `test_pack_expand_014.py` — `post_014_growth` adds `apple`.
- `test_pack_expand_015.py` — `post_015_growth` adds `apple`.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| apple | 16 trait slugs / 64 records | 12 traits / 48 records | 28 trait slugs / 112 records |

Added traits: 3 tree habit (`tree-habit-upov14`, PQ, ramified only); 4
one-year-old shoot internode length (`shoot-internode-length-upov14`, QN); 8
leaf blade width (`leaf-blade-width-upov14`, QN); 12 leaf blade margin
incisions (`leaf-margin-incisions-upov14`, QN); 13 leaf blade shape in
cross-section (`leaf-blade-cross-section-upov14`, PQ); 14 petiole length
(`petiole-length-upov14`, QN); 18 flower petal arrangement
(`flower-petal-arrangement-upov14`, QN); 25 fruit height/diameter ratio
(`fruit-height-diameter-ratio-upov14`, QN); 30 fruit hue of over colour
(`fruit-over-colour-hue-upov14`, PQ); 33 fruit pattern of over colour
(`fruit-over-colour-pattern-upov14`, PQ); 44 fruit flesh firmness
(`fruit-flesh-firmness-upov14`, QN); 51 time of eating maturity
(`time-of-eating-maturity-upov14`, QN).

Programme snapshot on this commit: **45 packs, 3,486 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_024.py` | **OK** — 8 tests |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 217 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-024.json` | 0 defects; 3,486 records / 158 sources / 45 packs |

## Source-reading record

UPOV TG/14/10 Apple (2023-10-24) was already in the pack as source 01
(`sources/01-source.json`). The local 48-page PDF was re-hashed and matched
source 01's recorded SHA-256
(`905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16`). The text
layer was read for the Table of Characteristics (printed pp.8–25) and
Explanations 8.1/8.2 (printed pp.26–35), including keys (a)–(f) and the
individual Ad. notes for the twelve selected characteristics. The CO_370
workbook (`scientific-library/resources/CO_370.xlsx`, 53 variables) was also
inspected directly for crosswalk evidence.

Only paraphrases and the characteristic/state facts needed for scales are
recorded; no table, figure or long quotation is reproduced. No source PDF or
spreadsheet is committed.

## Scientific and rights caveats

- **Grouped UPOV states.** All twelve scales are ordinal or nominal grouped
  states; no numeric thresholds or measurement units are printed for these
  characteristics. Do not convert states to mm, cm, kg/cm², ratios or days
  without declared study measurements.
- **Conditional keys and stages.** Char. 3 is restricted to ramified tree type
  and key (a); char. 4 uses key (b) (middle third lateral dormant shoots in
  winter, vernier caliper per Ad. 4); chars. 8, 12, 13, 14 use key (c)
  (fully developed leaves from middle third of vigorous current-season shoots,
  stages 71–77; chars. 8 and 14 refer to Ad. 7; char. 12 uses predominant
  distal-half incision type); char. 18 uses key (d) (second or subsequent
  flowers at start of anther dehiscence, stages 60–65); fruit traits use key
  (e) ripe-for-eating fruit at stage 89; chars. 30 and 33 additionally use
  key (f) and Ad. 30 bloom removal.
- **No absent over-colour state.** The source prints no “absent”/“not visible”
  state for hue or pattern of over colour; declare how fruits lacking over
  colour are handled and do not invent an extra state. Ad. 33's diagram labels
  state 3 “only stripes (no flush)”; the table label “only stripes” is kept in
  the scale and the distinction is documented.
- **No Ad. 25 / no probe details.** Char. 25 prints no individual explanation
  Ad. 25; char. 44 may use a penetrometer (Ad. 44) but prints no probe, speed,
  sampling position, replication or force unit. Declare protocols and retain
  measurements alongside states where taken.
- **Eating maturity timing.** Char. 51 prints no key or BBCH stage code; eating
  maturity can occur on trees or in cold chambers and may be assessed by
  starch degradation (Ad. 51). Declare timing basis, storage conditions and
  criterion; keep distinct from chars. 49 and 50.
- **Legacy metadata disclosed.** Records 01–16 (Wave 3 pending-packs) use short
  locators without a PDF SHA and `source_release: "2010"`; records 17–64
  (PACK-EXPAND-004) include full PDF SHA-256 locators and `source_release:
  "TG/14/10 (2023-10-24)"`. All 64 are byte-unchanged. Record 18 notes that
  char. 3 was deferred; that note remains byte-unchanged and is operationally
  superseded by suffixes 65–68. New 024 records use full SHA-256 locators,
  `source_release: "TG/14/10 (2023-10-24)"`, accessed date `2026-12-22` and
  `-upov14-` tokens.
- **CO_370 candidates are incompatible/none-found.** Full local workbook
  inspected; no mapping accepted. Sorter red-colour class counts
  (`CO_370:0000868–0000896`), fruit-size class counts (`CO_370:0000899–0000918`),
  quantitative firmness (`CO_370:0000984`, `CO_370:0001005`), flowering/harvest
  dates, GDD index (`CO_370:0000934`), starch (`CO_370:0000980`,
  `CO_370:0001002`) and sensory taste score (`CO_370:0000998`) differ in scale
  and/or concept; details are in `ONTOLOGY-CROSSWALK.md`.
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

1. Continue apple from the same verified TG/14/10 source with the 23 remaining
   characteristics (leaf blade length, ratio and glossiness; petiole
   anthocyanin; flower stigma position and filament anthocyanin; young-fruit
   over-colour area; fruit ribbing and crowning; over-colour intensity and
   stripe conspicuousness; russet areas and lenticel number; stalk cavity;
   calyx eye and eye-basin dimensions; secondary flesh colour and its extent;
   pinkish/reddish flesh-colour distribution) in bounded subsequent batches,
   preserving grouped scales and printed conditionality.
2. Continue other verified-source 16-slug packs with accessible manuals (one
   crop per mission): strawberry and oat local UPOV copies are available for
   future verification; retain CIMMYT bot-walled and PPV&FRA unreachable
   sources as documented gaps; soybean 1984 PDF is image-only and requires a
   visual/OCR decision.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-024` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `562d658a2f55250183583b0e225cd15fa4355268`
- Commit: the PACK-EXPAND-024 commit carrying this handoff on `main`
- Touched paths: apple pack (`crops/apple/0.1.0/`), 024 report directory,
  `test_pack_expand_024.py`, and append-only snapshot tolerance in
  `test_pack_expand_004.py`, `test_pack_expand_014.py` and
  `test_pack_expand_015.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
