# PACK-EXPAND-037 crop expansion report — sesame seedling, root, stem-hairiness and hair-shape descriptors

**Mission:** PACK-EXPAND-037 (add ten unused 2004 descriptors from the
sesame manual to the sesame pack).
**Starting commit (main):** `2ca6b4bba2a0f3380aa1da354423d8a688b049a8`
(PACK-EXPAND-036).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sesame | 26 trait slugs / 104 records | 10 traits / 40 records | 36 trait slugs / 144 records |

Every pre-existing record is byte-unchanged (104 record files, including all
embedded earlier lock entries); the 40 new records form ten
trait–method–scale–variable chains appended at ID/file suffixes 105–144. No
new source file was added; all new records cite existing source 01 (the 2004
*Descriptors for sesame (Sesamum spp.)*), which is byte-unchanged. Programme
totals on this commit: **45 packs, 3,994 records, 158 source files, 0 packs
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
| Access | Characterization descriptors 7.1.1, 7.1.2, 7.1.3, 7.1.4, 7.1.5, 7.1.6, 7.1.7 on printed p.28; 7.2.3 and 7.3.3 on printed p.30 (7.3.3 Fig. 6 on printed p.31); 7.3.4 on printed p.31 (local PDF pages 40–43) |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and printed-page locators are recorded. No
PDF, table, figure or long quotation is committed.

## Additions (2004 descriptors, printed pp.28, 30–31)

Scales preserve printed states and units. Nominal scales preserve the printed
state lists; ordinal 7.3.3 preserves the printed source scale [0,3,5,7]; the
two length descriptors are continuous `mm` with definitional minimum 0 and no
printed maximum.

| Descriptor | Trait slug | Printed stage / scope | Scale / unit | Domain(s) | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.1.1 Leaf enations | `leaf-enations-2004` | within 7 to 15 days after germination; leaf (enations) | nominal [0, 1] | morphology, seedling | 28 |
| 7.1.2 Colour of cotyledons | `cotyledon-colour-2004` | within 7 to 15 days after germination; cotyledons | nominal [1, 2] | morphology, seedling | 28 |
| 7.1.3 Shape of cotyledons | `cotyledon-shape-2004` | within 7 to 15 days after germination; cotyledons | nominal [1, 2, 99] (99 other, 7.8 Remarks) | morphology, seedling | 28 |
| 7.1.4 Cotyledon hairiness | `cotyledon-hairiness-2004` | within 7 to 15 days after germination; cotyledons | nominal [0, 1] | morphology, seedling | 28 |
| 7.1.5 Insertion of cotyledons | `cotyledon-insertion-2004` | within 7 to 15 days after germination; cotyledons | nominal [1, 2] | morphology, seedling | 28 |
| 7.1.6 Length of cotyledon [mm] | `cotyledon-length-2004` | within 7 to 15 days after germination; cotyledon | continuous mm, minimum 0, no maximum | morphology, seedling | 28 |
| 7.1.7 Length of hypocotyl [mm] | `hypocotyl-length-2004` | within 7 to 15 days after germination; hypocotyl | continuous mm, minimum 0, no maximum | morphology, seedling | 28 |
| 7.2.3 Root system | `root-system-2004` | no stage printed; root system | nominal [1, 2, 3] (Fig. 5) | morphology, roots | 30 |
| 7.3.3 Stem hairiness | `stem-hairiness-2004` | no stage printed; stem (hairiness) | ordinal [0, 3, 5, 7] (Fig. 6, p.31) | morphology | 30 |
| 7.3.4 Shape of hair | `stem-hair-shape-2004` | no stage printed; stem (hair) | nominal [1, 2, 3] (Fig. 7) | morphology | 31 |

## Scientific caveats preserved

- **7.1.1 leaf enations.** Prints only the heading and the two states: 0 absent,
  1 present. Section 7.1 states seedling observations are made within 7 to 15
  days after germination, but no leaf position or age, enation definition,
  sample size, replication, lighting or observer rule is printed; declare them.
  Nominal binary [0,1] scale; do not treat 0/1 as a continuous measurement or
  average codes. The section 7 preamble says quantitative descriptors are
  recorded as the mean of at least five measurements per accession, but prints
  no such sample rule for this qualitative descriptor.
- **7.1.2 colour of cotyledons.** Prints only the heading and two states: 1
  green, 2 green with white margin. Section 7.1 supplies the 7–15 day
  observation window; the section 7 preamble notes only main colours are
  listed. No lighting, colour chart, margin width threshold, sample size or
  replication is printed; declare them. Nominal [1,2] scale; do not rank,
  average or interpolate states. No other state is printed; record other forms
  only under a declared extension and descriptor 7.8 Remarks.
- **7.1.3 shape of cotyledons.** Prints only the heading and three states: 1
  flat, 2 cup shaped, 99 other (specify in descriptor 7.8 Remarks). No shape
  definition, flat/cup boundary, viewing orientation, sample size or
  replication is printed; declare them. Nominal [1,2,99] scale; 99 is an other
  category and must not be treated as a quantity or ordered with 1 and 2.
- **7.1.4 cotyledon hairiness.** Prints only the heading and 0 absent, 1
  present. No cotyledon surface, magnification, hair density threshold, sample
  size or replication is printed; declare them. Nominal binary [0,1] scale; do
  not treat 0/1 as a hair count or density measurement. Distinct from stem
  hairiness (7.3.3), stem hair shape (7.3.4) and leaf hairiness.
- **7.1.5 insertion of cotyledons.** Prints only the heading and 1 sessile, 2
  pedicellate. No petiole-length threshold separating sessile from pedicellate,
  viewing orientation, sample size or replication is printed; declare the
  criterion used rather than assuming one. Nominal [1,2] scale; do not treat
  codes as a petiole-length measurement or average them.
- **7.1.6 length of cotyledon and 7.1.7 length of hypocotyl.** Each prints only
  its heading with unit `[mm]`. Section 7.1 supplies the 7–15 day window and
  the section 7 preamble says to record the mean of at least five measurements
  per individual accession for quantitative descriptors. No endpoints
  (including whether a petiole or base is included, or root collar to
  cotyledon node), orientation or straightening rule, instrument, handling of
  damaged organs, whether five different seedlings are required, hydration
  condition or rounding is printed; declare them. Continuous mm with
  definitional lower bound 0 and no maximum printed. Distinct from each other
  and from post-germination plant height at flower initiation (7.3.1).
- **7.2.3 root system.** Prints the heading, states 1 shallow fibrous, 2 deep
  thin taproot, 3 tuberous thick taproot, and `(See Fig. 5)`. No plant stage,
  excavation or washing protocol, soil/substrate or pot conditions, depth or
  thickness thresholds, sample size, replication, boundary rules or observer
  rule is printed; declare them. Nominal [1,2,3] scale; do not treat codes as
  ordered depth classes or average them. The section 7 preamble says most
  observations should be made at maximum vegetative growth stage (at 50%
  flowering) unless otherwise specified; the descriptor prints no stage, so no
  stage is asserted and the actual stage must be declared.
- **7.3.3 stem hairiness.** Prints the heading, states 0 glabrous (hair absent),
  3 weak or sparse, 5 medium, 7 strong or profuse, and `(See Fig. 6)` (Fig. 6
  printed p.31). No stem region or age, plant stage, lighting, magnification,
  sample size, replication or scoring thresholds is printed; declare them.
  Ordinal source scale [0,3,5,7]; codes are not hair counts or densities, so do
  not interpolate missing codes (1, 2, 4, 6), convert to density without
  calibration, or average codes unless the analysis declares an ordinal
  treatment. The section 7 preamble notes most observations at 50% flowering
  unless otherwise specified; no stage is printed and none is asserted.
- **7.3.4 shape of hair.** Prints the heading, states 1 short and straight, 2
  medium and straight, 3 long and bent, and `(See Fig. 7)`. No stem region,
  plant stage, magnification, length thresholds separating short/medium/long,
  definition of bent, sample size or replication is printed; declare them.
  Nominal [1,2,3] scale; do not treat codes as length measurements or average
  them. The heading is shared with leaf hair shape (7.4.3, same Fig. 7), so
  record the organ scored; this record is scoped to stem hair under section
  7.3. Distinct from stem hairiness (7.3.3), which scores amount rather than
  shape; do not merge amount and shape or extend scoring to leaf hairs.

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
`source_release: "2004"` and accessed date `2026-12-22`. All 104 remain
byte-unchanged. PACK-EXPAND-037 records 105–144 use `-2004-` tokens,
`source_release: "2004"`, accessed date `2026-12-24` and full PDF SHA-256
locators. Source `ipgri2004.json` remains byte-unchanged with its legacy
metadata retained.

Remaining manual descriptors not started here include 7.3.5 stem shape in
cross section, 7.3.6 stem fasciation, 7.3.7 stem branching, 7.3.9 internode
length, 7.3.11 secondary branches; section 7.4 leaf characters 7.4.1–7.4.22;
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
