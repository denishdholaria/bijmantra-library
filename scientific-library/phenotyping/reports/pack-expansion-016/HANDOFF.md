# PACK-EXPAND-016 handoff

**Mission:** PACK-EXPAND-016 — sweetpotato quality/nutrition/postharvest
completion.
**Status:** candidate research complete; stopped at the independent review
gate. No merge, approval or publication has occurred.
**Date:** 2026-12-16.
**Draft PR:** https://github.com/denishdholaria/bijmantra-library/pull/69
(base: `research/pack-expand-015-legume-completions`; draft, unmerged).

## Mission identity and collision check

`PACK-EXPAND-016` was verified unused **before** any file was created:

- `grep -R "PACK-EXPAND-016"` over the working tree returned no hits;
- no local or remote branch contains `016`;
- `gh pr list --state all --search 'PACK-EXPAND-016'` returned no pull
  request;
- the target path `scientific-library/phenotyping/crops/sweetpotato/0.1.0/`
  already existed, and `sources/02-source.json` was free;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was
reused.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `a6b1fac8704ad619ba211b6d6c3da6b376df7766` — PACK-EXPAND-014 |
| Open PRs | #68 only — PACK-EXPAND-015 legume completions, **draft**, base `main`, head `research/pack-expand-015-legume-completions` |
| Remote research branches | `origin/research/gss-013-general-standards` (already merged as #67), `origin/research/pack-expand-015-legume-completions` |
| Mission registry | no PACK-EXPAND-016 entry, branch, report or PR |
| Target pack | sweetpotato `0.1.0` — 16 trait slugs / 64 records before this mission |
| Target source slot | `sources/02-source.json` free |

The live remote state was fetched again immediately before writing. No
competing branch or pull request changed the sweetpotato pack, its records,
its manifest, its locks or the 016 report path.

## Branch, base and stacking

- **Branch:** `research/pack-expand-016-sweetpotato-quality`
- **Foundation:** `research/pack-expand-015-legume-completions` at
  `e1006ee13232a230736f4e84dc3583e1f6ec6fe3`
- **Foundation review status:** draft PR #68, **unmerged** at the time of
  writing. The 015 branch itself is based on `main` at `a6b1fac`.

The branch is stacked deliberately. The missions are scientifically
independent — 016 does not modify any 015 record — but 015's programme
snapshot test asserts exact counts for all 45 packs. Adding sweetpotato
records requires extending that test, and the same one-line growth allowance
in `test_pack_expand_014.py` is touched by both missions. Stacking keeps both
pull requests green and makes the merge order explicit.

**Recommended merge order:** merge PR #68 first. The 016 draft PR can then be
retargeted/rebuilt onto `main`; the only overlap is the append-only growth
allowance already present in both branches. If #68 is rejected or
substantially rewritten, rebase 016 onto `main`, drop the 015 commits, and
either keep the legume completion out of scope or relax the 016
programme-threshold assertion to the 014 baseline. Do not merge 015's records
into 016 silently.

## What changed

### Pack records (32 new files, all appended)

`scientific-library/phenotyping/crops/sweetpotato/0.1.0/`

- 8 trait records, 8 method records, 8 scale records, 8 variable records —
  ID/file suffixes 65–96.
- Pre-existing 64 records are byte-unchanged.
- `manifest.json`: record list extended; new `sources/02-source.json` added.
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 96 records / 2 sources; `nutrient` and
  `postharvest` added to coverage domains; 016 unresolved items and
  validation note recorded.
- `README.md`: expansion history updated.
- `ONTOLOGY-CROSSWALK.md`: 016 candidate CO references added, with method and
  scale caveats.

### New source

`scientific-library/phenotyping/crops/sweetpotato/0.1.0/sources/02-source.json`

| Field | Value |
| --- | --- |
| Title | *Descriptors for sweet potato* |
| Publisher | CIP; AVRDC; IBPGR |
| Editor / release | Z. Huamán (ed.), 1991 |
| URL | https://hdl.handle.net/10568/72951 |
| PDF SHA-256 | `c03a5edf03c0bec726b82ce591af00c1f8daa761685b6c9adf23d4f8de3bd28f` |
| Access | Full original read as page images (no usable text layer); descriptors 6.2.1–6.2.8 on printed pp.75–76 (PDF pp.39–40) |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-016/`

- `CROP-EXPANSION-REPORT.md` — crop-level result, source, additions,
  cross-references, caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission record hashes, before/after counts,
  foundation commit and PR status.
- `build_expand_016.py` — one-shot generator for reproducibility; it refuses
  to run against an already-expanded pack.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_016.py` — seven regression tests.
- `test_pack_expand_002.py` — sweetpotato era-002 records filtered to suffix
  ≤ 64 so the 002 snapshot remains exact.
- `test_pack_expand_014.py` — 014 audit exact except 015's three legumes and
  016's sweetpotato, which may only grow.
- `test_pack_expand_015.py` — 015 audit exact except sweetpotato, which 016
  may only grow.

No earlier expected SHA-256 or lock value was rewritten.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sweetpotato | 16 trait slugs / 64 records | 8 traits / 32 records | 24 trait slugs / 96 records |

Programme snapshot on this branch: **45 packs, 3,186 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 153 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py` | 3,186 records / 158 sources / 45 packs |

CI status for the draft PR is recorded on the pull request; it is not claimed
here until the checks complete.

## Source-reading record

The 1991 manual was retrieved from CGSpace item 10568/72951 as a 52-page PDF.
The PDF has no usable text layer, so the quality section was read as rendered
page images at high resolution. The relevant pages are printed pp.75–76:

- 6.2.1 storage root dry matter content [%]
- 6.2.2 storage root nitrogen content [%], Kjeldahl
- 6.2.3 storage root crude fibre [% fresh weight]
- 6.2.4 storage root starch content [% dry weight]
- 6.2.5 storage root total alcohol soluble sugar content [%],
  phenol-sulfuric method suggested
- 6.2.6 storage root carotene content [mg/100 g fresh weight]
- 6.2.7 keeping quality of stored storage roots — 3 poor / 5 medium / 7 good
- 6.2.8 sprouting ability — count sprouts per root on ten average roots after
  30 days of storage

The manual's suggested-methodology references were recorded as citations but
were **not** retrieved or read. The records require studies to declare and
cite the exact assay.

**Deliberately out of scope:** the same section continues with 6.2.9 Boiled
storage root (consistency, undesirable colour, texture, sweetness). Those
sensory descriptors need a standardised cooking and panel protocol; they are
left for a separately scoped follow-up. This mission covers 6.2.1–6.2.8 only
and does not claim to have completed all of section 6.2.

## Scientific and rights caveats

- **Dry matter** has no prescribed method, formula, sample size or weight
  basis in the source.
- **Nitrogen** is elemental nitrogen, not protein. No nitrogen-to-protein
  conversion factor is encoded.
- **Crude fibre, starch, total sugar and carotene** cite suggested methods
  only by reference; those references were not inspected.
- **Basis is not always stated** for dry matter, nitrogen or total sugar.
  Studies must declare fresh versus dry weight; values from different bases
  must not be pooled.
- **Carotene** is not specified as beta-carotene; the analyte and calculation
  must be declared.
- **Keeping quality and sprouting ability** state no storage temperature,
  humidity, light or sample size (sprouting fixes 30 days and ten average
  roots only).
- **No field replication, laboratory proficiency, scorer agreement or
  storage-trial evidence** exists. `experimental_verification` remains
  `none`.
- **CO candidates are unapproved.** Crude fibre and keeping quality have the
  same descriptor xrefs; the keeping-quality workbook does not list its state
  labels, so the 3/5/7 match is unverified. The CO carotene metadata is
  internally inconsistent about fresh versus dry weight. No mapping is
  approved.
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

1. Wait for independent review of PR #68 and the 016 draft PR; do not merge either.
2. If a further mission is authorised, the remaining 6.2.9
   boiled-storage-root sensory descriptors (consistency, undesirable colour,
   texture, sweetness) could be added from the same 1991 manual, with a
   clearly documented cooking and panel protocol. That would require a fresh
   collision check and a new mission identifier; this handoff does not reserve
   one.
3. A source-retrieval-gap report for the CIMMYT maize manuals (Anubis bot
   challenge) would document a real accessibility blocker without
   circumventing it.
4. Alternatively, use an accessible manual with a genuine nutrient or
   postharvest block; do not infer methods from this 1991 quality section or
   transfer them to another crop.

## Audit trail

- Mission namespace: `PACK-EXPAND-016` (phenotyping crop-pack expansion)
- Branch: `research/pack-expand-016-sweetpotato-quality`
- Foundation: `research/pack-expand-015-legume-completions` at
  `e1006ee13232a230736f4e84dc3583e1f6ec6fe3` (draft PR #68, unmerged)
- Main at fork: `a6b1fac8704ad619ba211b6d6c3da6b376df7766`
- Commits: recorded in the branch history; the handoff follow-up records the
  draft PR link
- Draft PR: https://github.com/denishdholaria/bijmantra-library/pull/69
  (base: `research/pack-expand-015-legume-completions`; draft, unmerged)
- Touched paths: sweetpotato pack, 016 report directory, four validation test
  files
- Merges or approvals performed: **none**
