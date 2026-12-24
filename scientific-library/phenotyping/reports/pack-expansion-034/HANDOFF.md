# PACK-EXPAND-034 handoff

**Mission:** PACK-EXPAND-034 — quinoa remaining characterization descriptors
from the 2013 *Descriptors for quinoa (Chenopodium quinoa Willd.) and wild
relatives* manual.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Research date:** 2026-12-23.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-034` / `PACK-EXPAND-034` was verified unused **before** generation: the
identifier did not exist in `scientific-library`, no remote mission branch,
report directory or open pull request existed, live `origin/main` matched the
local base at preflight (`5fa4d7d2249159eb8429680b6f3f64da539531fb`), the
target pack `scientific-library/phenotyping/crops/quinoa/0.1.0/` had 56 trait
slugs / 224 records with suffixes 225–232 free, and the seed-standards /
`GSS-###` stream was not touched. During the mission, a concurrent commit
`b8efa914e51bf20440075e7e78e611599eac7f1a` ("crops") landed on `origin/main`
modifying only `research-jobs/CROP-PRIORITIZATION.md`; live `origin/main` was
rechecked immediately before commit/push, the new base commit was adopted for
this mission, and there was no path overlap with the quinoa pack or this
mission's files. No competing branch or pull request changed these paths.

No existing mission identifier, branch, report directory or record was reused.
The 224 pre-existing quinoa records, their earlier lock values and source 01
were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` at preflight | `5fa4d7d2249159eb8429680b6f3f64da539531fb` — PACK-EXPAND-033 |
| Concurrent commit during mission | `b8efa914e51bf20440075e7e78e611599eac7f1a` — `research-jobs/CROP-PRIORITIZATION.md` only; no overlap |
| Working tree | clean of other agents' changes after `b8efa91`; no 034 files before generation |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-034 branch, report or PR |
| Remote branches | existing unrelated `research/gss-013-general-standards`, `research/pack-expand-015-legume-completions`, `research/pack-expand-016-sweetpotato-quality`, `research/pack-expand-017-sweetpotato-sensory` unchanged |
| Target pack | quinoa `0.1.0` — 56 trait slugs / 224 records before this mission |
| Target record slots | suffixes 225–232 free |
| Source | reuse `sources/01-source.json` (2013 manual, legacy release metadata); local full-manual PDF SHA-256 re-verified MATCH; no new source file |

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `b8efa914e51bf20440075e7e78e611599eac7f1a` (live
  `origin/main` immediately before commit; preflight began at `5fa4d7d`).
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-034` on `main`.

## What changed

### Pack records (8 new files, all appended)

`scientific-library/phenotyping/crops/quinoa/0.1.0/`

- 2 trait records, 2 method records, 2 scale records, 2 variable records —
  ID/file suffixes 225–232.
- Pre-existing 224 records are byte-unchanged; embedded earlier lock values
  are unchanged; source 01 is byte-unchanged.
- `manifest.json`: record list extended to 232; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: record total updated to 232; 034 unresolved items and
  validation note recorded.
- `README.md`: refreshed to the 232-record / 58-trait total with expansion
  history and candidate-only/no-mapping notice; earlier 224/56, 184/46 and
  144/36 historical phrases retained for append-only tests.
- `ONTOLOGY-CROSSWALK.md`: 034 candidate lookup notes appended for the two
  descriptors (none-found for 7.2 and 7.9.12, with non-matches and
  candidate-only language; no mapping accepted).

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-034/`

- `CROP-EXPANSION-REPORT.md` — result, source, additions, scale/method
  semantics, CO_367 non-candidates, legacy metadata and caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 224 records, source
  file hash, before/after counts, source verification and direct-to-main
  foundation metadata.
- `build_expand_034.py` — one-shot generator; asserts the 224-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.
- This `HANDOFF.md`.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_034.py` — nine regression tests.
- No earlier test file was modified for this mission.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| quinoa | 56 trait slugs / 224 records | 2 traits / 8 records | 58 trait slugs / 232 records |

Added traits: 7.2 Type of growth (`type-of-growth-2013`); 7.9.12 Episperm
colour (`episperm-colour-2013`, minimum descriptor).

Programme snapshot on this commit: **45 packs, 3,874 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_034.py` | **OK** — 9 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_020.py ... test_pack_expand_033.py` | **OK** — 67 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 302 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-034.json` | **0 defects**; 3,874 records / 158 sources / 45 packs; 3,874 locks verified |

## Source-reading record

The 2013 Bioversity International/FAO/PROINPA/INIAF/IFAD *Descriptors for
quinoa (Chenopodium quinoa Willd.) and wild relatives* was already in the pack
as source 01 (`sources/01-source.json`, legacy metadata untouched). The local
full-manual PDF was re-hashed and matched source 01's recorded SHA-256
(`ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d`). The
layout text was read for characterization descriptors 7.2 (printed p.28) and
7.9.12 (printed p.35), with section 7 heading/Remarks context. The CO_367
workbook (`scientific-library/resources/CO_367.xlsx`, sha256
`a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`; 41
variable/data rows) was inspected directly for crosswalk candidates only.

Only paraphrases and descriptor/state facts needed for scales are recorded; no
table, figure or long quotation is reproduced. No source PDF or spreadsheet is
committed.

## Scientific and rights caveats

- **Stages and scopes as printed, never invented.** Neither 7.2 nor 7.9.12
  prints an observation stage, so no `stage` key is asserted. Anatomies are
  whole plant (type of growth) and grain episperm respectively.
- **Scale semantics preserved.** Both scales are nominal: 7.2
  `[1,2]` (1 herbaceous, 2 shrubby); 7.9.12 `[1..8,99]` (transparent, white,
  cream, light coffee, coffee, dark coffee, reddish coffee, black, 99 other
  elaborated in descriptor 7.10 Remarks) and asterisked minimum descriptor.
  Do not average nominal codes as linear values or convert categories to
  measurements.
- **Descriptor-specific caveats.** 7.2 prints no stage/sample size/plant
  basis/woodiness threshold/measurement method; section 7 quantitative-
  descriptor preamble instructions are not silently applied; distinct from
  growth habit (7.3); 7.1 sowing density is trial-management and not modeled.
  7.9.12 prints no stage/sample/lighting/magnification/grain preparation/
  colour chart; do not import physiological maturity; coffee shade series is
  nominal; keep 99 separate and elaborate in 7.10 Remarks; keep grain
  layers/aspects distinct (7.9.3 perigonium colour, 7.9.9 pericarp aspect,
  7.9.10 pericarp colour, 7.9.11 episperm appearance); preparation/removal
  declared per study.
- **Legacy metadata disclosed.** Records 01–16 use `source_release: "2010"`
  and legacy `-2010-` tokens; records 17–64 (PACK-EXPAND-003) use legacy
  `-2010-` tokens and the legacy `source_release` phrase "IPGRI quinoa
  descriptors book (descriptor numbering as printed)"; records 65–104
  (PACK-EXPAND-021), 105–144 (PACK-EXPAND-031), 145–184 (PACK-EXPAND-032),
  185–224 (PACK-EXPAND-033) and 225–232 (PACK-EXPAND-034) use `-2013-` tokens
  and `source_release: "2013"`. All 224 pre-existing records remain
  byte-unchanged; source 01 remains byte-unchanged.
- **CO_367 candidates are unapproved.** No mapping or equivalence accepted.
  No candidate was found for 7.2 (CO_367:0000013 is growth habit 7.3, not type
  of growth) or 7.9.12 (no pericarp/episperm colour variable; CO seed average
  RGB variables are numerical image colour metrics, not categorical episperm
  colour; CO_367:0000071 is panicle color). Non-matches are recorded in the
  crosswalk, not turned into mappings.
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

1. The quinoa manual now has only documented gaps/policy exclusions remaining:
   7.1 sowing density and 8.1 sowing date (trial management), 8.12 harvest
   index (ambiguous printed formula layout without unit) and 8.14/8.14.1 seed
   protein composition/essential amino acids (analyte list/mg per g protein
   heading without per-sample scale). Any future encoding requires human
   adjudication of the source presentation; do not guess formulas, units or
   per-sample scales.
2. Other hash-verified local manuals (bambara-groundnut, sesame) still have
   unused descriptors; documented retrieval gaps (CIMMYT bot-walled manuals,
   PPV&FRA unreachable portal, image-only soybean 1984 PDF requiring
   visual/OCR reading) remain untackled without circumventing controls.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-034` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Preflight base: `5fa4d7d2249159eb8429680b6f3f64da539531fb`
- Base commit: `b8efa914e51bf20440075e7e78e611599eac7f1a` (live `origin/main`
  before commit; concurrent CROP-PRIORITIZATION commit only, no overlap)
- Commit: the PACK-EXPAND-034 commit carrying this handoff on `main`
- Touched paths: quinoa pack (`crops/quinoa/0.1.0/records/` suffixes 225–232,
  `manifest.json`, `record-locks.sha256.json`, `report.json`, `README.md`,
  `ONTOLOGY-CROSSWALK.md`), mission reports under `reports/pack-expansion-034/`,
  and `validation/test_pack_expand_034.py`. No earlier test file was changed.
- Record/source preservation: 224 pre-existing records, earlier lock values
  and source 01 byte-unchanged; no source PDF or table committed.
- Validation: see `VALIDATION-REPORT.md` (034 9 tests; targeted earlier 67;
  full validation suite 302; knowledge-operations 28; co-ingestion 26;
  `validate.py` PASS; postmerge 0 defects / 3,874 records / 158 sources /
  45 packs).
- Conflicts/uncertainties: none open on this mission's paths; source rights
  remain unverified; CO_367 lookups remain none-found/unapproved human
  questions; remaining quinoa manual descriptors are documented gaps/policy
  exclusions.
- Merges/approvals: none; no PR created or merged; no approvals granted.
