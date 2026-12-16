# PACK-EXPAND-017 handoff

**Mission:** PACK-EXPAND-017 — sweetpotato boiled-root sensory completion.
**Status:** candidate research complete; stopped at the independent review
gate. No merge, approval or publication has occurred.
**Date:** 2026-12-16.
**Draft PR:** https://github.com/denishdholaria/bijmantra-library/pull/70
(base: `research/pack-expand-016-sweetpotato-quality`; draft, unmerged).

## Mission identity and collision check

`PACK-EXPAND-017` was verified unused **before** any file was created:

- `grep -R "PACK-EXPAND-017"` over the working tree returned no hits;
- no local or remote branch contains `017`;
- `gh pr list --state all --search 'PACK-EXPAND-017'` returned no pull
  request;
- the target path `scientific-library/phenotyping/crops/sweetpotato/0.1.0/`
  already existed, record suffixes 97–112 were free, and no new source file
  was needed;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was
reused.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `a6b1fac8704ad619ba211b6d6c3da6b376df7766` — PACK-EXPAND-014 |
| Open PRs | #68 (015, draft) and #69 (016, draft); both unmerged |
| 016 head used as base | `90c7a8316e4ff457f4c3d58678d4c63d0613ebd2` |
| Remote research branches | `origin/research/gss-013-general-standards` (merged as #67), `origin/research/pack-expand-015-legume-completions`, `origin/research/pack-expand-016-sweetpotato-quality` |
| Mission registry | no PACK-EXPAND-017 entry, branch, report or PR |
| Target pack | sweetpotato `0.1.0` — 24 trait slugs / 96 records before this mission |
| Target record slots | suffixes 97–112 free |
| Source | reuse `sources/02-source.json` (1991 full manual); no new source file |

The live remote state was fetched again immediately before writing. No
competing branch or pull request changed the sweetpotato pack, its records,
its manifest, its locks or the 017 report path.

## Branch, base and stacking

- **Branch:** `research/pack-expand-017-sweetpotato-sensory`
- **Foundation:** `research/pack-expand-016-sweetpotato-quality` at
  `90c7a8316e4ff457f4c3d58678d4c63d0613ebd2`
- **Foundation review status:** draft PR #69, **unmerged** at the time of
  writing. 016 is itself stacked on 015 (draft PR #68, unmerged), which is
  based on `main` at `a6b1fac`.

The stack is required for file/ID continuity in the same pack: 016 appended
suffixes 65–96; 017 appends 97–112. The missions are scientifically separable
(017 adds different descriptors and does not modify 016 records), so if an
earlier PR is rejected, rebase this branch onto the accepted foundation and
keep the 6.2.9 records.

**Recommended merge order:** #68 → #69 → this PR. Do not merge 015 or 016
records into 017 silently.

## What changed

### Pack records (16 new files, all appended)

`scientific-library/phenotyping/crops/sweetpotato/0.1.0/`

- 4 trait records, 4 method records, 4 scale records, 4 variable records —
  ID/file suffixes 97–112.
- Pre-existing 96 records are byte-unchanged.
- `manifest.json`: record list extended; source list unchanged (2 sources).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 112 records; 017 unresolved items and
  validation note recorded; the superseded 016 “6.2.9 out of scope” note is
  replaced with a history-preserving note.
- `README.md`: expansion history updated.
- `ONTOLOGY-CROSSWALK.md`: 017 candidate CO references added.

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-017/`

- `CROP-EXPANSION-REPORT.md` — crop-level result, source, additions,
  cross-references, caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission record hashes, before/after counts,
  foundation commit and PR status.
- `build_expand_017.py` — one-shot generator for reproducibility; it refuses
  to run against an already-expanded pack.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_017.py` — eight regression tests.
- No earlier test file needed editing: the 016 snapshot tests are already
  growth-tolerant, and the 015/014/002 tests allow only the named packs to
  grow.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sweetpotato | 24 trait slugs / 96 records | 4 traits / 16 records | 28 trait slugs / 112 records |

Programme snapshot on this branch: **45 packs, 3,202 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

Together with 016, this covers all of the manual's 6.2 Quality characteristics
section: 6.2.1–6.2.8 (chemistry and storage) and 6.2.9 (boiled-root sensory).

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 161 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py` | 3,202 records / 158 sources / 45 packs |

CI status for the draft PR is recorded on the pull request; it is not claimed
here until the checks complete.

## Source-reading record

The 1991 manual was retrieved from CGSpace item 10568/72951 as a 52-page PDF.
The PDF has no usable text layer, so the sensory section was read as rendered
page images at high resolution. The relevant pages are printed pp.77–78:

- 6.2.9 Boiled storage root — general protocol: commercial-size roots of
  approximately the same dimensions, totally immersed in boiling water for
  approximately the same time for all accessions compared; average score of at
  least three people recorded.
- 6.2.9.1 consistency — 1 watery through 9 very hard and non-cooked.
- 6.2.9.2 undesirable colour — 0 none through 9 purple (nominal).
- 6.2.9.3 texture — 1 dry, 3 somewhat dry, 5 intermediate, 7 moist, 9 very
  moist.
- 6.2.9.4 sweetness — 1 not at all sweet, 3 slightly sweet, 5 moderately
  sweet, 7 sweet.

The manual's suggested-methodology references were not relevant to this
section; the protocol is stated directly. Only paraphrases and state labels
needed for the scales are recorded; no table or figure is reproduced.

## Scientific and rights caveats

- **The boiling protocol is under-specified.** The source gives no root count,
  dimension tolerance, boiling duration, water temperature/altitude, cooling
  time or panel training. Studies must declare all of them.
- **The nominal colour scale cannot be averaged.** The source's general
  instruction to average at least three assessors is not meaningful for
  nominal classes; use the modal class or full distribution and declare the
  rule. This is a methodological caveat, not a correction of the source.
- **The ordinal scales are not linear.** Preserve the source codes; do not
  convert them to percentages, Brix, chemical sugar values or another
  source's 9-point scale.
- **Panel agreement is not reported.** No scorer-agreement, panel-training or
  laboratory-proficiency evidence exists; `experimental_verification` remains
  `none`.
- **Sensory scores are context-dependent.** Boiling time, root size, water
  composition and assessor background can change scores; do not pool values
  across undeclared protocols.
- **CO candidates are unapproved.** Consistency, undesirable colour and
  texture have matching descriptor xrefs; the workbook does not list their
  state labels. Sweetness is related-only because the CO variable uses a
  Gruneberg 2019 xref and a 9-point scale. No mapping is approved.
- **Rights remain unverified.** `redistribution_allowed: false`; no PDF or
  table is committed.

## Approvals

- Scientific approval: **0**
- Licence/rights approval: **0**
- Regulatory approval: **0**
- Publication approval: **0**
- Reviewer verdicts: **0**
- Merges: **0**

All new records are `status: candidate`, `evidence_class:
verified-primary`, with no reviewer field and no approval flag. Passing
structural validation is not scientific correctness or legal clearance.

## Suggested next work (not started)

1. Wait for independent review of PR #68, #69 and this PR; do not merge any of
   them.
2. If a further mission is authorised, a source-retrieval-gap report for the
   CIMMYT maize manuals (Anubis bot challenge) would document a real
   accessibility blocker without circumventing it.
3. Alternatively, use an accessible manual with a genuine nutrient or
   postharvest block; do not infer methods from this 1991 sensory section or
   transfer them to another crop.

## Audit trail

- Mission namespace: `PACK-EXPAND-017` (phenotyping crop-pack expansion)
- Branch: `research/pack-expand-017-sweetpotato-sensory`
- Foundation: `research/pack-expand-016-sweetpotato-quality` at
  `90c7a8316e4ff457f4c3d58678d4c63d0613ebd2` (draft PR #69, unmerged)
- Main at fork: `a6b1fac8704ad619ba211b6d6c3da6b376df7766`
- Commits: recorded in the branch history; the handoff follow-up records the
  draft PR link
- Draft PR: https://github.com/denishdholaria/bijmantra-library/pull/70
  (base: `research/pack-expand-016-sweetpotato-quality`; draft, unmerged)
- Touched paths: sweetpotato pack, 017 report directory, one new validation
  test file
- Merges or approvals performed: **none**
