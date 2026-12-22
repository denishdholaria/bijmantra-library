# PACK-EXPAND-022 handoff

**Mission:** PACK-EXPAND-022 — bambara groundnut vegetative evaluation
descriptor completion.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Date:** 2026-12-22.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-022` was verified unused **before** any file was created:

- `grep -R "PACK-EXPAND-022"` over `scientific-library` found no mission
  artefacts;
- no local or remote branch contains `022` (`git ls-remote --heads origin`
  showed only the unrelated pre-existing `research/pack-expand-017-sweetpotato-sensory`
  branch plus `main`/older merged branches);
- `gh pr list --state open` returned no pull requests;
- the target path `scientific-library/phenotyping/crops/bambara-groundnut/0.1.0/`
  already existed, record suffixes 65–104 were free, and no new source file
  was needed;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was
reused. The 001-era bambara records (suffixes 01–64) and locks were preserved
byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `8e1ea742b502c4b3b84c6700ad95f2af7bdb1be2` — PACK-EXPAND-021 direct commit |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-022 branch, report or PR |
| Target pack | bambara-groundnut `0.1.0` — 16 trait slugs / 64 records before this mission |
| Target record slots | suffixes 65–104 free (001-era ended at suffix 64) |
| Source | reuse `sources/01-source.json` (2000 full manual); local PDF SHA-256 re-verified MATCH; no new source file |

The live remote state was fetched before writing and rechecked before the
commit. No competing branch or pull request changed the bambara pack, its
records, its manifest, its locks or the 022 report path.

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `8e1ea742b502c4b3b84c6700ad95f2af7bdb1be2`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-022` on `main`.

## What changed

### Pack records (40 new files, all appended)

`scientific-library/phenotyping/crops/bambara-groundnut/0.1.0/`

- 10 trait records, 10 method records, 10 scale records, 10 variable records —
  ID/file suffixes 65–104.
- Pre-existing 64 records are byte-unchanged; embedded earlier lock values
  are unchanged.
- `manifest.json`: record list extended; source list unchanged (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged (one new scale description corrected in-session before commit and
  its lock hash set accordingly).
- `report.json`: totals updated to 104 records; 022 unresolved items and
  validation note recorded (count-derived continuous means, underspecified
  sampling, instruments/rounding, legacy release strings, CO_366
  discrepancies).
- `README.md`: refreshed from stale 16-record summary to current 104-record
  totals with PACK-EXPAND-001 and PACK-EXPAND-022 expansion history.
- `ONTOLOGY-CROSSWALK.md`: 022 candidate lookup notes added (ten CO_366
  candidate matches with discrepancy notes; no mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-022/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, remaining
  descriptors, caveats and cross-references.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 64 records,
  before/after counts, source verification and direct-to-main foundation
  metadata.
- `build_expand_022.py` — one-shot generator; asserts the 64-record pre-state
  and existing lock values before writing.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_022.py` — eight regression tests.
- `test_pack_expand_014.py` — `post_014_growth` adds `bambara-groundnut`.
- `test_pack_expand_015.py` — `post_015_growth` adds `bambara-groundnut`.

`test_pack_expand_001.py` required no change and passed.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| bambara-groundnut | 16 trait slugs / 64 records | 10 traits / 40 records | 26 trait slugs / 104 records |

Added vegetative evaluation descriptors: 8.1.1 peduncle length,
8.1.2 number of flowers per peduncle, 8.1.3 number of leaves,
8.1.4 terminal leaflet length, 8.1.5 terminal leaflet width,
8.1.6 petiole length, 8.1.10 internode length, 8.1.11 number of nodes per
stem, 8.1.12 number of branches per stem and 8.1.13 number of stems per plant.

Programme snapshot on this commit: **45 packs, 3,398 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 201 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-022.json` | 3,398 records / 158 sources / 45 packs |

## Source-reading record

The 2000 *Descriptors for bambara groundnut (Vigna subterranea)* was already
in the pack as source 01. The local PDF was re-hashed and matched source 01's
recorded SHA-256
(`711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9`). The text
layer was read for the English evaluation section 8.1 (printed pp.32–33):

- 8.1.1 Peduncle length [mm]: stage of open flower, average length of two
  peduncles of five healthy plants.
- 8.1.2 Number of flowers per peduncle: average of the 10 peduncles used in
  8.1.1.
- 8.1.3 Number of leaves: two weeks after first flowering, average number of
  10 plants.
- 8.1.4 Terminal leaflet length [mm], 8.1.5 width [mm], 8.1.6 Petiole length
  [mm]: 10 weeks after planting, average of three leaves at the fourth node of
  five healthy plants.
- 8.1.10 Internode length [mm]: 10 weeks after planting, average length of
  fourth internode of three longest stems of five healthy plants.
- 8.1.11 Number of nodes per stem, 8.1.12 Number of branches per stem: at
  harvest, average number of three stems of five healthy plants.
- 8.1.13 Number of stems per plant: at harvest, average number of five
  healthy plants.

Only paraphrases and the descriptor/unit facts needed for scales are
recorded; no table, figure or long quotation is reproduced.

## Scientific and rights caveats

- **Averaged counts are stored as continuous means.** The five count
  descriptors average across plants/stems/peduncles, so the result may be
  fractional. They use continuous scales with count-derived units and minimum
  0; do not force to integers without a declared rounding rule.
- **Sampling designs are underspecified.** 8.1.4–8.1.6 do not clarify whether
  three leaves were measured per plant (15 total) or another design; 8.1.10
  does not say whether the three longest stems were selected per plant or
  across the five plants, nor the counting direction from base/apex; 8.1.11
  and 8.1.12 do not give stem sampling design, node definition or branch
  definition (order, minimum length, reproductive/damaged branches); 8.1.13
  does not define a stem; 8.1.3 does not define which leaves are counted.
- **Instruments, rounding and border exclusions unstated.** All ten scales
  carry minimum 0 and no maximum; declare measurement instrument, precision
  and border-plant handling.
- **Distinct traits.** Keep stems per plant (8.1.13), branches per stem
  (8.1.12), nodes per stem (8.1.11) and leaf/leaflet measures separate; do not
  pool without a declared design.
- **Legacy metadata disclosed.** Records 01–16 use `source_release: "2000"`;
  records 17–64 use `"2000 (revision of IBPGR/IITA/GTZ 1987)"` and short
  SHA-prefixed locators. Left byte-unchanged; new 022 records use the revision
  release string, `-2000-` local-code token and full SHA-256 locators. README
  refreshed from stale minimum-pack summary.
- **CO candidates are unverified.** Local CO_366 workbook lookups only
  (sha256 `94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe`);
  all ten had candidate variable matches, with discrepancies noted for
  `CO_366:0000206` (method text says banner length) and `CO_366:0000203`
  (growth-stage field "Harvest" versus 10-week method text). None asserted as
  equivalent.
- **Rights remain unverified.** `redistribution_allowed: false`; no PDF or
  table is committed.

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

1. Continue bambara groundnut from the same verified 2000 source: 8.1.14 days
   to maturity; 8.2 yield descriptors (pod length/width, shell thickness in
   1/100 mm, shelling percentage, seeds per pod, yield g/m², seed length and
   width), noting 12% moisture basis where printed; 8.3 quality (protein, fat,
   carbohydrate % DW; method-unstated); 9.1/9.2 abiotic stress; then section 7
   photoperiod/banner/pigmentation and section 10 biotic descriptors.
2. Remaining full-manual 16-slug packs with accessible manuals (one crop per
   mission): sesame (76 pp, text extracted; verify/re-record SHA before use),
   coconut (only 5 pp available — verify completeness before expanding), then
   the rest. Keep CIMMYT bot-walled and PPV&FRA unreachable sources documented
   as gaps; soybean 1984 PDF is image-only and needs a visual/OCR decision.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-022` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `8e1ea742b502c4b3b84c6700ad95f2af7bdb1be2`
- Commit: the PACK-EXPAND-022 commit carrying this handoff on `main`
- Touched paths: bambara pack (`crops/bambara-groundnut/0.1.0/`), 022 report
  directory, `test_pack_expand_022.py`, and append-only growth tolerance in
  `test_pack_expand_014.py` and `test_pack_expand_015.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
