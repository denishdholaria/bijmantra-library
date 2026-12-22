# PACK-EXPAND-021 handoff

**Mission:** PACK-EXPAND-021 — quinoa evaluation/stress descriptor completion.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Date:** 2026-12-22.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-021` was verified unused **before** any file was created:

- `grep -R "PACK-EXPAND-021"` over `scientific-library` found no mission
  artefacts;
- no local or remote branch contains `021` (`git ls-remote --heads origin`);
- `gh pr list --state open` returned no pull requests;
- the target path `scientific-library/phenotyping/crops/quinoa/0.1.0/` already
  existed, record suffixes 65–104 were free, and no new source file was
  needed;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was
reused. The 003-era quinoa records (suffixes 01–64) and locks were preserved
byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `b9a1f27489d4cb437afc8edf35524ffa080e5e02` — PACK-EXPAND-020 direct commit |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-021 branch, report or PR |
| Target pack | quinoa `0.1.0` — 16 trait slugs / 64 records before this mission |
| Target record slots | suffixes 65–104 free (003-era ended at suffix 64) |
| Source | reuse `sources/01-source.json` (2013 full manual); local PDF SHA-256 re-verified MATCH; no new source file |

The live remote state was fetched before writing and rechecked before the
commit. No competing branch or pull request changed the quinoa pack, its
records, its manifest, its locks or the 021 report path.

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `b9a1f27489d4cb437afc8edf35524ffa080e5e02`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-021` on `main`.

## What changed

### Pack records (40 new files, all appended)

`scientific-library/phenotyping/crops/quinoa/0.1.0/`

- 10 trait records, 10 method records, 10 scale records, 10 variable records —
  ID/file suffixes 65–104.
- Pre-existing 64 records are byte-unchanged; embedded earlier lock values
  are unchanged.
- `manifest.json`: record list extended; source list unchanged (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 104 records; `coverage_domains` gains
  `abiotic-stress`; 021 unresolved items and validation note recorded,
  including the legacy `-2010-`/`source_release` metadata note.
- `README.md`: refreshed from stale minimum-pack summary to current 104-record
  totals with PACK-EXPAND-003 and PACK-EXPAND-021 expansion history.
- `ONTOLOGY-CROSSWALK.md`: 021 candidate lookup notes added (all ten
  descriptors none-found in local CO_367; no mapping approved).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-021/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, remaining
  descriptors, caveats and cross-references.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 64 records,
  before/after counts, source verification and direct-to-main foundation
  metadata.
- `build_expand_021.py` — one-shot generator; asserts the 64-record pre-state
  and existing lock values before writing.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_021.py` — eight regression tests.
- `test_pack_expand_003.py` — 003-era quinoa counts scoped to suffix <=64
  (same append-only pattern as barley's suffix <=36 cap); pre-existing 003
  lock hashes and expectations intact.
- `test_pack_expand_014.py` — `post_014_growth` adds `quinoa`.
- `test_pack_expand_015.py` — `post_015_growth` adds `quinoa`.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| quinoa | 16 trait slugs / 64 records | 10 traits / 40 records | 26 trait slugs / 104 records |

Added evaluation/stress descriptors: 8.2 emergence vigour (ordinal 1/2/3),
8.6 days to end of flowering (integer days), 8.7 days to milk stage (integer
days), 8.8 days to soft dough stage (integer days), 8.9 days to 50%
physiological maturity (integer days, minimum descriptor), 8.11 saponin
effusion (ordinal 0/3/5/7; printed "Eflusion of saponin"), 8.13 seed protein
content (continuous % DW, 0–100 bounds, minimum descriptor), 9.1 reaction to
frost, 9.3 reaction to drought and 9.5 reaction to hail (ordinal susceptibility
1/3/5/7/9; minimum descriptors are 9.1 and 9.3).

Programme snapshot on this commit: **45 packs, 3,358 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 193 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-021.json` | 3,358 records / 158 sources / 45 packs |

## Source-reading record

The 2013 *Descriptors for quinoa (Chenopodium quinoa Willd.) and wild
relatives* was already in the pack as source 01. The local PDF was re-hashed
and matched source 01's recorded SHA-256
(`ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d`). The text
layer was read for the English evaluation section 8 (printed pp.37–38) and
abiotic-stress section 9 (printed pp.38–39; scale on p.38):

- 8.2 Emergence vigour: vigour covers seed capabilities during seedling
  germination and emergence; states 1 low, 2 regular, 3 high.
- 8.6 Number of days to end of flowering [d]: from sowing until 100% of
  plants have opened flowers.
- 8.7 Number of days to milk stage [d]: from sowing until 50% of plants
  release whitish liquid if pressed.
- 8.8 Number of days to soft dough stage [d]: from sowing until 50% of plants
  have reached a soft dough appearance.
- 8.9 Number of days to 50% physiological maturity [d] (minimum): name only;
  no criterion printed.
- 8.11 "Eflusion of saponin": foam produced in test tubes after stirring 0.5 g
  sample in 5 ml distilled water; states 0 none, 3 few, 5 intermediate,
  7 many.
- 8.13 Seed protein content [% DW] (minimum): "Percentage of 100 g of dry seed
  weight."
- Section 9 preamble: scored under natural conditions, which should be clearly
  specified; susceptibility scale 1 very low or no visible sign of
  susceptibility, 3 low, 5 intermediate, 7 high, 9 very high.
- 9.1 Reaction to frost (minimum): recorded under natural conditions during
  cold or warm season.
- 9.3 Reaction to drought (minimum): recorded under natural conditions during
  diurnal period for at least four weeks.
- 9.5 Reaction to hail: no extra text.

Only paraphrases and the descriptor/unit/state facts needed for scales are
recorded; no table, figure or long quotation is reproduced.

## Scientific and rights caveats

- **Ordinal classes are not linear quantities.** Do not average 8.2 (1/2/3),
  8.11 (0/3/5/7) or 9.1/9.3/9.5 (1/3/5/7/9) codes as measurements.
- **Days-from-sowing counts.** 8.6–8.9 are integer day counts from sowing
  with 100% or 50% thresholds; observation frequency and rounding are
  unstated. 8.9 prints no physiological-maturity criterion; declare one.
- **8.2 emergence vigour** has no sample size, plot basis or scoring date.
- **8.11 saponin effusion** is printed "Eflusion of saponin"; source states
  0.5 g in 5 ml distilled water and 0/3/5/7 foam grades but no stirring
  time/speed, water temperature, tube dimensions, settling/reading time or
  replication. Distinct from binary saponin presence 8.10.
- **8.13 seed protein content** is % dry weight; assay method,
  nitrogen-to-protein conversion factor, grinding/subsampling and replication
  are unstated. Do not pool with fresh-weight percentages or g/kg forage crude
  protein.
- **Abiotic section 9** is scored under natural conditions only; frost covers
  cold or warm season, drought requires diurnal periods for at least four
  weeks, hail has no extra method text. Lower scores mean lower susceptibility
  (1 = very low/no visible sign; 9 = very high); do not invert accidentally.
  No symptoms, plant part, sample size or timing are printed.
- **Legacy metadata disclosed.** Records 01–64 use legacy `-2010-` local-code
  tokens; records 01–16 carry `source_release: "2010"` and records 17–64
  carry `source_release: "IPGRI quinoa descriptors book (descriptor numbering
  as printed)"`, although the manual is dated 2013. Left byte-unchanged; new
  021 records use `-2013-` and `source_release: "2013"`. README refreshed from
  stale totals.
- **CO candidates are unapproved.** Local CO_367 workbook lookups only
  (sha256 `a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`);
  all ten descriptors had no candidate; none was invented.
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

1. Continue quinoa descriptors from the same verified 2013 source: remaining
   characterization 7.5.x–7.9.x (stem, branching, leaf, panicle, grain
   perigonium/episperm/colour/thickness), abiotic 9.2 high temperature and
   9.4 high soil moisture, then biotic stress section 10. Defer 8.12 harvest
   index until the ambiguous printed formula is reviewed, and design a safe
   representation for 8.14 seed protein composition (amino-acid sub-list).
2. Remaining full-manual 16-slug packs with accessible manuals (one crop per
   mission): bambara-groundnut (57 pp, hash matched), sesame (76 pp,
   extracted; no prior recorded hash), coconut (only 5 pp available -- verify
   completeness before expanding), then the rest.
3. Keep CIMMYT bot-walled manuals and PPV&FRA/India DUS unreachable portal
   documented as gaps rather than circumvented; soybean 1984 PDF is image-only
   and needs a visual/OCR reading decision.
4. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-021` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `b9a1f27489d4cb437afc8edf35524ffa080e5e02`
- Commit: the PACK-EXPAND-021 commit carrying this handoff on `main`
- Touched paths: quinoa pack (`crops/quinoa/0.1.0/`), 021 report directory,
  `test_pack_expand_021.py`, and append-only growth tolerance in
  `test_pack_expand_003.py`, `test_pack_expand_014.py`,
  `test_pack_expand_015.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
