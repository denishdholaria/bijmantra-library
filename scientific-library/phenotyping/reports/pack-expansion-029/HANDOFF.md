# PACK-EXPAND-029 handoff

**Mission:** PACK-EXPAND-029 — remaining oat primary-grain descriptors from
UPOV TG/20/11.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Research date:** 2026-12-23.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-EXPAND-029` was verified unused **before** any file was created:

- `grep -R "PACK-EXPAND-029"` over `scientific-library` found no mission
  artefacts before the mission's own new files;
- `git ls-remote --heads origin | grep 029` showed no remote mission branch;
- `gh pr list --state open --json number,title,headRefName` returned `[]`;
- the live remote `origin/main` matched the local base commit
  `034f27573698be5513b0e853e016ef0891d545c2` before generation;
- the target pack `scientific-library/phenotyping/crops/oat/0.1.0/` already
  existed, suffixes 65–88 were free (pre-existing records ended at suffix 64),
  and no new source file was needed;
- the report path `scientific-library/phenotyping/reports/pack-expansion-029/`
  was free;
- the seed-standards / `GSS-###` stream was not touched.

No existing mission identifier, branch, report directory or record was reused.
The 64 pre-existing oat records, their earlier lock values and source 01 were
preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` | `034f27573698be5513b0e853e016ef0891d545c2` — PACK-EXPAND-028 direct commit |
| Working tree | clean and synced with `origin/main` before generation |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-029 branch, report or PR |
| Target pack | oat `0.1.0` — 16 trait slugs / 64 records before this mission |
| Target record slots | suffixes 65–88 free |
| Source | reuse `sources/01-source.json` (UPOV TG/20/11 Oats, 2018-10-30); local 30-page PDF SHA-256 re-verified MATCH; no new source file |

The live remote state was fetched before writing and rechecked before the
commit. No competing branch or pull request changed the oat pack, its records,
manifest, locks or the 029 report path.

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `034f27573698be5513b0e853e016ef0891d545c2`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-029` on `main`.

## What changed

### Pack records (24 new files, all appended)

`scientific-library/phenotyping/crops/oat/0.1.0/`

- 6 trait records, 6 method records, 6 scale records, 6 variable records —
  ID/file suffixes 65–88.
- Pre-existing 64 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 88; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: totals updated to 88 records; `coverage_domains` unchanged
  (`["morphology", "quality", "phenology"]` plus the standing UPOV grouped
  states caveat string); 029 unresolved items and validation note recorded.
- `README.md`: refreshed to the 88-record / 22-trait total with Wave 3 /
  PACK-EXPAND-003 / PACK-EXPAND-029 history, grouped-state semantics, key (a)
  *A. sativa* only, stages 80-92 / 92, brown/black lemma condition, no
  asterisks, Ad. 16–19/21 p.18 and absent Ad. 20, QL 1/9 encoding, CO_350
  lookup results, legacy metadata disclosure and source-rights note.
- `ONTOLOGY-CROSSWALK.md`: 029 candidate lookup notes appended for all six
  characteristics (CO_350 inspected in full; none-found or incompatible terms
  documented; no mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-029/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, CO_350 cross-references, legacy metadata and caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 64 records, source
  file hash, before/after counts, source verification and direct-to-main
  foundation metadata.
- `build_expand_029.py` — one-shot generator; asserts the 64-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_029.py` — eight regression tests.
- Earlier tests changed only for append-only growth tolerance:
  `test_pack_expand_003.py` cutoff map gains `"oat": 64`;
  `test_pack_expand_014.py` `post_014_growth` and `test_pack_expand_015.py`
  `post_015_growth` gain `"oat"`. No expected SHA-256, embedded lock hash or
  record file was changed and no test was deleted.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| oat | 16 trait slugs / 64 records | 6 traits / 24 records | 22 trait slugs / 88 records |

Added traits: 16 primary grain hairiness of back of lemma
(`primary-grain-lemma-back-hairiness-upov20`, QL; brown/black lemma only);
17 primary grain hairiness of base
(`primary-grain-base-hairiness-upov20`, QN); 18 primary grain length of basal
hairs (`primary-grain-basal-hair-length-upov20`, QN); 19 primary grain
frequency of awns (`primary-grain-awn-frequency-upov20`, QN); 20 primary grain
length of lemma (`primary-grain-lemma-length-upov20`, QN); 21 primary grain
length of rachilla (`primary-grain-rachilla-length-upov20`, QN).

Oat now covers all 22 of the 22 characteristics of the UPOV TG/20/11 Table of
Characteristics; none remain unused. Programme snapshot on this commit:
**45 packs, 3,714 records, 158 source files, 0 packs below 16 distinct trait
slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_029.py` | **OK** — 8 tests |
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 257 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test*.py'` | **OK** — 26 tests |
| `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-029.json` | 0 defects; 3,714 records / 158 sources / 45 packs |

## Source-reading record

UPOV TG/20/11 Oats (2018-10-30) was already in the pack as source 01
(`sources/01-source.json`). The local 30-page PDF was re-hashed and matched
source 01's recorded SHA-256
(`6ac996e932121334a19803f218c9ff6003ed2a772fcd58d47b70aeb71c766db4`). The text
layer was read for the Table of Characteristics (printed pp.13–14), key (a)
in Explanations 8.1 (printed p.15) and the individual Ad. notes for the six
selected characteristics (Ad. 16–19 and Ad. 21 p.18; no Ad. 20 printed). The
CO_350 workbook (`scientific-library/resources/CO_350.xlsx`, 328 variables /
211 traits) was also inspected directly for crosswalk evidence.

Only paraphrases and the characteristic/state facts needed for scales are
recorded; no table, figure or long quotation is reproduced. No source PDF or
spreadsheet is committed.

## Scientific and rights caveats

- **Grouped UPOV states.** Five new QN traits use grouped ordinal scales and
  one QL trait (char. 16) uses nominal printed notes 1 absent / 9 present. Do
  not recode QL notes to 0/1. No numeric thresholds, measurement units,
  hair-count/density cut-offs, hair-length millimetres, awn-count/percentage
  cut-offs or lemma/rachilla length cut-offs are printed for these
  characteristics. Do not convert states to hair counts or densities,
  millimetres, awn counts or percentages, lemma/rachilla length values or
  other measurements without a declared study measurement. Retain measured
  values alongside states where taken.
- **Key (a) and stages.** All six additions (chars. 16–21) carry key (a),
  printed in Explanations 8.1 p.15, directing observations on *Avena sativa*
  L. only. Chars. 16–19 are recorded at stages 80-92; chars. 20–21 at stage
  92. The pack taxon also names *A. nuda* L.; species must be declared and
  these variables must not be applied to *A. nuda* without a separate sourced
  method.
- **Conditional char. 16.** Char. 16 is printed only for varieties with
  Seed: color of lemma brown or black (characteristic 1); Ad. 16 p.18 repeats
  the condition and diagrams states 1 absent and 9 present. Record the
  underlying lemma colour and do not apply char. 16 to varieties with white
  or yellow lemma.
- **Asterisk status.** None of chars. 16–21 is asterisked (*) in the Table of
  Characteristics.
- **Individual explanations.** Ad. 16 p.18 diagrams states 1 and 9; Ad. 17
  p.18 diagrams states 1, 3 and 5 (absent or weak, medium, strong); Ad. 18
  p.18 diagrams states 1, 3 and 5 (short, medium, long); Ad. 19 p.18 directs
  observing the mean number of awned grains in the panicle and prints no
  numeric awn-count, percentage or frequency cut-offs; Ad. 21 p.18 diagrams
  states 1, 3 and 5 (short, medium, long). No Ad. 20 is printed; char. 20
  prints no (+) and has states 1/3/5/7/9 (very short, short, medium, long,
  very long). No numeric ratio cut-offs, hairiness counts, lengths or other
  thresholds are printed; do not invent them.
- **Legacy metadata disclosed.** Records 01–16 (Wave 3 pending-packs) use
  short locators without a PDF SHA and `source_release: "2010"`; records 17–64
  (PACK-EXPAND-003) include full PDF SHA-256 locators,
  `source_release: "TG/20/11, 2018-10-30"` and accessed date `2026-12-14`. All
  64 are byte-unchanged. New 029 records (65–88) use full SHA-256 locators,
  `source_release: "TG/20/11, 2018-10-30"`, accessed date `2026-12-23` and
  `-upov20-` local-code tokens.
- **CO_350 candidates are incompatible/none-found.** Full local workbook (328
  variables / 211 traits) inspected; no mapping accepted. Near terms are
  incompatible or different organs/measures: grain/hull colour `CO_350:0000183`
  (trait `CO_350:0000069`) and `CO_350:0005053` (trait `CO_350:0005414`);
  grain plumpness `CO_350:0000160` (trait `CO_350:0000066`) and thousand-grain
  weight `CO_350:0000251` (trait `CO_350:0000078`); groat length trait
  `CO_350:0000129` (variables `CO_350:0000468`/`0000470`/`0000472`), kernel
  length trait `CO_350:0000138` (variables `CO_350:0000411`/`0000413`/`0000415`),
  groat width trait `CO_350:0000133` and groat/kernel ratio trait
  `CO_350:0000134`; kernels per spikelet `CO_350:0005054` (trait
  `CO_350:0005415`) and spikelets per panicle `CO_350:0005057` (trait
  `CO_350:0005418`). Details are in `ONTOLOGY-CROSSWALK.md`.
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

1. Oat is now complete for all 22 characteristics of UPOV TG/20/11; no further
   oat TG/20/11 Table of Characteristics waves remain. Future oat work would
   need a different verified source or a documented revision, not more
   TG/20/11 characteristics.
2. Check remaining crop packs whose source manuals are already held locally
   for any unused primary characteristics, and examine documented gaps
   (CIMMYT bot-walled manuals, PPV&FRA unreachable portal, image-only soybean
   1984 PDF requiring visual/OCR reading) without circumventing controls.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-029` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Base commit: `034f27573698be5513b0e853e016ef0891d545c2`
- Commit: the PACK-EXPAND-029 commit carrying this handoff on `main`
- Touched paths: oat pack (`crops/oat/0.1.0/`), 029 report directory,
  `test_pack_expand_029.py`, and growth-tolerance edits in
  `test_pack_expand_003.py`, `test_pack_expand_014.py`,
  `test_pack_expand_015.py`
- Merges or approvals performed: **none** (direct-to-main commit only)
