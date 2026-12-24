# PACK-EXPAND-042 crop expansion report — sesame remaining inflorescence and capsule descriptors

**Mission:** PACK-EXPAND-042 (add ten unused 2004 characterization
descriptors from the sesame manual sections 7.5–7.6 to the sesame pack).
**Starting commit (main):** `cbb633323b3b9b2dea5dbda0aa8ec93c01accdc0`
(PACK-EXPAND-041).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sesame | 76 trait slugs / 304 records | 10 traits / 40 records | 86 trait slugs / 344 records |

Every pre-existing record is byte-unchanged (304 record files, including all
embedded earlier lock entries); the 40 new records form ten
trait–method–scale–variable chains appended at ID/file suffixes 305–344. No
new source file was added; all new records cite existing source 01 (the 2004
*Descriptors for sesame (Sesamum spp.)*), which is byte-unchanged. Programme
totals on this commit: **45 packs, 4,194 records, 158 source files, 0 packs
below 16 distinct trait slugs.**

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for sesame (Sesamum spp.)* |
| Citation | IPGRI, 2004 |
| Pack source | `sources/ipgri2004.json` (existing; byte-unchanged; legacy metadata retained) |
| Source file SHA-256 | `4959e87dce17e3afc120249ecf249c10e45a4777ad27f982af71e55ec0a969cd` |
| PDF SHA-256 | `b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9` |
| Retrieval | Local full-manual PDF re-verified on 2026-12-24 against the SHA-256 recorded in source 01 (CGSPACE item 10568/72609) |
| Access | Characterization descriptors 7.5.18–7.5.19 on printed p.40; 7.5.20–7.5.22 and 7.6.3 on printed p.41; 7.6.4–7.6.6 on printed p.42; 7.6.7 on printed p.43 (local PDF pages 52–55) |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and printed-page locators are recorded. No
PDF, table, figure or long quotation is committed. Figures were read from the
manual by reference/caption only and are not reproduced or image-analysed:
Fig. 18 on printed p.40; Fig. 19 and Fig. 20 on printed p.42; Fig. 6 and
Fig. 7 on printed p.31; Fig. 10 on printed p.33.

## Additions (2004 descriptors, printed pp.40–43)

Scales preserve printed states and units. Nominal scales preserve the printed
state lists; ordinal 7.5.22 retains the ordered positional classes [1,2,3] and
ordinal 7.6.6 retains the hairiness states [0,3,5,7]. Continuous 7.5.18 is in
`mm`. Categorical scales carry no unit; 7.5.18 carries definitional minimum 0
and no printed maximum. No stage is printed for any of the ten descriptors, so
none is asserted.

| Descriptor | Trait slug | Printed scope / stage | Scale / unit | Domain(s) | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.5.18 Length of the longest lip [mm] | `length-of-longest-lip-2004` | no stage printed; longest corolla lip measured in mm | continuous mm, minimum 0, no maximum | morphology, reproductive | 40 |
| 7.5.19 Absence/presence of foveola | `foveola-absence-presence-2004` | no stage printed; small V- or W-shaped depression in the interior middle of the corolla below the lower lip (Fig. 18) | nominal [0, 1] (absent, present) | morphology, reproductive | 40 |
| 7.5.20 Anther filament colour | `anther-filament-colour-2004` | no stage printed; anther filament colour | nominal [1, 2, 99] (white, white with violet dots, 99 other in descriptor 7.8 Remarks) | reproductive, quality | 41 |
| 7.5.21 Anther connective tip gland | `anther-connective-tip-gland-2004` | no stage printed; anther connective tip gland | nominal [0, 1] (absent, present) | morphology, reproductive | 41 |
| 7.5.22 Style length | `style-length-2004` | no stage printed; style length relative to anthers; printed cross-reference (4.2.6) | ordinal [1, 2, 3] (short, medium, long positional classes) | morphology, reproductive | 41 |
| 7.6.3 Number of carpels per capsule | `carpels-per-capsule-2004` | no stage printed; number of carpels per capsule; printed cross-reference (4.2.15) | nominal [1, 2] (bicarpellate, tetracarpellate; class labels, not numeric carpel counts) | morphology, reproductive | 41 |
| 7.6.4 Bicarpellate capsule shape | `bicarpellate-capsule-shape-2004` | no stage printed; capsule from the middle of the main stem (Fig. 19); printed cross-reference (4.2.14) | nominal [1, 2, 3, 4] (tapered at apex, narrow oblong, broad oblong, square; shape classes, not ordered size) | morphology, reproductive | 42 |
| 7.6.5 Capsule arrangement | `capsule-arrangement-2004` | no stage printed; capsule arrangement (Fig. 20) | nominal [1, 2] (monocapsular; multicapsular, with number of capsules per node to be recorded in descriptor 7.8 Remarks) | morphology, reproductive | 42 |
| 7.6.6 Capsule hairiness | `capsule-hairiness-2004` | no stage printed; capsule hairiness (Fig. 6 and Fig. 10); printed cross-reference (4.2.16) | ordinal [0, 3, 5, 7] (glabrous, weak or sparse, medium, strong or profuse; no intermediate codes) | morphology, reproductive | 42 |
| 7.6.7 Shape of capsule hair | `capsule-hair-shape-2004` | no stage printed; shape of capsule hair (Fig. 7) | nominal [1, 2, 3] (short and straight, medium and straight, long and bent) | morphology, reproductive | 43 |

With this mission descriptor 7.5.22 completes section 7.5 (7.5.1–7.5.22
represented across Mission 030, PACK-EXPAND-007, PACK-EXPAND-040 and
PACK-EXPAND-041). Existing 7.6.1, 7.6.2, 7.6.8 and 7.6.13 were not
duplicated; 7.6.3–7.6.7 extend capsule descriptors and 7.6.9–7.6.12, 7.6.14
and 7.6.15 remain outstanding.

## Scientific caveats preserved

- **7.5.18 length of the longest lip.** Prints `Length of the longest lip
  [mm]` and `Length of the longest lip measured in mm` (p.40). No flower
  position or age, rule for identifying the longest lip when lips differ, lip
  endpoints, whether the corolla tube is included, fresh or dried state,
  plant stage, sample size, averaging basis, instrument or rounding is
  printed; declare them. Continuous `mm` with definitional minimum 0 and no
  printed maximum. The section 7 preamble's quantitative default (mean of at
  least five measurements per accession) is disclosed in method assumptions
  and must be reconciled explicitly. Distinct from corolla length (7.5.7),
  length of calyx lobe (7.5.9), style length (7.5.22) and lower lip colour
  (7.5.17).
- **7.5.19 absence/presence of foveola.** Prints `Absence/presence of
  foveola`, `Small V or W shaped depression in the interior middle of the
  corolla below the lower lip. (See Fig. 18)`, and states 0 absent, 1 present
  (p.40; Fig. 18 p.40). No flower position or age, plant stage, lighting,
  magnification, depth/size threshold distinguishing a foveola from another
  fold, sample size or replication is printed; declare them. Nominal binary
  [0,1]: codes are presence/absence classes, not quantities or severity; do
  not rank, average or infer depth/area from Fig. 18 without declared
  calibration. Distinct from corolla interior pigmentation (7.5.16), which
  records pigmentation pattern including supra/infra foveolate regions but
  not foveola presence, and from interior corolla colour (7.5.15) and lower
  lip colour (7.5.17).
- **7.5.20 anther filament colour.** Prints states 1 white, 2 white with
  violet dots, 99 other (specify in descriptor 7.8 Remarks) (p.41). No flower
  position or age, plant stage, lighting, colour chart or reference, violet
  dot threshold, sample size or replication is printed; declare them. Nominal
  [1,2,99]; 99 is an other category and not a quantity; do not rank, average
  or treat codes as measured colours. Distinct from anther connective tip
  gland (7.5.21), exterior/interior corolla colour (7.5.14/7.5.15), lower lip
  colour (7.5.17), calyx tip colour (7.5.8) and style length (7.5.22).
- **7.5.21 anther connective tip gland.** Prints states 0 absent, 1 present
  (p.41). No flower position or age, plant stage, lighting, magnification,
  definition or boundary of the connective tip or gland, criteria separating
  a gland from surrounding anther tissue, sample size or replication is
  printed; declare them. Nominal binary [0,1]: absence/presence class codes,
  not gland counts; do not average or treat as a count without a declared
  extension. Distinct from anther filament colour (7.5.20), extra-floral
  nectary development (7.5.4), leaf glands (7.4.15) and style length
  (7.5.22).
- **7.5.22 style length.** Prints `Style length`, printed cross-reference
  `(4.2.6)`, and states 1 short (stigma terminating below the position of
  anthers), 2 medium (stigma position at anther's level), 3 long (stigma
  protruding outside the position of anthers) (p.41). The printed
  cross-reference is retained as printed only and not interpreted. No flower
  position or age, plant stage, how anther level is judged, sample size or
  replication is printed; declare them. Ordinal three-state [1,2,3] for
  ordered relative stigma position; codes are not millimetre measurements,
  intervals are not equal, and codes must not be averaged or converted to mm
  without declared ordinal treatment/calibration. Distinct from corolla
  length (7.5.7), longest lip length (7.5.18), anther filament colour
  (7.5.20), anther connective tip gland (7.5.21) and calyx lobe length
  (7.5.9).
- **7.6.3 number of carpels per capsule.** Prints `Number of carpels per
  capsule`, printed cross-reference `(4.2.15)`, and states 1 bicarpellate,
  2 tetracarpellate (p.41). The printed cross-reference is retained as
  printed only and not interpreted. No capsule position, plant stage or
  maturity, method for observing or counting carpels, sample size or
  replication is printed; declare them. Nominal [1,2]: codes are class labels,
  not direct numeric carpel counts; do not average or treat codes as counts
  without a declared mapping. Distinct from number of locules per capsule
  (7.6.2), bicarpellate capsule shape (7.6.4), capsule arrangement (7.6.5),
  capsule dehiscence (7.6.13) and capsule length (7.6.8).
- **7.6.4 bicarpellate capsule shape.** Prints `Bicarpellate capsule shape`,
  printed cross-reference `(4.2.14)`, scope `Capsule from the middle of main
  stem. (See Fig. 19)`, and states 1 tapered at apex, 2 narrow oblong, 3
  broad oblong, 4 square (p.42; Fig. 19 p.42). The printed cross-reference is
  retained as printed only and not interpreted. No plant stage or capsule
  maturity, definition of the middle of the main stem, method for confirming
  bicarpellary, capsule orientation, lighting, dimensional or proportional
  thresholds separating states, sample size or replication is printed;
  declare them. Nominal [1,2,3,4] describing shape classes: not an ordered
  size scale or measurements; do not rank, average or convert codes to
  dimensions without a declared extension. Applies to bicarpellate capsules
  from the middle of the main stem only; do not apply to tetracarpellate
  capsules or infer carpel number from shape without independent confirmation.
  Distinct from 7.6.3, 7.6.5, 7.6.6, 7.6.7, 7.6.2 and the capsule dimensions
  7.6.8–7.6.10.
- **7.6.5 capsule arrangement.** Prints `Capsule arrangement`, `(See Fig. 20)`,
  and states 1 monocapsular, 2 multicapsular (record the number of capsules
  per node in descriptor 7.8 Remarks) (p.42; Fig. 20 p.42). For multicapsular
  records the printed instruction requires recording the number of capsules
  per node in descriptor 7.8 Remarks; do not store that count as a numeric
  value of this nominal scale without a declared extension. No plant stage,
  node position or stem portion, capsule counting rule, sample size or
  replication is printed; declare them. Nominal binary [1,2] arrangement
  classes, not quantities or ordered classes; do not average codes. Distinct
  from capsules per plant (7.6.1), carpels per capsule (7.6.3), bicarpellate
  capsule shape (7.6.4), capsule dehiscence (7.6.13) and capsule length
  (7.6.8).
- **7.6.6 capsule hairiness.** Prints `Capsule hairiness`, printed
  cross-reference `(4.2.16)`, `(See Fig. 6 and 10)`, and states 0 glabrous
  (hair absent), 3 weak or sparse, 5 medium, 7 strong or profuse (p.42;
  Fig. 6 p.31; Fig. 10 p.33). The printed cross-reference is retained as
  printed only and not interpreted. No capsule position or maturity, plant
  stage, lighting, magnification, capsule surface or region, density
  thresholds, sample size or replication is printed; declare them. Ordinal
  four-state [0,3,5,7]; codes are not hair counts or densities; do not
  interpolate missing codes (1, 2, 4, 6), convert to density without
  calibration, or average codes without a declared ordinal treatment.
  Distinct from shape of capsule hair (7.6.7), stem hairiness (7.3.3), leaf
  hairiness (7.4.2), petiole hairiness (7.4.21), calyx hairiness (7.5.10)
  and corolla hairiness (7.5.12).
- **7.6.7 shape of capsule hair.** Prints `Shape of capsule hair`, `(See
  Fig. 7)`, and states 1 short and straight, 2 medium and straight, 3 long
  and bent (printed p.43; Fig. 7 p.31). No capsule position or maturity,
  plant stage, capsule surface or region, magnification, length thresholds
  for short/medium/long, definition of bent, sample size or replication is
  printed; declare them. Nominal [1,2,3]; do not treat codes as length
  measurements or average them. Distinct from capsule hairiness (7.6.6),
  which scores amount rather than shape, and from leaf/stem/petiole/calyx/
  corolla hair-shape descriptors (7.4.3, 7.3.4, 7.4.22, 7.5.11, 7.5.13).
- **General timing and sampling.** No stage is printed for any of the ten 042
  descriptors, so none is asserted. The section 7 preamble says most
  observations are made at maximum vegetative growth stage (at 50% flowering)
  unless otherwise specified and quantitative descriptors record the mean of
  at least five measurements per accession; those defaults are disclosed in
  method assumptions, not stored as stage. Declare flower/capsule position
  and maturity, endpoints, foveola/gland boundaries, lighting, colour
  references, magnification, thresholds, sample sizes, averaging and
  observers.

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
225–264 (PACK-EXPAND-040) and 265–304 (PACK-EXPAND-041) use `-2004-` tokens,
`source_release: "2004"`, accessed date `2026-12-24` and full PDF SHA-256
locators. All 304 remain byte-unchanged. PACK-EXPAND-042 records 305–344 use
`-2004-` tokens, `source_release: "2004"`, accessed date `2026-12-24` and
full PDF SHA-256 locators; 7.6.7 locators cite printed p.43. Source
`ipgri2004.json` remains byte-unchanged with its legacy metadata retained.

Remaining manual descriptors not started here include 7.6.9 mean capsule
width, 7.6.10 mean capsule thickness, 7.6.11 anthocyanin coloration of
capsule, 7.6.12 colour of dry capsules, 7.6.14 type of capsule beak and
7.6.15 thickness of capsule mesocarp; 7.7.1 seed coat texture, 7.7.3 seed
shape, 7.7.4 seed coat percentage and 7.7.5 1000-seed weight; evaluation
8.2.2 amino acid composition, 8.2.4 oil composition, 8.2.5 oil stability,
8.3.2 micronutrients content and 8.3.3 anti-nutritional factors; and
sections 9–14 stress, marker and cytological descriptors. They remain
available for future missions and human adjudication.

## Rights and status

All new records are candidate-only (`status: candidate`,
`evidence_class: verified-primary`, `experimental_verification: none`) with no
reviewer field or approval flag. Source licence status remains `unverified`
and redistribution is not allowed. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
