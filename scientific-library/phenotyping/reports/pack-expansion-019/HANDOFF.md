# PACK-EXPAND-019 handoff

**Mission:** PACK-EXPAND-019 — maize deferred 1991 descriptor completion.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Date:** 2026-12-21.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-019` was verified unused **before** any file was created:

- `grep -R "PACK-EXPAND-019"` over the scientific library found only the
  prior 018 handoff suggestion (no mission artefacts);
- no local or remote branch contains `019` (`git ls-remote --heads origin`);
- `gh pr list --state open` returned no pull requests;
- the target path `scientific-library/phenotyping/crops/maize/0.1.0/` already
  existed, record suffixes 81–120 were free, and no new source file was
  needed;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was
reused. The 008-era maize records and locks were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `82368a47a09f2538b886ea028d4a940790f3210f` — PACK-EXPAND-018 direct commit |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-019 branch, report or PR |
| Target pack | maize `0.1.0` — 17 trait slugs / 96 records before this mission |
| Target record slots | suffixes 81–120 free (008-era ended at suffix 80) |
| Source | reuse `sources/08-source.json` (1991 full manual); local PDF SHA-256 re-verified MATCH; no new source file |

The live remote state was fetched before writing and rechecked before the
commit. No competing branch or pull request changed the maize pack, its
records, its manifest, its locks or the 019 report path.

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `82368a47a09f2538b886ea028d4a940790f3210f`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-019` on `main`.

## What changed

### Pack records (40 new files, all appended)

`scientific-library/phenotyping/crops/maize/0.1.0/`

- 10 trait records, 10 method records, 10 scale records, 10 variable records —
  ID/file suffixes 81–120.
- Pre-existing 96 records are byte-unchanged; embedded earlier lock values
  are unchanged.
- `manifest.json`: record list extended; source list unchanged (8 sources).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 136 records; `sources_checked` corrected
  from 7 to 8 to match the eight manifest source files (report hygiene fix,
  disclosed); 019 unresolved items and validation note recorded.
- `README.md`: refreshed from stale 56-record summary to current 136-record
  totals with 008 and 019 expansion history.
- `ONTOLOGY-CROSSWALK.md`: 019 candidate CO_322 references added (candidate
  only; no mapping approved).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-019/`

- `CROP-EXPANSION-REPORT.md` — crop-level result, source, additions, deferred
  descriptors, caveats and cross-references.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 96 records,
  before/after counts, direct-to-main foundation metadata and report hygiene.
- `build_expand_019.py` — one-shot generator; asserts the 96-record pre-state
  and existing lock values before writing.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_019.py` — eight regression tests.
- `test_pack_expand_008.py` — 008-era maize counts scoped to exclude later
  019 records; pre-existing 008 lock hashes and source-8 expectations intact.
- `test_pack_expand_014.py` — `post_014_growth` adds `maize`.
- `test_pack_expand_015.py` — `post_015_growth` adds `maize`.
- `test_maize_phenology_046.py` unchanged and passing.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| maize | 17 trait slugs / 96 records | 10 traits / 40 records | 27 trait slugs / 136 records |

Added descriptors: 4.1.6 foliage (ordinal 3/5/7), 4.1.7 number of leaves
above uppermost ear including ear leaf (integer), 4.1.8 tillering index
(continuous, tillers per plant), 4.1.12 sheath pubescence (ordinal 3/5/7),
4.1.13 tassel type (nominal 1–3), 4.2.3 kernel row arrangement (nominal 1–4),
4.3.3 1000 kernel weight (continuous, g, 10% moisture), 6.1.1 total leaves
per plant (integer), 6.1.2 leaf length (continuous, cm), 6.1.3 leaf width
(continuous, cm).

Programme snapshot on this commit: **45 packs, 3,278 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 177 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py` | 3,278 records / 158 sources / 45 packs |

## Source-reading record

The 1991 IBPGR/CIMMYT manual was already in the pack as source 08. The local
PDF was re-hashed and matched source 08's recorded SHA-256
(`bc82372cef2eb9c5660ac72460a8d159e1b6da4608a3e564f38e309cd0004d8e`). The
text layer was read for the English section 4 (printed pp.38–42) and section
6.1 (printed pp.44–45):

- 4.1.6 Foliage: rating of total leaf surface after milk stage on at least 20
  representative plants; states 3 small, 5 intermediate, 7 large.
- 4.1.7 Number of leaves above the uppermost ear including ear leaf: counted
  on at least 20 representative plants after milk stage.
- 4.1.8 Tillering index: average number of tillers per plant of more than 20
  representative plants at flowering.
- 4.1.12 Sheath pubescence: at flowering; states 3 sparse, 5 intermediate,
  7 dense.
- 4.1.13 Tassel type: at milk stage, see Fig. 1; states 1 primary,
  2 primary-secondary, 3 primary-secondary-tertiary.
- 4.2.3 Kernel row arrangement: use the uppermost ear, see Fig. 2; states
  1 regular, 2 irregular, 3 straight, 4 spiral.
- 4.3.3 1000 kernel weight [g]: adjusted to 10% moisture content.
- 6.1 intro: observe, when applicable, on at least 20 representative plants
  per accession.
- 6.1.1 Total number of leaves per plant: after flowering.
- 6.1.2 Leaf length [cm]: from ligule to apex on the leaf subtending the
  uppermost ear, after flowering.
- 6.1.3 Leaf width [cm]: mid-way along its length; measured on the same leaf
  as 6.1.2.

Only paraphrases and the descriptor/unit/state facts needed for scales are
recorded; no table, figure or long quotation is reproduced.

## Scientific and rights caveats

- **Sampling and landmarks are under-specified.** 4.1.6 leaf-surface
  benchmark, 4.1.7/6.1.1 leaf-count rules, 6.1.2 device/uppermost-ear rule,
  and sample size for 4.1.12/4.1.13/4.2.3 are unstated. 4.1.13 and 4.2.3
  depend on Figs. 1–2, which are not reproduced.
- **Sample-size wording matters:** 4.1.6/4.1.7/6.1 require at least 20
  representative plants, while 4.1.8 requires more than 20; do not pool as
  equivalent sample definitions.
- **1000 kernel weight 4.3.3** is adjusted to 10% moisture; selection,
  replication, drying and adjustment formula are unstated. Do not pool with
  unadjusted mass or 12.5% moisture-adjusted ontology candidates.
- **Leaf width 6.1.3 must use the same leaf as 6.1.2**; do not mix leaves.
- **Leaf counts and tillering index are distinct** (4.1.7, 6.1.1, 4.1.8).
- **Ordinal/nominal states** are ranks/categories; do not average nominal
  codes or treat ranks as linear without a stated scale use.
- **CO candidates are unapproved.** 6.1.2/6.1.3 match source landmarks;
  4.1.8/4.2.3 are strong candidates with stage/selection checks; 4.1.12,
  4.1.13 and 4.3.3 have scale, state or moisture-basis conflicts; 4.1.6,
  4.1.7 and 6.1.1 had no local candidate.
- **Report hygiene fix disclosed.** `report.json` `sources_checked` was
  corrected from 7 to 8; the manifest always had eight source files. README
  was also refreshed from stale 56-record totals.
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

1. Continue deferred maize 1991 descriptors with an explicit convention for
   ordered up-to-three-frequency nominal states (4.1.9, 4.3.1, 4.3.2) and
   derived ratios/links (6.1.4, 6.2.1), or add further 6.2/6.3 ear/kernel
   dimensions from the same verified source.
2. Remaining 16-slug packs with accessible full manuals (one crop per
   mission); keep CIMMYT bot-walled manuals and PPV&FRA portal unreachable
   documented as gaps rather than circumvented.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-019` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `82368a47a09f2538b886ea028d4a940790f3210f`
- Commit: the PACK-EXPAND-019 commit carrying this handoff on `main`
- Touched paths: maize pack (`crops/maize/0.1.0/`), 019 report directory,
  `test_pack_expand_019.py`, and append-only growth tolerance in
  `test_pack_expand_008.py`, `test_pack_expand_014.py`,
  `test_pack_expand_015.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
