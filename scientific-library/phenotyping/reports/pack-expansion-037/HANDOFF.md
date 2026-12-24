# PACK-EXPAND-037 handoff

**Mission:** PACK-EXPAND-037 — ten 2004 sesame descriptors (seedling, root,
stem hairiness and hair shape) from the *Descriptors for sesame (Sesamum
spp.)* manual.
**Status:** candidate research complete on `main`. No merge, approval or
publication has occurred; this mission was committed directly to `main` under
the repository owner's 2026-12-21 workflow instruction.
**Research date:** 2026-12-24.
**Branch:** `main` (direct; no mission branch or pull request).

## Mission identity and collision check

`PACK-037` / `PACK-EXPAND-037` was verified unused **before** generation: the
identifier did not exist in `scientific-library`, no remote mission branch,
report directory or open pull request existed, live `origin/main` matched the
local base at preflight (`2ca6b4bba2a0f3380aa1da354423d8a688b049a8`), the
target pack `scientific-library/phenotyping/crops/sesame/0.1.0/` had 26 trait
slugs / 104 records with suffixes 105–144 free, and the seed-standards /
`GSS-###` stream was not touched. No competing branch or pull request changed
these paths. Live remote state was rechecked immediately before commit/push.

No existing mission identifier, branch, report directory or record was reused.
The 104 pre-existing sesame records, their earlier lock values and source
`ipgri2004.json` were preserved byte-unchanged.

## Preflight evidence (live state at mission start)

| Item | State |
| --- | --- |
| `origin/main` at preflight | `2ca6b4bba2a0f3380aa1da354423d8a688b049a8` — PACK-EXPAND-036 |
| Working tree | clean before mission files were created; no other agents' changes present |
| Open PRs | none |
| Mission registry | no PACK-EXPAND-037 branch, report or PR |
| Remote branches | existing unrelated `research/gss-013-general-standards`, `research/pack-expand-015-legume-completions`, `research/pack-expand-016-sweetpotato-quality`, `research/pack-expand-017-sweetpotato-sensory` unchanged |
| Target pack | sesame `0.1.0` — 26 trait slugs / 104 records before this mission |
| Target record slots | suffixes 105–144 free |
| Source | reuse `sources/ipgri2004.json` (2004 manual, legacy metadata); local full-manual PDF SHA-256 re-verified MATCH; no new source file |

## Workflow and base

- **Branch:** `main`, direct commits per the repository owner's instruction:
  "now onwards work on main branch directly unless i tell you to create
  branches" (2026-12-21).
- **Base commit:** `2ca6b4bba2a0f3380aa1da354423d8a688b049a8`.
- **Pull request / independent review gate:** none created for this mission;
  the direct-to-main authorization replaces the draft-PR delivery path.
- **Commit identity:** see `git log --grep PACK-EXPAND-037` on `main`.

## What changed

### Pack records (40 new files, all appended)

`scientific-library/phenotyping/crops/sesame/0.1.0/`

- 10 trait records, 10 method records, 10 scale records, 10 variable records —
  ID/file suffixes 105–144.
- Pre-existing 104 records are byte-unchanged; embedded earlier lock values
  are unchanged; source `ipgri2004.json` is byte-unchanged.
- `manifest.json`: record list extended to 144; source list unchanged
  (1 source).
- `record-locks.sha256.json`: new files appended; earlier lock values
  unchanged.
- `report.json`: record total updated to 144; `coverage_domains` extended with
  `seedling` and `roots`; 037 unresolved items and validation note recorded.
- `README.md`: refreshed to the 144-record / 36-trait total with expansion
  history (including the 104-record / 26-trait and 64-record / 16-trait prior
  snapshots) and candidate-only/no-mapping notice.
- `ONTOLOGY-CROSSWALK.md`: 037 entries appended for all ten descriptors
  recording index absent (not searched) because no local sesame CO workbook
  exists; no mapping accepted.

### Mission evidence and tests

`scientific-library/phenotyping/reports/pack-expansion-037/`

- `CROP-EXPANSION-037.md` — result, source, additions, scale/method
  semantics, CO absence and legacy metadata caveats.
- `VALIDATION-REPORT.md` — exact commands, results, test coverage and
  limitations.
- `EXPANSION-BASELINE.json` — pre-mission hashes of all 104 records, source
  file hash, before/after counts, source verification, CO workbook absence
  and direct-to-main foundation metadata.
- `build_expand_037.py` — one-shot generator; asserts the 104-record pre-state
  and existing lock values before writing records, manifest, locks, report and
  baseline. Pack README/crosswalk prose was updated separately.
- This `HANDOFF.md`.

`scientific-library/phenotyping/validation/`

- `test_pack_expand_037.py` — nine regression tests.
- No earlier test file was modified for this mission.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sesame | 26 trait slugs / 104 records | 10 traits / 40 records | 36 trait slugs / 144 records |

Added traits: 7.1.1 Leaf enations (`leaf-enations-2004`); 7.1.2 Colour of
cotyledons (`cotyledon-colour-2004`); 7.1.3 Shape of cotyledons
(`cotyledon-shape-2004`); 7.1.4 Cotyledon hairiness
(`cotyledon-hairiness-2004`); 7.1.5 Insertion of cotyledons
(`cotyledon-insertion-2004`); 7.1.6 Length of cotyledon [mm]
(`cotyledon-length-2004`); 7.1.7 Length of hypocotyl [mm]
(`hypocotyl-length-2004`); 7.2.3 Root system (`root-system-2004`); 7.3.3 Stem
hairiness (`stem-hairiness-2004`); 7.3.4 Shape of hair (`stem-hair-shape-2004`).

Programme snapshot on this commit: **45 packs, 3,994 records, 158 source
files, 0 packs below 16 distinct trait slugs.**

## Validation actually run

| Check | Result |
| --- | --- |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_037.py` | **OK** — 9 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_007.py ... test_pack_expand_037.py` (10 files) | **OK** — 72 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 packs, 9 legacy mutations |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 329 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-037.json` | **0 defects**; 3,994 records / 158 sources / 45 packs; 3,994 locks verified; minimum pack records 64 |

## Source-reading record

The 2004 IPGRI *Descriptors for sesame (Sesamum spp.)* was already in the pack
as source 01 (`sources/ipgri2004.json`, legacy metadata untouched). The local
full-manual PDF was re-hashed and matched source 01's recorded SHA-256
(`b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9`). The
layout text was read for characterization descriptors 7.1.1–7.1.7 (printed
p.28), 7.2.3 and 7.3.3 (printed p.30; Fig. 6 on p.31) and 7.3.4 (printed
p.31). No local sesame CO workbook exists among the 38 tracked
`scientific-library/resources/CO_*.xlsx` workbooks (checked 2026-12-24).

Only paraphrases and descriptor/state facts needed for scales are recorded; no
table, figure or long quotation is reproduced. No source PDF or spreadsheet is
committed.

## Scientific and rights caveats

- **Stages and scopes as printed, never invented.** `within 7 to 15 days after
  germination` is recorded for 7.1.1–7.1.7 per section 7.1. No stage is
  asserted for 7.2.3, 7.3.3 or 7.3.4 because none is printed; the section 7
  preamble's note that most observations are made at maximum vegetative growth
  stage (50% flowering) unless otherwise specified is disclosed in the method
  assumptions, not asserted as stage.
- **Scale semantics preserved.** Nominal 7.1.1 [0,1], 7.1.2 [1,2],
  7.1.3 [1,2,99] (99 other, descriptor 7.8 Remarks), 7.1.4 [0,1], 7.1.5
  [1,2], 7.2.3 [1,2,3] (Fig. 5), 7.3.4 [1,2,3] (Fig. 7); continuous `mm` for
  7.1.6 and 7.1.7 each minimum 0 with no stored maximum; ordinal 7.3.3
  [0,3,5,7] (Fig. 6) with no intermediate codes. Do not average categorical or
  ordinal codes, interpolate codes, or treat 99 as a quantity.
- **Descriptor-specific caveats.** 7.1.1–7.1.5 print only headings and states
  (no leaf/cotyledon detail, lighting, colour reference, margin or petiole
  threshold, sample size or observer rule); 7.1.6/7.1.7 print only headings
  and unit, with the section 7 preamble's mean of at least five measurements
  per accession but no endpoints, orientation/straightening, instrument,
  whether five different seedlings are required, or rounding; 7.2.3 prints
  states plus Fig. 5 with no stage, excavation/substrate/depth-thickness
  criteria or sample rule; 7.3.3 prints states plus Fig. 6 with no stem
  region, stage, lighting or magnification; 7.3.4 prints states plus Fig. 7
  with no stage, length thresholds or bent definition, and its heading is
  shared with leaf hair shape (7.4.3, same Fig. 7).
- **Legacy metadata disclosed.** Records 01–16 (Mission 030) use short
  locators without a PDF SHA; records 17–64 (PACK-EXPAND-007) include the full
  manual SHA-256 and locators with accessed date `2026-12-14`; records 65–104
  (PACK-EXPAND-023) use full SHA-256 locators, source_release `2004` and
  accessed date `2026-12-22`; records 105–144 (PACK-EXPAND-037) use `-2004-`
  tokens, source_release `2004`, accessed date `2026-12-24` and full PDF
  SHA-256 locators. All 104 pre-existing records remain byte-unchanged; source
  `ipgri2004.json` remains byte-unchanged.
- **CO mapping not accepted.** No local sesame workbook exists; crosswalk
  entries record index absent (not searched), not an external absence claim.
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

1. Remaining sesame manual descriptors include 7.3.5 stem shape in cross
   section, 7.3.6 stem fasciation, 7.3.7 stem branching, 7.3.9 internode
   length, 7.3.11 secondary branches; section 7.4 leaf characters 7.4.1–7.4.22;
   section 7.5 inflorescence 7.5.1 and 7.5.4–7.5.22; remaining 7.6 capsules;
   7.7.1 seed coat texture, 7.7.3 seed shape, 7.7.4 seed coat percentage and
   7.7.5 1000-seed weight; evaluation 8.2.2 amino acid composition, 8.2.4 oil
   composition, 8.2.5 oil stability, 8.3.2 micronutrients content and 8.3.3
   anti-nutritional factors; and sections 9–14 stress, marker and cytological
   descriptors.
2. Other hash-verified local manuals (e.g. apple, coconut, grape, lentil,
   oat, quinoa, strawberry) still have unused descriptors; documented
   retrieval gaps (CIMMYT bot-walled manuals, PPV&FRA unreachable portal,
   image-only soybean 1984 PDF requiring visual/OCR reading) remain untackled
   without circumventing controls.
3. Keep scientific/licence questions in human review; do not resolve them by
   agent assertion.

## Audit trail

- Mission namespace: `PACK-EXPAND-037` (phenotyping crop-pack expansion)
- Workflow: direct commits on `main` (owner instruction 2026-12-21)
- Preflight base: `2ca6b4bba2a0f3380aa1da354423d8a688b049a8`
- Base commit: `2ca6b4bba2a0f3380aa1da354423d8a688b049a8` (live `origin/main`
  before commit)
- Commit: the PACK-EXPAND-037 commit carrying this handoff on `main`
- Touched paths: sesame pack (`crops/sesame/0.1.0/records/` suffixes 105–144,
  `manifest.json`, `record-locks.sha256.json`, `report.json`, `README.md`,
  `ONTOLOGY-CROSSWALK.md`), mission reports under
  `reports/pack-expansion-037/`, and `validation/test_pack_expand_037.py`. No
  earlier test file was changed.
- Record/source preservation: 104 pre-existing records, earlier lock values
  and source `ipgri2004.json` byte-unchanged; no source PDF or table
  committed.
- Validation: see `VALIDATION-REPORT.md` (037 9 tests; targeted earlier 72;
  full validation suite 329; knowledge-operations 28; co-ingestion 26;
  `validate.py` PASS; postmerge 0 defects / 3,994 records / 158 sources /
  45 packs).
- Conflicts/uncertainties: none open on this mission's paths; source rights
  remain unverified; CO lookups record index absent; remaining manual
  descriptors are not started.
- Merges/approvals: none; no PR created or merged; no approvals granted.
