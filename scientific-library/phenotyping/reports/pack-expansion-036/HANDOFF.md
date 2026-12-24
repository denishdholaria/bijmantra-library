# PACK-EXPAND-036 handoff

**Mission:** PACK-EXPAND-036 — ten 2000 bambara groundnut descriptors
(characterization, quality, abiotic stress and ploidy) from the
*Descriptors for bambara groundnut (Vigna subterranea)* manual.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Research date:** 2026-12-24.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-036` / `PACK-EXPAND-036` was verified unused **before** generation: the
identifier did not exist in `scientific-library`, no remote mission branch,
report directory or open pull request existed, live `origin/main` matched the
local base at preflight (`25ca3dddb8477b391168d678a87f65a6a53f1497`), the
target pack `scientific-library/phenotyping/crops/bambara-groundnut/0.1.0/`
had 36 trait slugs / 144 records with suffixes 145–184 free, and the
seed-standards / `GSS-###` stream was not touched. No competing branch or
pull request changed these paths. Live remote state was rechecked immediately
before commit/push.

No existing mission identifier, branch, report directory or record was reused.
The 144 pre-existing bambara groundnut records, their earlier lock values and
source 01 were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` at preflight | `25ca3dddb8477b391168d678a87f65a6a53f1497` — PACK-EXPAND-035 |
| Working tree | only this mission's untracked report directory before generation; no other agents' changes present |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-036 branch, report or PR |
| Remote branches | existing unrelated `research/gss-013-general-standards`, `research/pack-expand-015-legume-completions`, `research/pack-expand-016-sweetpotato-quality`, `research/pack-expand-017-sweetpotato-sensory` unchanged |
| Target pack | bambara-groundnut `0.1.0` — 36 trait slugs / 144 records before this mission |
| Target record slots | suffixes 145–184 free |
| Source | reuse `sources/01-source.json` (2000 manual, legacy metadata); local full-manual PDF SHA-256 re-verified MATCH; no new source file |

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `25ca3dddb8477b391168d678a87f65a6a53f1497`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-036` on `main`.

## What changed

### Pack records (40 new files, all appended)

`scientific-library/phenotyping/crops/bambara-groundnut/0.1.0/`

- 10 trait records, 10 method records, 10 scale records, 10 variable records —
  ID/file suffixes 145–184.
- Pre-existing 144 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 184; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: record total updated to 184; `coverage_domains` extended with
  `physiology` and `abiotic-stress`; 036 unresolved items and validation note
  recorded.
- `README.md`: refreshed to the 184-record / 46-trait total with expansion
  history (including the 144-record / 36-trait and 104-record / 26-trait prior
  snapshots) and candidate-only/no-mapping notice.
- `ONTOLOGY-CROSSWALK.md`: 036 candidate lookup notes appended for all ten
  descriptors, including conflicts and non-matches (candidate-only; no mapping
  accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-036/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, CO_366 candidates/non-candidates, legacy metadata and caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 144 records, source
  file hash, before/after counts, source verification and direct-to-main
  foundation metadata.
- `build_expand_036.py` — one-shot generator; asserts the 144-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.
- This `HANDOFF.md`.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_036.py` — nine regression tests.
- No earlier test file was modified for this mission.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| bambara-groundnut | 36 trait slugs / 144 records | 10 traits / 40 records | 46 trait slugs / 184 records |

Added traits: 7.1.5 Photoperiodic reaction type
(`photoperiodic-reaction-type-2000`); 7.2.3 Banner length [mm]
(`banner-length-2000`); 7.2.4 Dark pigmentation on wings and banner
(`dark-pigmentation-wings-banner-2000`); 7.4.2.2 Testa with pure colour with
an eye pattern around hilum (`seed-testa-pure-colour-eye-pattern-2000`);
7.4.2.3 Testa with mixed colour, with or without eye pattern around hilum
(`seed-testa-mixed-colour-2000`); 8.3.2 Fat content [% DW]
(`fat-content-2000`); 8.3.3 Carbohydrate content [% DW]
(`carbohydrate-content-2000`); 9.1 Reaction to low temperature
(`reaction-to-low-temperature-2000`); 9.2 Reaction to drought
(`reaction-to-drought-2000`); 13.2 Ploidy level (`ploidy-level-2000`).

Programme snapshot on this commit: **45 packs, 3,954 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_036.py` | **OK** — 9 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_001.py ... test_pack_expand_036.py` (14 files) | **OK** — 105 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 320 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-036.json` | **0 defects**; 3,954 records / 158 sources / 45 packs; 3,954 locks verified; minimum pack records 64 |

## Source-reading record

The 2000 IPGRI/IITA/BAMNET *Descriptors for bambara groundnut (Vigna
subterranea)* was already in the pack as source 01 (`sources/01-source.json`,
legacy metadata untouched). The local full-manual PDF was re-hashed and matched
source 01's recorded SHA-256
(`711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9`). The
layout text was read for characterization descriptors 7.1.5, 7.2.3, 7.2.4
(printed p.27), 7.4.2.2 (p.29) and 7.4.2.3 (p.30); evaluation descriptors
8.3.2, 8.3.3, 9.1 and 9.2 (p.34); and cytological descriptor 13.2 (p.37). The
CO_366 workbook (`scientific-library/resources/CO_366.xlsx`, sha256
`94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe`; 163 data
rows) was inspected directly for crosswalk candidates only.

Only paraphrases and descriptor/state facts needed for scales are recorded; no
table, figure or long quotation is reproduced. No source PDF or spreadsheet is
committed.

## Scientific and rights caveats

- **Stages and scopes as printed, never invented.** No stage is asserted for
  7.1.5, 7.2.3, 7.2.4, 7.4.2.2, 8.3.2, 8.3.3, 9.1, 9.2 or 13.2. 7.4.2.3
  carries `within two months after harvest` following the sibling 7.4.2.1
  convention, with the source's narrower `Recorded within two months` wording
  and the missing start-point definition disclosed in its assumptions.
- **Scale semantics preserved.** Nominal 7.1.5 [1,2,3], 7.2.4 [0,1],
  7.4.2.2 [1–12,99], 7.4.2.3 [1–19,99]; continuous 7.2.3 `mm`, 8.3.2 and
  8.3.3 literal `% DW` each minimum 0 with no stored maximum; ordinal 9.1 and
  9.2 [1,3,5,7,9] on the section 9 susceptibility scale; integer 13.2 ploidy
  in unit `x (ploidy level)` with minimum 1 and no stored maximum because the
  source examples are open (`2x, 3x, 4x, etc.`). Do not average categorical/
  ordinal codes or convert `% DW`, `mm` or `x` silently.
- **Descriptor-specific caveats.** 7.1.5 prints only the three states; 7.2.3
  prints only the two-flowers-of-five-plants average; 7.2.4 prints only
  0 absent/1 present; 7.4.2.2 prints no timing line and combines background
  colour with Fig. 5 eye pattern; 7.4.2.3 prints `Recorded within two months`
  and combines background colour, eye pattern and Fig. 6 testa pattern with no
  Munsell codes for mixed states; 8.3.2/8.3.3 print only their headings with no
  analytical method or dry-weight determination; 9.1/9.2 print only headings
  plus the section 9 susceptibility scale and requirement to specify
  artificial and/or natural conditions; 13.2 prints only heading plus
  `(2x, 3x, 4x, etc.)` with no assay, tissue or bounds.
- **Legacy metadata disclosed.** Records 01–16 use `source_release: "2000"`
  and short locators without a PDF SHA; records 17–64 (PACK-EXPAND-001) use
  `source_release: "2000 (revision of IBPGR/IITA/GTZ 1987)"` and truncated PDF
  SHA locators; records 65–104 (PACK-EXPAND-022) use that release, full PDF
  SHA-256 locators and accessed date `2026-12-22`; records 105–144
  (PACK-EXPAND-035) use `-2000-` tokens, the same release, accessed date
  `2026-12-24` and full PDF SHA-256 locators; records 145–184
  (PACK-EXPAND-036) use `-2000-` tokens, the same release, accessed date
  `2026-12-24` and full PDF SHA-256 locators. All 144 pre-existing records
  remain byte-unchanged; source 01 remains byte-unchanged.
- **CO_366 candidates are unapproved.** No mapping or equivalence accepted.
  Candidate/conflict details include 7.1.5 method/protocol gap; 7.2.3
  Flowering stage/"Usually recorded" wording; 7.4.2.2 incomplete scale
  categories (only up to Category 10) and separated components; 7.4.2.3
  incomplete categories and missing timing; 8.3.2/8.3.3 unit `%` or `pct` vs
  literal `% DW`, generic chemical method and Computation/Chemical method
  conflict for carbohydrate; 9.1/9.2 Nominal/Numerical scales with no states
  and the nine-category DroSus_E_1to9 method; 7.2.4 and 13.2 with no direct
  candidate found. Non-matches (such as Open flower colour and available
  carbohydrate) are recorded, not turned into mappings.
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

1. Remaining bambara groundnut manual descriptors include 13.1 chromosome
   number, 13.3 meiosis chromosome associations, 13.4 other cytological
   characters, section 14 identified genes, section 10 biotic stress
   susceptibility, passport/management/site sections, and biochemical and
   molecular marker sections.
2. Other hash-verified local manuals (sesame) still have unused descriptors;
   documented retrieval gaps (CIMMYT bot-walled manuals, PPV&FRA unreachable
   portal, image-only soybean 1984 PDF requiring visual/OCR reading) remain
   untackled without circumventing controls.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-036` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Preflight base: `25ca3dddb8477b391168d678a87f65a6a53f1497`
- Base commit: `25ca3dddb8477b391168d678a87f65a6a53f1497` (live `origin/main`
  before commit)
- Commit: the PACK-EXPAND-036 commit carrying this handoff on `main`
- Touched paths: bambara-groundnut pack
  (`crops/bambara-groundnut/0.1.0/records/` suffixes 145–184,
  `manifest.json`, `record-locks.sha256.json`, `report.json`, `README.md`,
  `ONTOLOGY-CROSSWALK.md`), mission reports under
  `reports/pack-expansion-036/`, and
  `validation/test_pack_expand_036.py`. No earlier test file was changed.
- Record/source preservation: 144 pre-existing records, earlier lock values
  and source 01 byte-unchanged; no source PDF or table committed.
- Validation: see `VALIDATION-REPORT.md` (036 9 tests; targeted earlier 105;
  full validation suite 320; knowledge-operations 28; co-ingestion 26;
  `validate.py` PASS; postmerge 0 defects / 3,954 records / 158 sources /
  45 packs).
- Conflicts/uncertainties: none open on this mission's paths; source rights
  remain unverified; CO_366 lookups remain unapproved human questions;
  remaining manual descriptors are not started.
- Merges/approvals: none; no PR created or merged; no approvals granted.
