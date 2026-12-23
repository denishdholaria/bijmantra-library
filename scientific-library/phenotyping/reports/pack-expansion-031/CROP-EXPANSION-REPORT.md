# PACK-EXPAND-031 crop expansion report — quinoa characterization and abiotic-stress descriptors

**Mission:** PACK-EXPAND-031 (add 10 unused 2013 quinoa characterization and
abiotic-stress descriptors to the quinoa pack).
**Starting commit (main):** `8c3ab13178da45786c47c80f99b54ff38800015e`
(PACK-EXPAND-030).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| quinoa | 26 trait slugs / 104 records | 10 traits / 40 records | 36 trait slugs / 144 records |

Every pre-existing record is byte-unchanged (104 record files, including all
embedded earlier lock entries); the 40 new records form
trait–method–scale–variable chains appended at ID/file suffixes 105–144. No
new source file was added; all new records cite existing source 01 (the 2013
*Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives*),
which is byte-unchanged. Programme totals on this commit: **45 packs, 3,786
records, 158 source files, 0 packs below 16 distinct trait slugs.**

The quinoa pack now includes 36 source-specific trait slugs across eight
domains; remaining manual descriptors (for example 7.5.3, 7.5.6, 7.5.7,
7.6.2–7.6.3, 7.7.3–7.7.9, 7.8.2–7.8.7, 7.9 series and later sections) were not
started and remain available for future bounded missions.

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives* |
| Citation | Bioversity International/FAO/PROINPA/INIAF/IFAD, 2013 |
| Pack source | `sources/01-source.json` (existing; byte-unchanged; legacy release string retained) |
| PDF SHA-256 | `ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d` |
| Retrieval | Local full-manual PDF re-verified on 2026-12-23 against the SHA-256 recorded in source 01 (CGSPACE item 10568/69165) |
| Access | Descriptors on printed pp.28–32 and 38–39 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

## Additions (2013 characterization and evaluation descriptors, printed pp.28–39)

Eight scales are nominal, one is continuous [mm], and two are ordinal
susceptibility scales. Printed stages and scopes are preserved; 7.6.1 prints
no observation stage, so no scope stage is invented.

| Descriptor | Trait slug | Stage / scope | Scale (states) | Domain | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.5.1 Main stem shape | `main-stem-shape-2013` | physiological maturity; main stem bottom third (cross section) | nominal 1/2 | morphology | 28 |
| 7.5.2 Main stem diameter [mm] | `main-stem-diameter-2013` | physiological maturity; middle of plant bottom third | continuous mm (minimum 0; no printed thresholds) | morphology | 29 |
| 7.5.4 Presence of pigmented axils | `pigmented-axils-presence-2013` | flowering; main stem / primary branch intersection | nominal 0/1/2 (2 undetermined) | morphology | 29 |
| 7.5.5 Presence of striae | `stem-striae-presence-2013` | plant flowering; main stem | nominal 0/1 | morphology | 30 |
| 7.6.1 Presence of branching | `branching-presence-2013` | no stage printed; whole plant | nominal 0/1 | morphology | 30 |
| 7.7.1 Leaf shape | `leaf-shape-2013` | full flowering; mid third main-stem leaves, ≥10 plants | nominal 1/2 | morphology | 30 |
| 7.7.2 Leaf margin | `leaf-margin-2013` | full flowering; mid third main-stem leaves, ≥10 plants | nominal 1/2/3 | morphology | 31 |
| 7.8.1 Male sterility | `male-sterility-2013` | full flowering; flowers (anthers/stigma) | nominal 0/1 | reproductive | 32 |
| 9.2 Reaction to high temperatures | `reaction-to-high-temperatures-2013` | natural conditions during warm season; whole plant | ordinal 1/3/5/7/9 | abiotic-stress | 39 |
| 9.4 Reaction to high soil moisture | `reaction-to-high-soil-moisture-2013` | natural conditions; whole plant | ordinal 1/3/5/7/9 | abiotic-stress | 39 |

## Scientific caveats preserved

- **7.5.1 main stem shape.** Printed Fig. 4 (not reproduced) illustrates
  cross-sectional orientation; states are 1 cylindrical and 2 angular. Record
  section height, cutting/view method and orientation.
- **7.5.2 main stem diameter.** Measured in the middle of the plant bottom
  third at physiological maturity; average of at least 10 plants. The source
  names no measuring device, exact height or rounding precision and prints no
  numeric minimum, maximum or class thresholds. Minimum 0 is a definitional
  diameter lower bound, not a printed threshold.
- **7.5.4 pigmented axils.** Observed at main stem/primary branch
  intersections at flowering; state 2 Undetermined (for example red stem and
  branches where pigmentation cannot be seen) is explicitly retained and must
  not be collapsed or averaged as a linear value.
- **7.5.5 striae and 7.6.1 branching.** Binary 0 absent / 1 present. 7.5.5 is
  observed on the main stem at plant flowering; 7.6.1 prints no stage or
  branch-size threshold and is not a branch count or ordinal branchiness
  score.
- **7.7.1 leaf shape and 7.7.2 leaf margin.** Section 7.7 instructs using mid
  third main-stem leaves selected from at least 10 plants at full flowering.
  Shape states 1 rhomboidal / 2 triangular; margin states 1 entire / 2 dentate
  / 3 serrate are categorical, not ordered severity, and must not be averaged.
- **7.8.1 male sterility.** Observed at full flowering; 0 absent (stigma
  exsertion) and 1 present (absence of anthers). Retain the printed
  parentheticals; the descriptor is not fertility confirmation and prints no
  bagging, pollen-viability or seed-set protocol.
- **9.2 high temperatures and 9.4 high soil moisture.** Section 9 scores under
  natural conditions, which must be clearly specified, on the susceptibility
  scale 1 very low or no visible sign of susceptibility, 3 low, 5
  intermediate, 7 high, 9 very high. Lower scores mean lower susceptibility
  (greater tolerance); do not invert or rescale without a declared
  transformation. No heat or soil-moisture thresholds, symptom definitions,
  sample sizes or observation intervals are printed; 9.2 is restricted to warm
  season. Do not pool with controlled-environment assays.
- **Legacy metadata disclosed.** Records 01–16 use short locators without a
  PDF SHA and `source_release: "2010"`; records 17–64 (PACK-EXPAND-003) use
  legacy `-2010-` local-code tokens and `source_release: "IPGRI quinoa
  descriptors book (descriptor numbering as printed)"`; records 65–104
  (PACK-EXPAND-021) use `-2013-` tokens and `source_release: "2013"`. All 104
  are byte-unchanged. New 031 records (105–144) use `-2013-` tokens,
  `source_release: "2013"`, accessed date `2026-12-23` and full PDF SHA-256
  locators. Source 01 remains byte-unchanged.

## CO_367 cross-references

Workbook lookups were name/trait/method/scale/category searches against the
tracked local `scientific-library/resources/CO_367.xlsx` (sha256
`a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`; 40
variable rows) only; no workbook text was copied and no mapping or equivalence
is accepted. Details are in the pack's `ONTOLOGY-CROSSWALK.md`.

- **Candidates (all require review):** 7.5.2 `CO_367:0000044`
  `StmDiaBse_M_mm` (trait `CO_367:0000045` Stem diameter near plant base;
  method `CO_367:0000046`; scale `CO_367:0000047` mm Numerical; stage
  Maturity (~ BBCH 89)); 7.5.4 `CO_367:0000083` `AxlPig_E_0to1` (trait
  `CO_367:0000084` Axil pigmentation; method `CO_367:0000085`; scale
  `CO_367:0000086` 0-1 Nominal; stage Flowering (~ BBCH 69); CO has only 0/1
  and omits source state 2 Undetermined); 7.5.5 `CO_367:0000079`
  `StmStr_E_0to1` (trait `CO_367:0000080` Stem striae; method
  `CO_367:0000081`; scale `CO_367:0000082` 0-1 Nominal; stage Flowering
  (~ BBCH 69)); 7.7.1 `CO_367:0000087` `StmLfShp_E_1to2` (trait
  `CO_367:0000088` Stem leaf shape; method `CO_367:0000089`; scale
  `CO_367:0000090` 1-2 Nominal; stage Flowering (~ BBCH 69)); 7.7.2
  `CO_367:0000091` `LfMgn_E_1to5` (trait `CO_367:0000092` Leaf margin;
  method `CO_367:0000093`; scale `CO_367:0000094` 1-3-5 Nominal; stage
  Flowering (~ BBCH 69); CO state codes 1/3/5 differ from source 1/2/3).
- **No direct candidate found:** 7.5.1, 7.6.1, 7.8.1, 9.2 and 9.4.
  `CO_367:0000009` `Brnch_E_1to7` (Plant branchiness, Ordinal 1-3-5-7,
  Maturity) measures overall branch amount rather than binary branching
  presence and is not a 7.6.1 match.

## What was not done

- No field trial, physical measurement, laboratory assay or independent
  re-measurement was performed; `experimental_verification` remains `none`.
- No CO mapping or equivalence was approved; candidates remain reviewer
  questions.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted. Structural validation is not
  scientific or legal approval.
