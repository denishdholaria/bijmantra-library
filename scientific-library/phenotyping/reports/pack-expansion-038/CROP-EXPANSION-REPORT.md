# PACK-EXPAND-038 crop expansion report — sesame stem, branching, internode and leaf descriptors

**Mission:** PACK-EXPAND-038 (add ten unused 2004 descriptors from the
sesame manual to the sesame pack).
**Starting commit (main):** `8c975b5830d0166496b4cc1fa2e888b9cc3163ab`
(PACK-EXPAND-037).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sesame | 36 trait slugs / 144 records | 10 traits / 40 records | 46 trait slugs / 184 records |

Every pre-existing record is byte-unchanged (144 record files, including all
embedded earlier lock entries); the 40 new records form ten
trait–method–scale–variable chains appended at ID/file suffixes 145–184. No
new source file was added; all new records cite existing source 01 (the 2004
*Descriptors for sesame (Sesamum spp.)*), which is byte-unchanged. Programme
totals on this commit: **45 packs, 4,034 records, 158 source files, 0 packs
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
| Access | Characterization descriptors 7.3.5 on printed p.31 (Fig. 8 p.31); 7.3.6, 7.3.7 (Fig. 9 p.32), 7.3.9, 7.3.11 and 7.4.1 on printed p.32; 7.4.2 (Fig. 10 p.33), 7.4.3 (Fig. 7 p.31) and 7.4.4 (Fig. 11 p.33) on printed p.33; 7.4.6 (Fig. 13 p.34) on printed p.34 (local PDF pages 43–46) |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and printed-page locators are recorded. No
PDF, table, figure or long quotation is committed. Figures 7–11 and 13 were
read from the manual by reference/caption only and are not reproduced or
image-analysed.

## Additions (2004 descriptors, printed pp.31–34)

Scales preserve printed states and units. Nominal scales preserve the printed
state lists; ordinal 7.4.2 preserves the printed source scale [0,3,5,7];
7.3.9 is continuous `cm` and 7.3.11 is an integer count, each with
definitional minimum 0 and no printed maximum.

| Descriptor | Trait slug | Printed stage / scope | Scale / unit | Domain(s) | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.3.5 Stem shape in cross section | `stem-shape-cross-section-2004` | no stage printed; stem (cross section) | nominal [1, 2] (Fig. 8) | morphology | 31 |
| 7.3.6 Stem fasciation | `stem-fasciation-2004` | no stage printed; stem (fasciation) | nominal [0, 1] | morphology | 32 |
| 7.3.7 Stem branching | `stem-branching-2004` | no stage printed; stem (branching arrangement) | nominal [1, 2, 3, 4] (Fig. 9) | morphology | 32 |
| 7.3.9 Internode length [cm] | `internode-length-2004` | no stage printed; stem (internode) | continuous cm, minimum 0, no maximum | morphology | 32 |
| 7.3.11 Number of secondary branches | `secondary-branch-number-2004` | no stage printed; secondary branches | integer, minimum 0, unit secondary branches per plant | morphology | 32 |
| 7.4.1 Leaf colour | `leaf-colour-2004` | onset of flowering; leaf (fully formed functional leaf) | nominal [1, 2, 3, 4, 99] (99 other, 7.8 Remarks) | morphology | 32 |
| 7.4.2 Leaf hairiness | `leaf-hairiness-2004` | no stage printed; leaf (ventral surface of bottom leaves) | ordinal [0, 3, 5, 7] (Fig. 10, p.33) | morphology | 33 |
| 7.4.3 Shape of hair (leaf) | `leaf-hair-shape-2004` | no stage printed; leaf (hair) | nominal [1, 2, 3] (Fig. 7, p.31) | morphology | 33 |
| 7.4.4 Leaf arrangement | `leaf-arrangement-2004` | beginning of flowering; upper half of main stem (leaf arrangement) | nominal [1, 2, 3, 4] (Fig. 11) | morphology | 33 |
| 7.4.6 Basal leaf profile | `basal-leaf-profile-2004` | no stage printed; basal leaf (blade cross-section at middle) | nominal [1, 2, 3] (Fig. 13) | morphology | 34 |

Existing 7.3.8 branching pattern and 7.3.10 number of primary branches
(PACK-EXPAND-007) and 7.4.5 leaf shape (PACK-EXPAND-007) were not duplicated.
With this mission the section 7.3 stem descriptor series 7.3.1–7.3.11 is fully
represented across Mission 030, PACK-EXPAND-007, PACK-EXPAND-037 and
PACK-EXPAND-038.

## Scientific caveats preserved

- **7.3.5 stem shape in cross section.** Prints only the heading, states 1
  round, 2 square, and `(See Fig. 8)` (p.31). No stem region or age, section
  height or plane, plant stage, fresh or dried condition, angular tolerance,
  sample size, replication or observer rule is printed; declare them. Nominal
  [1,2] scale; do not treat codes as ordered or as a geometric measurement.
  Distinct from stem fasciation (7.3.6) and stem hairiness (7.3.3).
- **7.3.6 stem fasciation.** Prints only the heading and 0 absent, 1 present.
  No definition or threshold for fasciation, stem region, plant stage, sample
  size, replication or observer rule is printed; declare them. Nominal binary
  [0,1] scale; do not treat as a severity score or frequency. Distinct from
  stem shape in cross section (7.3.5), stem branching (7.3.7) and branching
  pattern (7.3.8).
- **7.3.7 stem branching.** Prints only the heading, states 1 opposite, 2
  alternate, 3 ternate, 4 mixed, and `(See Fig. 9)` (p.32). No stem region,
  node series, plant stage, mixed-pattern rule, sample size, replication or
  observer rule is printed; declare them. Nominal [1,2,3,4] scale; 'mixed' is
  a distinct category, not a mixture of numeric values. Distinct from
  branching pattern by position (7.3.8) and leaf arrangement (7.4.4).
- **7.3.9 internode length.** Prints `Internode length [cm]` and `Measured as
  an average of 10 internode distances on the same stalk, with five replicate
  branches from the same plant`. The relation between the 10 distances and
  five replicate branches (e.g. 10 per branch or pooled), internode endpoints
  (node to node), branch orders, internode positions, plant stage, fresh or
  dried state, instrument and rounding are not printed; declare them and
  preserve the printed wording. The section 7 preamble also says quantitative
  descriptors record the mean of at least five measurements per accession; the
  descriptor's specific 10-distance and five-branch prescription is retained
  and should be reconciled explicitly with the preamble in the study protocol.
  Continuous cm with definitional minimum 0 and no maximum printed; do not
  convert to mm or substitute plant height (7.3.1) or stem height to first
  branch (8.1.3) without declaration.
- **7.3.11 number of secondary branches.** Prints only the heading. No
  definition of a secondary branch, plant stage, sample size, replication,
  per-plant versus mean count, minimum branch length or observer rule is
  printed; declare them. Integer count scale with minimum 0, no maximum printed
  and unit `secondary branches per plant`; do not confuse with number of
  primary branches (7.3.10) or primary-plus-secondary totals.
- **7.4.1 leaf colour.** Prints `Recorded at onset of flowering on fully
  formed functional leaf (not at apex and not at physiological maturity)` and
  states 1 green, 2 green with yellowish cast, 3 green with blue-gray cast, 4
  green with purple cast, 99 other (specify in descriptor 7.8 Remarks). No leaf
  position or age among functional leaves, lighting, colour chart or
  reference, upper or lower surface, colour-cast threshold, sample size or
  replication is printed; declare them. Nominal [1,2,3,4,99] scale; 99 is an
  other category and not a quantity; do not rank or average codes. The section
  7 preamble notes that only main colours are listed.
- **7.4.2 leaf hairiness.** Prints `Recorded on ventral surface of bottom
  leaves (See Fig. 10)` and ordinal states 0 glabrous (hair absent), 3 weak or
  sparse, 5 medium, 7 strong or profuse (Fig. 10 p.33). No definition of bottom
  leaves, plant stage, lighting, magnification, vein versus blade area,
  density thresholds, sample size or replication is printed; declare them.
  Ordinal [0,3,5,7] scale; codes are not hair counts or densities; do not
  interpolate missing codes (1, 2, 4, 6), convert to density without
  calibration, or average codes unless the analysis declares an ordinal
  treatment. No stage is asserted because none is printed.
- **7.4.3 shape of hair (leaf).** Shares the heading `Shape of hair` with stem
  hair shape (7.3.4); prints states 1 short and straight, 2 medium and
  straight, 3 long and bent and `(See Fig. 7)` (Fig. 7 p.31, heading p.33). No
  leaf position or surface, plant stage, magnification, length thresholds,
  definition of bent, sample size or replication is printed; declare them.
  Nominal [1,2,3] scale; do not treat codes as length measurements or average
  them. Scoped to leaf hair under section 7.4; distinct from leaf hairiness
  (7.4.2), which scores amount rather than shape, and from stem hair shape
  (7.3.4).
- **7.4.4 leaf arrangement.** Prints `Recorded on the upper half of the main
  stem at beginning of flowering. (See Fig. 11)` and states 1 opposite, 2
  alternate, 3 ternate, 4 mixed (Fig. 11 p.33). No exact stem segment
  boundaries, number of nodes, definition of beginning of flowering, mixed
  rule, sample size or replication is printed; declare them. Nominal
  [1,2,3,4] scale; mixed is a category; do not substitute 50% flowering or
  whole-plant assessment. Distinct from stem branching (7.3.7) and branching
  pattern (7.3.8).
- **7.4.6 basal leaf profile.** Prints `Cross-section at the middle of the
  leaf blade. (See Fig. 13)` and states 1 flat, 2 cup shaped (concave), 3
  reverse cup shaped (convex) (Fig. 13 p.34). No definition of basal leaf
  selection, section plane relative to the midrib, adaxial or abaxial
  orientation for concave/convex, fresh or dried state, plant stage, sample
  size or replication is printed; declare them. Nominal [1,2,3] scale; no
  stage is asserted because none is printed; do not merge two-dimensional
  outline shape (7.4.5) or cotyledon shape (7.1.3) with cross-sectional
  profile.
- **General timing and sampling.** No stage is printed for 7.3.5, 7.3.6, 7.3.7,
  7.3.9, 7.3.11, 7.4.2, 7.4.3 or 7.4.6, so none is asserted. The section 7
  preamble says most observations are made at maximum vegetative growth stage
  (at 50% flowering) unless otherwise specified and quantitative descriptors
  record the mean of at least five measurements per individual accession;
  those defaults are disclosed in method assumptions, not silently stored as
  stage.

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
(PACK-EXPAND-037) use `-2004-` tokens, `source_release: "2004"`, accessed
date `2026-12-24` and full PDF SHA-256 locators. All 144 remain byte-unchanged.
PACK-EXPAND-038 records 145–184 use `-2004-` tokens, `source_release: "2004"`,
accessed date `2026-12-24` and full PDF SHA-256 locators. Source
`ipgri2004.json` remains byte-unchanged with its legacy metadata retained.

Remaining manual descriptors not started here include 7.4.7 basal leaf margin,
7.4.8 lobe incision of basal leaf, 7.4.9–7.4.14 leaf dimensions, 7.4.15 leaf
glands, 7.4.16 leaf angle to main stem, 7.4.17–7.4.19 petiole lengths, 7.4.20
petiole colour, 7.4.21 petiole hairiness and 7.4.22 shape of petiole hair;
section 7.5 inflorescence 7.5.1 and 7.5.4–7.5.22; section 7.6 capsule
descriptors other than those already encoded; 7.7.1 seed coat texture, 7.7.3
seed shape, 7.7.4 seed coat percentage and 7.7.5 1000-seed weight; evaluation
8.2.2 amino acid composition, 8.2.4 oil composition, 8.2.5 oil stability,
8.3.2 micronutrients content and 8.3.3 anti-nutritional factors; and sections
9–14 stress, marker and cytological descriptors. They remain available for
future missions and human adjudication.

## Rights and status

All new records are candidate-only (`status: candidate`,
`evidence_class: verified-primary`, `experimental_verification: none`) with no
reviewer field or approval flag. Source licence status remains `unverified`
and redistribution is not allowed. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
