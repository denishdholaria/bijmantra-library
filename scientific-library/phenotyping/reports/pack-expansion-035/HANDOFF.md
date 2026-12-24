# PACK-EXPAND-035 handoff

**Mission:** PACK-EXPAND-035 — ten 2000 bambara groundnut evaluation
descriptors (yield, seed dimensions and seed quality) from the
*Descriptors for bambara groundnut (Vigna subterranea)* manual.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Research date:** 2026-12-24.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-035` / `PACK-EXPAND-035` was verified unused **before** generation: the
identifier did not exist in `scientific-library`, no remote mission branch,
report directory or open pull request existed, live `origin/main` matched the
local base at preflight (`10db5d748d67592c331e622d3d1766d451bc7aa2`), the
target pack `scientific-library/phenotyping/crops/bambara-groundnut/0.1.0/`
had 26 trait slugs / 104 records with suffixes 105–144 free, and the
seed-standards / `GSS-###` stream was not touched. No competing branch or
pull request changed these paths. Live remote state is rechecked immediately
before commit/push.

No existing mission identifier, branch, report directory or record was reused.
The 104 pre-existing bambara groundnut records, their earlier lock values and
source 01 were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` at preflight | `10db5d748d67592c331e622d3d1766d451bc7aa2` — PACK-EXPAND-034 |
| Working tree | only this mission's untracked report directory before generation; no other agents' changes present |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-035 branch, report or PR |
| Remote branches | existing unrelated `research/gss-013-general-standards`, `research/pack-expand-015-legume-completions`, `research/pack-expand-016-sweetpotato-quality`, `research/pack-expand-017-sweetpotato-sensory` unchanged |
| Target pack | bambara-groundnut `0.1.0` — 26 trait slugs / 104 records before this mission |
| Target record slots | suffixes 105–144 free |
| Source | reuse `sources/01-source.json` (2000 manual, legacy metadata); local full-manual PDF SHA-256 re-verified MATCH; no new source file |

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `10db5d748d67592c331e622d3d1766d451bc7aa2`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-035` on `main`.

## What changed

### Pack records (40 new files, all appended)

`scientific-library/phenotyping/crops/bambara-groundnut/0.1.0/`

- 10 trait records, 10 method records, 10 scale records, 10 variable records —
  ID/file suffixes 105–144.
- Pre-existing 104 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 144; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: record total updated to 144; 035 unresolved items and
  validation note recorded.
- `README.md`: refreshed to the 144-record / 36-trait total with expansion
  history (including the 104-record / 26-trait prior snapshot) and
  candidate-only/no-mapping notice.
- `ONTOLOGY-CROSSWALK.md`: 035 candidate lookup notes appended for all ten
  descriptors, including conflicts and non-matches (candidate-only; no mapping
  accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-035/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, CO_366 candidates/non-candidates, legacy metadata and caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 104 records, source
  file hash, before/after counts, source verification and direct-to-main
  foundation metadata.
- `build_expand_035.py` — one-shot generator; asserts the 104-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.
- This `HANDOFF.md`.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_035.py` — nine regression tests.
- No earlier test file was modified for this mission.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| bambara-groundnut | 26 trait slugs / 104 records | 10 traits / 40 records | 36 trait slugs / 144 records |

Added traits: 8.1.14 Number of days from planting to maturity
(`days-planting-to-maturity-2000`); 8.2.1 Pod length
(`pod-length-2000`); 8.2.2 Pod width (`pod-width-2000`); 8.2.3 Shell
thickness (`shell-thickness-2000`); 8.2.4 Shelling percentage
(`shelling-percentage-2000`); 8.2.6 Number of seeds per pod
(`seeds-per-pod-2000`); 8.2.8 Yield (`seed-yield-per-area-2000`); 8.2.9 Seed
length (`seed-length-2000`); 8.2.10 Seed width (`seed-width-2000`); 8.3.1
Protein content (`protein-content-2000`).

Programme snapshot on this commit: **45 packs, 3,914 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_035.py` | **OK** — 9 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_001.py ... test_pack_expand_034.py` | **OK** — 87 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 311 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-035.json` | **0 defects**; 3,914 records / 158 sources / 45 packs; 3,914 locks verified; minimum pack records 64 |

## Source-reading record

The 2000 IPGRI/IITA/BAMNET *Descriptors for bambara groundnut (Vigna
subterranea)* was already in the pack as source 01 (`sources/01-source.json`,
legacy metadata untouched). The local full-manual PDF was re-hashed and matched
source 01's recorded SHA-256
(`711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9`). The
layout text was read for evaluation descriptors 8.1.14 and 8.2.1–8.2.4,
8.2.6, 8.2.8–8.2.10 and 8.3.1 on printed pp.33–34 (local PDF pages 41–42). The
CO_366 workbook (`scientific-library/resources/CO_366.xlsx`, sha256
`94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe`; 163 data
rows) was inspected directly for crosswalk candidates only.

Only paraphrases and descriptor/state facts needed for scales are recorded; no
table, figure or long quotation is reproduced. No source PDF or spreadsheet is
committed.

## Scientific and rights caveats

- **Stages and scopes as printed, never invented.** No stage is asserted for
  8.1.14, 8.2.8 or 8.3.1. The remaining seven descriptors carry
  `within two months after harvest`. Anatomies follow the printed organ/scope.
- **Scale semantics preserved.** All ten scales are continuous with
  `minimum: 0` and no stored maximum (the source prints no bounds), with
  literal units: `d`, `mm`, `1/100 mm`, `%`, `seeds per pod`, `g/m2`, `% DW`.
  Seeds per pod is a count-derived mean that may be fractional; shell
  thickness is kept in `1/100 mm` (not converted); yield stays in `g/m2`;
  shelling percentage's definitional 0–100 proportion semantics are disclosed
  in assumptions without inventing a source maximum; protein stays `% DW`.
- **Descriptor-specific caveats.** 8.1.14 prints no maturity definition,
  proportion, baseline or method; 8.2.1/8.2.2 print timing and 10-pod average
  but no axes/endpoints, beak/shell rule, widest point, instrument or
  hydration; 8.2.3 prints only timing and 10-pod average thickness, no shell
  location; 8.2.4 prints timing, 10-pod average and 12% moisture seed-weight
  basis but no formula/denominator/pooling/moisture protocol; 8.2.6 prints
  only the 10-pod average within two months after harvest, no seed definition;
  8.2.8 prints only dried seed at 12% moisture content, no harvest area, plot
  size, sampling frame, drying, shelling status, cleaning or replication;
  8.2.9/8.2.10 print timing and 10-seed average but no axis/hilum/instrument/
  hydration; 8.3.1 prints only its heading, no analytical method, conversion
  factor, sample preparation, dry-weight determination or stage.
- **Legacy metadata disclosed.** Records 01–16 use `source_release: "2000"` and
  short locators without a PDF SHA; records 17–64 (PACK-EXPAND-001) use
  `source_release: "2000 (revision of IBPGR/IITA/GTZ 1987)"` and truncated PDF
  SHA locators; records 65–104 (PACK-EXPAND-022) use that release, full PDF
  SHA-256 locators and accessed date `2026-12-22`; records 105–144
  (PACK-EXPAND-035) use `-2000-` tokens, the same release, accessed date
  `2026-12-24` and full PDF SHA-256 locators. All 104 pre-existing records
  remain byte-unchanged; source 01 remains byte-unchanged.
- **CO_366 candidates are unapproved.** No mapping or equivalence accepted.
  Candidates with conflicts include 8.1.14 baseline/criterion; 8.2.3 unit
  `um` vs `1/100 mm` and method "average width"; 8.2.4 Harvest stage/typo
  (`CO_366:0000336`) and Pod shelling naming (`CO_366:0000021`); 8.2.8
  adjusted-weight/Harvest stage and kg/ha variant; 8.2.9/8.2.10 swapped
  length/width method wording; 8.3.1 unit `%` vs `% DW` and generic chemical
  method. Non-matches (such as 8.2.6 seeds per plant/total seed number and
  8.2.8 fresh-weight weights) are recorded, not turned into mappings.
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

1. Remaining bambara groundnut manual descriptors include 7.1.5 photoperiodic
   reaction type; 7.2.3 banner length; 7.2.4 dark pigmentation on wings and
   banner; 7.4.2.2/7.4.2.3 seed colour/pattern subgroups; 8.3.2 fat content;
   8.3.3 carbohydrate content; 9.1 reaction to low temperature and 9.2
   reaction to drought; and the multi-state/marker sections. 8.2.5 pods per
   plant was already encoded at suffix 61.
2. Other hash-verified local manuals (sesame) still have unused descriptors;
   documented retrieval gaps (CIMMYT bot-walled manuals, PPV&FRA unreachable
   portal, image-only soybean 1984 PDF requiring visual/OCR reading) remain
   untackled without circumventing controls.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-035` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Preflight base: `10db5d748d67592c331e622d3d1766d451bc7aa2`
- Base commit: `10db5d748d67592c331e622d3d1766d451bc7aa2` (live `origin/main`
  before commit)
- Commit: the PACK-EXPAND-035 commit carrying this handoff on `main`
- Touched paths: bambara-groundnut pack
  (`crops/bambara-groundnut/0.1.0/records/` suffixes 105–144,
  `manifest.json`, `record-locks.sha256.json`, `report.json`, `README.md`,
  `ONTOLOGY-CROSSWALK.md`), mission reports under
  `reports/pack-expansion-035/`, and
  `validation/test_pack_expand_035.py`. No earlier test file was changed.
- Record/source preservation: 104 pre-existing records, earlier lock values
  and source 01 byte-unchanged; no source PDF or table committed.
- Validation: see `VALIDATION-REPORT.md` (035 9 tests; targeted earlier 87;
  full validation suite 311; knowledge-operations 28; co-ingestion 26;
  `validate.py` PASS; postmerge 0 defects / 3,914 records / 158 sources /
  45 packs).
- Conflicts/uncertainties: none open on this mission's paths; source rights
  remain unverified; CO_366 lookups remain unapproved human questions;
  remaining manual descriptors are not started.
- Merges/approvals: none; no PR created or merged; no approvals granted.
