# PACK-EXPAND-018 handoff

**Mission:** PACK-EXPAND-018 — banana evaluation descriptor completion.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Date:** 2026-12-21.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-018` was verified unused **before** any file was created:

- `grep -R "PACK-EXPAND-018"` over the scientific library returned no hits;
- no local or remote branch contains `018`;
- `gh pr list --state all --search 'PACK-EXPAND-018'` returned no pull
  request;
- the target path `scientific-library/phenotyping/crops/banana/0.1.0/` already
  existed, record suffixes 65–100 were free, and no new source file was
  needed;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was
reused.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `f97d12688461819c9051f461f39c767f0b17b45e` — merge of PACK-EXPAND-017 |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-018 entry, branch, report or PR |
| Target pack | banana `0.1.0` — 16 trait slugs / 64 records before this mission |
| Target record slots | suffixes 65–100 free |
| Source | reuse `sources/02-source.json` (1996 full manual); local PDF SHA-256 re-verified MATCH; no new source file |

The live remote state was fetched before writing. No competing branch or pull
request changed the banana pack, its records, its manifest, its locks or the
018 report path.

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `f97d12688461819c9051f461f39c767f0b17b45e`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-018` on `main`.

## What changed

### Pack records (36 new files, all appended)

`scientific-library/phenotyping/crops/banana/0.1.0/`

- 9 trait records, 9 method records, 9 scale records, 9 variable records —
  ID/file suffixes 65–100.
- Pre-existing 64 records are byte-unchanged; embedded earlier lock values
  are unchanged.
- `manifest.json`: record list extended; source list unchanged (2 sources).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 100 records; `sources_checked` corrected
  from 1 to 2 to match the two manifest source files (report hygiene fix,
  disclosed in the crop report); 018 unresolved items and validation note
  recorded.
- `README.md`: expansion history updated.
- `ONTOLOGY-CROSSWALK.md`: 018 candidate CO_325 references added.

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-018/`

- `CROP-EXPANSION-REPORT.md` — crop-level result, source, additions,
  cross-references, caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission record hashes, before/after counts,
  direct-to-main foundation metadata.
- `build_expand_018.py` — one-shot generator for reproducibility; it asserts
  the 64-record pre-state and existing lock values before writing.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_018.py` — eight regression tests.
- `test_pack_expand_012.py` — 012-era banana counts scoped to suffix <= 64;
  source lookup by title; totals become lower bounds. Exact 012-era counts
  and lock values unchanged.
- `test_pack_expand_014.py` — `post_014_growth` adds `banana`.
- `test_pack_expand_015.py` — `post_015_growth` adds `banana`.
- `test_pack_expand_004.py` already scoped banana growth and needed no edit.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| banana | 16 trait slugs / 64 records | 9 traits / 36 records | 25 trait slugs / 100 records |

Added descriptors: 7.3 planting to shooting (days), 7.5 ratoon crop cycle 2
(days), 7.7 pseudostem girth (cm), 7.8 height of following ratoon (cm), 7.11
number of fruits (fruits per bunch), 7.13 fruit diameter (mm), 7.14 fruit
weight (g, derived average), 7.15 living (functional) leaves at flowering
(leaves), 7.16 living (functional) leaves at harvest (leaves).

Programme snapshot on this commit: **45 packs, 3,238 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 169 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py` | 3,238 records / 158 sources / 45 packs |

## Source-reading record

The 1996 IPGRI/INIBAP/CIRAD manual was already in the pack as source 02. The
local PDF was re-hashed and matched source 02's recorded SHA-256
(`ddf54efc27a3945a7e2900b60c0b32e581c56837b080aadeac7bce2e25cb1f1c`). The
text layer was read for section 7, printed pp.49–50:

- Section 7 intro: observations at harvest, when the first ripe fruit develops
  on the bunch; record mean and standard deviation.
- 7.1 Cycle under evaluation and 7.2 Number of plants evaluated are context,
  not encoded as traits.
- 7.3 Planting to shooting [d]: from planting until emergence of the first
  bract.
- 7.4 Plant crop cycle [d] exists in the 2010 packet; not duplicated.
- 7.5 Ratoon crop cycle 2 [d]: number of days between two successive
  harvests.
- 7.6 Pseudostem height [cm] duplicates the 2010 grouped concept; not added.
- 7.7 Pseudostem girth [cm]: measured at 1 m from base of pseudostem.
- 7.8 Height of following ratoon [cm]: base of pseudostem to last leaf axil.
- 7.9 Bunch weight [kg] and 7.10 Number of hands exist in the 2010 packet;
  not duplicated.
- 7.11 Number of fruits: no further printed detail.
- 7.12 Fruit length [cm] exists in the 2010 packet; not duplicated.
- 7.13 Fruit diameter [mm]: recorded on the central external fruit of the
  middle hand.
- 7.14 Fruit weight [g]: average, divide collective weight of the hands (cut
  from the peduncle) by number of fruits.
- 7.15 Number of living (functional) leaves at flowering.
- 7.16 Number of living (functional) leaves at harvest.

Only paraphrases and the descriptor/unit facts needed for scales are recorded;
no table or figure is reproduced. Section 8 (abiotic stress), section 9
(biotic stress), sections 10–13 (markers, cytology, genes) and the remaining
6.x morphological descriptors were not added; they remain deferred.

## Scientific and rights caveats

- **Section 7 context must be declared.** Cycle under evaluation (7.1),
  number of plants evaluated (7.2), mean and standard deviation, and any 7.15
  timing deviation.
- **Measurement definitions are under-specified.** Functional leaf threshold
  (7.15–7.16), fruit-diameter axis and position (7.13), circumference versus
  diameter and device (7.7), last-leaf-axil landmark (7.8), and number-of-
  fruits counting unit/incomplete-hand rule (7.11) must be declared by studies.
- **Fruit weight 7.14 is a derived average**, not an individual fruit weight;
  do not pool it with single-finger measurements.
- **Ratoon cycle 2 is distinct** from plant crop cycle and other ratoon cycles.
- **CO candidates are unapproved.** The pseudostem-girth CO candidate carries
  an internal 100 cm vs 75 cm conflict; fruit diameter CO specifies a lateral
  axis the source does not; living-leaf CO adds a ≥50% green-tissue threshold
  the source does not; number-of-fruits CO has calculated-vs-counting naming
  ambiguity. No mapping is approved.
- **Report hygiene fix disclosed.** `report.json` `sources_checked` was
  corrected from 1 to 2; the manifest always had two source files.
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

1. **PACK-EXPAND-019 — maize deferred descriptors.** Use the 1991
   IBPGR/CIMMYT manual already cited as maize source 8 (SHA
   `bc82372cef2eb9c5660ac72460a8d159e1b6da4608a3e564f38e309cd0004d8e`);
   first re-fetch and verify its SHA against the pack source, then add a
   bounded batch of deferred descriptors (e.g. 4.1.x, 4.2.x, 4.3.1–4.3.3,
   6.1.x). If retrieval is blocked, record a retrieval-gap report instead.
2. Remaining 16-slug packs with accessible full manuals (one crop per
   mission); keep CIMMYT bot-walled manuals and PPV&FRA portal unreachable
   documented as gaps rather than circumvented.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-018` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `f97d12688461819c9051f461f39c767f0b17b45e`
- Commit: the PACK-EXPAND-018 commit carrying this handoff on `main`
- Touched paths: banana pack (`crops/banana/0.1.0/`), 018 report directory,
  `test_pack_expand_018.py`, and append-only growth tolerance in
  `test_pack_expand_012.py`, `test_pack_expand_014.py`,
  `test_pack_expand_015.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
