# PACK-EXPAND-043 crop expansion report — sesame remaining capsule and seed descriptors

**Mission:** PACK-EXPAND-043 (add ten unused 2004 characterization descriptors
from the sesame manual sections 7.6–7.7 to the sesame pack).
**Starting commit (main):** `8104fe720a8e3bb8401d1f39a2106f27aee3438e`
(PACK-EXPAND-042).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sesame | 86 trait slugs / 344 records | 10 traits / 40 records | 96 trait slugs / 384 records |

Every pre-existing record is byte-unchanged (344 record files, including all
embedded earlier lock entries); the 40 new records form ten
trait–method–scale–variable chains appended at ID/file suffixes 345–384. No
new source file was added; all new records cite existing source 01 (the 2004
*Descriptors for sesame (Sesamum spp.)*), which is byte-unchanged. Programme
totals on this commit: **45 packs, 4,234 records, 158 source files, 0 packs
below 16 distinct trait slugs; minimum pack record count 64.**

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for sesame (Sesamum spp.)* |
| Citation | IPGRI, 2004 |
| Pack source | `sources/ipgri2004.json` (existing; byte-unchanged; legacy metadata retained) |
| Source file SHA-256 | `4959e87dce17e3afc120249ecf249c10e45a4777ad27f982af71e55ec0a969cd` |
| PDF SHA-256 | `b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9` |
| Retrieval | Local full-manual PDF re-verified on 2026-12-24 against the SHA-256 recorded in source 01 (CGSPACE item 10568/72609) |
| Access | Characterization descriptors 7.6.9–7.6.15 on printed p.43 (PDF page 55); 7.7.1 and Fig. 21 on printed p.44 (PDF page 56); 7.7.3–7.7.5 and Fig. 22 on printed p.45 (PDF page 57) |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and printed-page locators are recorded. No
PDF, table, figure or long quotation is committed. Figures were read from the
manual by reference/caption only and are not reproduced or image-analysed:
Fig. 21 on printed p.44 and Fig. 22 on printed p.45.

## Additions (2004 descriptors, printed pp.43–45)

Scales preserve printed states and units. Nominal scales preserve the printed
state lists; ordinal 7.6.15 retains the ordered thin/thick classes [1, 2].
Continuous 7.6.9 and 7.6.10 are in `mm`, 7.7.4 is in `%` (unit inferred from
the printed percentage wording because no bracketed unit is printed) and 7.7.5
is in `g`. Categorical scales carry no unit; continuous scales carry
definitional minimum 0 and no printed maximum. Stages are asserted only where
printed: `physiological maturity` for 7.6.9 and 7.6.10, and `immature stage of
the capsule` for 7.6.11. No stage is asserted for the other seven descriptors.

| Descriptor | Trait slug | Printed scope / stage | Scale / unit | Domain(s) | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.6.9 Mean capsule width [mm] | `mean-capsule-width-2004` | stage `physiological maturity`; mean of five randomly selected capsules from the middle of the main stem, each from a different plant; printed cross-reference (4.2.13) | continuous mm, minimum 0, no maximum | morphology, reproductive | 43 |
| 7.6.10 Mean capsule thickness [mm] | `mean-capsule-thickness-2004` | stage `physiological maturity`; mean of five randomly selected capsules at physiological maturity, from the middle of the main stem, each from a different plant (printed repetition); no cross-reference printed | continuous mm, minimum 0, no maximum | morphology, reproductive | 43 |
| 7.6.11 Anthocyanin coloration of capsule | `anthocyanin-coloration-of-capsule-2004` | stage `immature stage of the capsule`; printed cross-reference (4.2.17) | nominal [0, 1] (absent, present) | morphology, reproductive | 43 |
| 7.6.12 Colour of dry capsules | `colour-of-dry-capsules-2004` | no stage printed; (Sun dried) sample condition | nominal [1, 2, 3, 4] (green, straw/yellow, brown/tan, purple) | morphology, reproductive | 43 |
| 7.6.14 Type of capsule beak | `type-of-capsule-beak-2004` | no stage printed; capsule beak type | nominal [1, 2, 3, 4, 99] (short, long, curved, cleft, 99 other in descriptor 7.8 Remarks) | morphology, reproductive | 43 |
| 7.6.15 Thickness of capsule mesocarp | `thickness-of-capsule-mesocarp-2004` | no stage printed; capsule mesocarp thickness; printed cross-reference (4.2.19) | ordinal [1, 2] (thin, thick; no intermediate classes or thresholds) | morphology, reproductive | 43 |
| 7.7.1 Seed coat texture | `seed-coat-texture-2004` | no stage printed; seed coat surface texture (Fig. 21); printed cross-reference (4.3.2) | nominal [1, 2, 3, 4, 5, 6, 99] (smooth, partially rough, radially rough, partially radially rough, reticulately rough, partially reticulately rough, 99 other in descriptor 7.8 Remarks) | morphology, seed | 44 |
| 7.7.3 Seed shape | `seed-shape-2004` | no stage printed; seed shape (Fig. 22) | nominal [1, 2, 3, 4, 99] (oval with convex side, oval with concave side, elongated, winged, 99 other in descriptor 7.8 Remarks) | morphology, seed | 45 |
| 7.7.4 Seed coat percentage | `seed-coat-percentage-2004` | no stage printed; seed coat weight as a percentage of seed weight on a dry-weight basis; printed cross-reference (4.3.3) | continuous % (unit inferred from printed percentage wording; no bracketed unit printed), minimum 0, no maximum | seed, quality | 45 |
| 7.7.5 1000-seed weight [g] | `1000-seed-weight-2004` | no stage printed; weight in grams of 1000 random seeds from the bulk harvest; printed cross-reference (4.3.4) | continuous g, minimum 0, no maximum | seed, yield-components | 45 |

With this mission section 7.7 is fully represented across PACK-EXPAND-007
(7.7.2) and PACK-EXPAND-043 (7.7.1, 7.7.3, 7.7.4, 7.7.5). Existing 7.6.1,
7.6.2, 7.6.8 and 7.6.13 were not duplicated; 7.6.9–7.6.12, 7.6.14 and 7.6.15
complete the remaining capsule descriptors except **7.6.16 Seeds per capsule**
and **7.6.17 Seed dormancy**, which remain outstanding.

## Scientific caveats preserved

- **7.6.9 mean capsule width and 7.6.10 mean capsule thickness.** Both print a
  mean of five randomly selected capsules from the middle of the main stem,
  each from a different plant at physiological maturity (p.43). 7.6.9 prints
  cross-reference (4.2.13); 7.6.10 repeats `at physiological maturity` in the
  same sentence and prints no cross-reference. Neither defines the middle of
  the main stem, capsule orientation, width/thickness endpoints,
  random-selection method, instrument, rounding or accession-level replication
  beyond the five plants; declare them. Continuous `mm` with definitional
  minimum 0 and no printed maximum. The printed mean is based on five capsules
  from five different plants and should be reconciled explicitly with the
  section 7 preamble's mean of at least five measurements per accession. The
  descriptors do not define the maturity criterion or whether capsules are
  fresh or dried at measurement. Distinct from each other and from mean
  capsule length (7.6.8), bicarpellate capsule shape (7.6.4), thickness of
  capsule mesocarp (7.6.15) and capsule counts/dehiscence.
- **7.6.11 anthocyanin coloration of capsule.** Prints cross-reference
  (4.2.17), records in the immature stage of the capsule, and states 0 absent,
  1 present (p.43). No definition of immature stage, capsule position,
  lighting, colour reference, threshold for anthocyanin coloration, sample
  size or replication is printed; declare them. Nominal binary [0,1]:
  presence/absence classes, not quantities or severity; do not rank, average
  or treat as intensity without a declared extension. Distinct from colour of
  dry capsules (7.6.12), capsule hairiness (7.6.6) and other colour
  descriptors.
- **7.6.12 colour of dry capsules.** Prints `(Sun dried)` and states 1 green,
  2 straw/yellow, 3 brown/tan, 4 purple (p.43). No sun-drying protocol or
  duration, capsule maturity, post-harvest interval, lighting, colour
  reference, colour threshold, sample size or replication is printed; declare
  them. Nominal [1,2,3,4] colour classes, not an ordered maturity or severity
  scale and not a moisture measurement. No plant stage is printed; `(Sun
  dried)` is a sample condition, not a plant stage, so no stage is asserted.
  Distinct from immature capsule anthocyanin coloration (7.6.11), capsule
  hairiness (7.6.6), capsule dehiscence (7.6.13) and seed coat colour (7.7.2).
- **7.6.14 type of capsule beak.** Prints states 1 short, 2 long, 3 curved,
  4 cleft, 99 other (specify in descriptor 7.8 Remarks) (p.43). No capsule
  position or maturity, beak definition/boundaries, thresholds for short or
  long, definitions of curved or cleft, orientation, lighting, sample size or
  replication is printed; declare them. Nominal [1,2,3,4,99] mixes length
  words with shape classes, so it is not an ordered scale; 99 is an other
  category, not a quantity. No plant stage is printed. Distinct from
  bicarpellate capsule shape (7.6.4), capsule arrangement (7.6.5), capsule
  dimensions (7.6.8–7.6.10), capsule dehiscence (7.6.13) and thickness of
  capsule mesocarp (7.6.15).
- **7.6.15 thickness of capsule mesocarp.** Prints cross-reference (4.2.19)
  and states 1 thin, 2 thick (p.43). No capsule position or maturity, mesocarp
  definition/boundaries, thickness thresholds or measurement method, lighting,
  magnification, sample size or replication is printed; declare them. Ordinal
  two-state [1,2] for ordered qualitative thickness; no intermediate classes
  and no thresholds are printed; do not average codes or convert to millimetres
  without declared calibration and ordinal treatment. No plant stage is
  printed. Distinct from whole-capsule mean thickness (7.6.10), which is
  measured in mm, and from capsule shape, beak, dehiscence and hairiness.
- **7.7.1 seed coat texture.** Prints cross-reference (4.3.2), refers to
  Fig. 21 (printed p.44), and states 1 smooth, 2 partially rough, 3 radially
  rough, 4 partially radially rough, 5 reticulately rough, 6 partially
  reticulately rough, 99 other (specify in descriptor 7.8 Remarks) (p.44). No
  seed source or maturity, seed surface region, lighting, magnification,
  texture thresholds, sample size or replication is printed; declare them.
  Nominal [1,2,3,4,5,6,99] texture-pattern classes: partial/non-partial and
  radial/reticulate patterns are not one ordered severity scale; do not rank
  or average codes, and 99 is an other category, not a quantity. Fig. 21 is
  cited by reference only, not reproduced or image-analysed. No plant stage is
  printed. Distinct from seed coat colour (7.7.2), seed shape (7.7.3), seed
  coat percentage (7.7.4) and 1000-seed weight (7.7.5).
- **7.7.3 seed shape.** Refers to Fig. 22 (printed p.45) and states 1 oval
  with convex side, 2 oval with concave side, 3 elongated, 4 winged, 99 other
  (specify in descriptor 7.8 Remarks) (p.45). No seed source or maturity,
  orientation, lighting, magnification, shape definitions/thresholds, sample
  size or replication is printed; declare them. Nominal [1,2,3,4,99] shape
  classes, not measurements or an ordered size scale; 99 is an other category,
  not a quantity. No plant stage is printed. Distinct from seed coat texture
  (7.7.1), seed coat colour (7.7.2), seed coat percentage (7.7.4), 1000-seed
  weight (7.7.5) and capsule shape (7.6.4).
- **7.7.4 seed coat percentage.** Prints cross-reference (4.3.3) and defines
  the trait as weight of seed coat as a percentage of seed weight on a
  dry-weight basis (p.45). No seed source or lot, sample size, seed coat
  separation method, drying method, replication, instrument or rounding is
  printed; declare them. Continuous `%` with definitional minimum 0 and no
  printed maximum; the `%` unit is inferred from the printed percentage
  wording because no bracketed unit is printed. The descriptor does not state
  whether both weights use the same drying method or whether the denominator
  includes the seed coat; declare the weighing convention and calculation.
  No plant stage is printed. Distinct from seed coat colour (7.7.2), seed coat
  texture (7.7.1), 1000-seed weight (7.7.5), seed yield and seed chemistry.
- **7.7.5 1000-seed weight [g].** Prints cross-reference (4.3.4) and defines
  the trait as weight in grams of 1000 random seeds taken from the bulk
  harvest (p.45). No bulk-harvest or seed-lot definition, random-sampling
  method, seed cleaning, moisture or dry-weight basis, replicate samples or
  averaging, instrument or rounding is printed; declare them. Continuous `g`
  with definitional minimum 0 and no printed maximum. If replicates or
  multiple thousand-seed samples are averaged, declare the number and
  averaging method and reconcile with the section 7 preamble's mean of at
  least five measurements per accession. No plant stage is printed; the bulk
  harvest is a sample source, not a plant stage. Distinct from seed yield per
  plant (8.1.7), biomass yield per plant (8.1.6), seed coat percentage
  (7.7.4) and seed chemistry.
- **General timing and sampling.** Section 7's preamble says most observations
  are made at maximum vegetative growth stage (50% flowering) unless
  otherwise specified and quantitative descriptors record the mean of at least
  five measurements per accession. Those defaults are disclosed in method
  assumptions, not stored as stage. Stages are asserted only for 7.6.9 and
  7.6.10 (`physiological maturity`) and 7.6.11 (`immature stage of the
  capsule`); `(Sun dried)` and `taken from the bulk harvest` are sample
  condition/source, not stages. Declare capsule/seed position and maturity,
  stem portion, endpoints, beak and mesocarp definitions, seed coat
  separation, drying and moisture basis, lighting, colour references,
  magnification, thresholds, random sampling, sample sizes, averaging,
  instruments and observers.

## CO lookup (no local sesame workbook)

No local sesame crop-ontology workbook exists in the tracked workbook registry
(38 `CO_*.xlsx` files present on 2026-12-24; none is a Sesamum/sesame
workbook). Crosswalk entries for all ten descriptors therefore record **index
absent (not searched)** rather than asserting any external CO absence. No
mapping or equivalence was accepted; details are appended to
`ONTOLOGY-CROSSWALK.md`.

## Legacy metadata disclosed

Records 01–16 (Mission 030) use short locators without a PDF SHA; records 17–64
(PACK-EXPAND-007) include the full manual SHA-256 and locators with accessed
date `2026-12-14`; records 65–104 (PACK-EXPAND-023) use full SHA-256 locators,
`source_release: "2004"` and accessed date `2026-12-22`; records 105–144
(PACK-EXPAND-037), 145–184 (PACK-EXPAND-038), 185–224 (PACK-EXPAND-039),
225–264 (PACK-EXPAND-040), 265–304 (PACK-EXPAND-041), 305–344
(PACK-EXPAND-042) and 345–384 (PACK-EXPAND-043) use `-2004-` tokens,
`source_release: "2004"`, accessed date `2026-12-24` and full PDF SHA-256
locators. All 344 pre-existing records remain byte-unchanged; source
`ipgri2004.json` remains byte-unchanged with its legacy metadata retained.

Remaining manual descriptors not started here include 7.6.16 seeds per capsule
and 7.6.17 seed dormancy; evaluation 8.2.2 amino acid composition, 8.2.4 oil
composition, 8.2.5 oil stability, 8.3.2 micronutrients content and 8.3.3
anti-nutritional factors; and sections 9–14 stress, marker and cytological
descriptors. They remain available for future missions and human adjudication.

## Rights and status

All new records are candidate-only (`status: candidate`,
`evidence_class: verified-primary`, `experimental_verification: none`) with no
reviewer field or approval flag. Source licence status remains `unverified`
and redistribution is not allowed. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
