# PACK-EXPAND-020 handoff

**Mission:** PACK-EXPAND-020 — grape evaluation descriptor completion.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Date:** 2026-12-22.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-020` was verified unused **before** any file was created:

- `grep -R "PACK-EXPAND-020"` over `scientific-library` found no mission
  artefacts;
- no local or remote branch contains `020` (`git ls-remote --heads origin`);
- `gh pr list --state open` returned no pull requests;
- the target path `scientific-library/phenotyping/crops/grape/0.1.0/` already
  existed, record suffixes 65–104 were free, and no new source file was
  needed;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was
reused. The 004-era grape records (suffixes 01–64) and locks were preserved
byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `12a93b4726128690e37a032a21b333df8f1a1a6f` — PACK-EXPAND-019 direct commit |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-020 branch, report or PR |
| Target pack | grape `0.1.0` — 16 trait slugs / 64 records before this mission |
| Target record slots | suffixes 65–104 free (004-era ended at suffix 64) |
| Source | reuse `sources/01-source.json` (1997 full manual); local PDF SHA-256 re-verified MATCH; no new source file |

The live remote state was fetched before writing and rechecked before the
commit. No competing branch or pull request changed the grape pack, its
records, its manifest, its locks or the 020 report path.

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `12a93b4726128690e37a032a21b333df8f1a1a6f`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-020` on `main`.

## What changed

### Pack records (40 new files, all appended)

`scientific-library/phenotyping/crops/grape/0.1.0/`

- 10 trait records, 10 method records, 10 scale records, 10 variable records —
  ID/file suffixes 65–104.
- Pre-existing 64 records are byte-unchanged; embedded earlier lock values
  are unchanged.
- `manifest.json`: record list extended; source list unchanged (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 104 records; 020 unresolved items and
  validation note recorded, including the pre-existing `source_release:
  "2010"` metadata note.
- `README.md`: refreshed from stale 16-record summary to current 104-record
  totals with PACK-EXPAND-004 and PACK-EXPAND-020 expansion history.
- `ONTOLOGY-CROSSWALK.md`: 020 candidate CO_356 references added (candidate
  only; no mapping approved).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-020/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, remaining
  descriptors, caveats and cross-references.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 64 records,
  before/after counts, source retrieval and direct-to-main foundation
  metadata.
- `build_expand_020.py` — one-shot generator; asserts the 64-record pre-state
  and existing lock values before writing.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_020.py` — eight regression tests.
- `test_pack_expand_004.py` — 004-era grape counts scoped to suffix <=64
  (same append-only pattern as banana's suffix <=52 cap); pre-existing 004
  lock hashes and expectations intact.
- `test_pack_expand_014.py` — `post_014_growth` adds `grape`.
- `test_pack_expand_015.py` — `post_015_growth` adds `grape`.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| grape | 16 trait slugs / 64 records | 10 traits / 40 records | 26 trait slugs / 104 records |

Added evaluation descriptors (all stage 89, IPGRI 1997 manual printed
pp.39–41): 7.1.5 bunch length (ordinal 1/3/5/7/9), 7.1.6 berry thickness of
skin (ordinal 3/5/7), 7.1.7 berry pedicel length (ordinal 3/5/7), 7.1.8 berry
visibility of hilum (ordinal 1/2/3), 7.1.9 berry must yield (ordinal 1–5),
7.1.10 physiological stage of full maturity of the berry (ordinal 1/3/5/7/9),
7.1.11 growth of axillary shoots (ordinal 1/3/5/7/9), 7.1.12 shoot length of
internodes (ordinal 1/3/5/7/9), 7.1.13 percentage of berry set (ordinal
1/3/5/7/9), 7.1.14 single bunch weight (ordinal 1/3/5/7/9).

Programme snapshot on this commit: **45 packs, 3,318 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 185 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-020.json` | 3,318 records / 158 sources / 45 packs |

## Source-reading record

The 1997 IPGRI *Descriptors for Grapevine (Vitis spp.)* manual was already in
the pack as source 01. The local PDF was re-hashed and matched source 01's
recorded SHA-256
(`9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a`); it was
re-downloaded 2026-12-22 via CGSPACE DSpace REST bitstream
`23d2764b-dd2a-419e-b0b8-fd8ace0ed8c8` (item `10568/72784`) with an exact
hash match. The text layer was read for the English section 7.1 evaluation
descriptors on printed pp.39–41:

- Manual general rule: observations on 10 plants or parts of plants; BBCH
  stage [89] for these evaluation descriptors.
- 7.1.5 Bunch length (without peduncle): states 1/3/5/7/9, no cm thresholds.
- 7.1.6 Berry: thickness of skin (epidermis + hypodermis): states 3 thin
  (~100 µm), 5 medium (~175 µm), 7 thick (~250 µm), Fig. 21.
- 7.1.7 Berry: pedicel length: states 3/5/7, no mm thresholds.
- 7.1.8 Berry: visibility of hilum: states 1/2/3 unclear/slightly
  clear/very clear.
- 7.1.9 Berry: must yield: berries without pedicels, crushed, centrifuged at
  3000 rpm; states 1–5 (<50 to >90 ml juice/100 g berries).
- 7.1.10 Physiological stage of full maturity of the berry (maximum sugar
  content): states 1/3/5/7/9 very early to very late.
- 7.1.11 Growth of axillary shoots: shoots >2 cm, averaged within middle
  third of shoots close to the trunk; states 1/3/5/7/9.
- 7.1.12 Shoot: length of internodes: states 1 <60 mm to 9 >180 mm with
  printed ~90/~120/~150 mm midpoints.
- 7.1.13 Percentage of berry set (berries per bunch / flowers per
  inflorescence): states 1 <10% to 9 >80% with gaps.
- 7.1.14 Single bunch weight: mean of all bunches per shoot of 10 shoots;
  states 1 <100 g to 9 >1200 g with gaps.

Only paraphrases and the descriptor/unit/state facts needed for scales are
recorded; no table, figure or long quotation is reproduced.

## Scientific and rights caveats

- **Grouped ordinal classes only.** 7.1.5–7.1.14 are ordered class scales;
  do not average codes as linear measurements or interpolate across gaps.
- **Missing thresholds:** 7.1.5 and 7.1.7 print no cm/mm thresholds.
- **Class-range gaps:** 7.1.9 (for example 65–66 ml), 7.1.12 (between
  printed ranges), 7.1.13 (for example 10–20%), 7.1.14 (for example
  100–150 g); record measured values alongside classes and do not fill gaps.
- **7.1.6** skin thickness includes epidermis and hypodermis and depends on
  Fig. 21 (not reproduced); sectioning, device, berry count and position are
  unstated.
- **7.1.9** requires removal of pedicels and 3000 rpm centrifugation; do not
  pool with uncentrifuged/pressed yields; replicates and temperature are
  unstated.
- **7.1.10** is a relative phenology class (maximum sugar content), not a
  sugar concentration; measurement method and sampling interval are unstated;
  distinct from 7.1.17 must sugar and 7.1.4 berry ripening time.
- **7.1.11** counts only axillary shoots >2 cm and averages in the middle
  third near the trunk; no weighting formula printed.
- **7.1.13** denominator is flowers per inflorescence; flower-counting rules
  and treatment of aborted/damaged berries are unstated.
- **7.1.14** is the mean of all bunches per shoot of 10 shoots; distinct from
  7.1.15 single berry weight and 7.1.16 yield per hectare.
- **Sampling and landmarks are under-specified.** General sample rule is 10
  plants or parts of plants; declare actual sample and aggregation.
- **Pre-existing metadata note disclosed.** Records 01–16 carry
  `source_release: "2010"` although the source release is 1997; left
  byte-unchanged in this append-only mission. New 020 records use
  `source_release: "1997"`. README was refreshed from stale totals.
- **CO candidates are unapproved.** Local CO_356 workbook lookups only
  (sha256 `28eae3dc6dec259730fb818c41e634a3a60ef3271869d512204953bef8d9406f`);
  7.1.8 had no candidate; OIV-aligned candidates (7.1.5, 7.1.10–7.1.13)
  need scale-class and blank-stage checks; 7.1.6, 7.1.7, 7.1.9 and 7.1.14
  have terminology, state-range or scale conflicts.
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

1. Continue grape evaluation descriptors from the same verified 1997 source
   in a bounded batch: remaining 7.1.1–7.1.4, 7.1.15–7.1.19+ (single berry
   weight, yield, must sugar/acidity, rootstock canes), then later evaluation
   sections; also remaining section 6.1/6.2 characterization descriptors
   (e.g. 6.2.1 flower sex, 6.2.7–6.2.16 fruit/seed traits).
2. Remaining full-manual 16-slug packs with accessible manuals (one crop per
   mission): quinoa (verified 60 pp, hash matched), bambara-groundnut
   (57 pp, matched), sesame (76 pp, extracted), coconut (only 5 pp available
   -- verify completeness before expanding), then the rest.
3. Keep CIMMYT bot-walled manuals and PPV&FRA/India DUS unreachable portal
   documented as gaps rather than circumvented; soybean 1984 PDF is
   image-only and needs a visual/OCR reading decision.
4. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-020` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `12a93b4726128690e37a032a21b333df8f1a1a6f`
- Commit: the PACK-EXPAND-020 commit carrying this handoff on `main`
- Touched paths: grape pack (`crops/grape/0.1.0/`), 020 report directory,
  `test_pack_expand_020.py`, and append-only growth tolerance in
  `test_pack_expand_004.py`, `test_pack_expand_014.py`,
  `test_pack_expand_015.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
