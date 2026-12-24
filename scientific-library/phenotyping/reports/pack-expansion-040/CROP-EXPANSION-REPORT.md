# PACK-EXPAND-040 crop expansion report — sesame petiole and inflorescence descriptors

**Mission:** PACK-EXPAND-040 (add ten unused 2004 characterization
descriptors from the sesame manual to the sesame pack).
**Starting commit (main):** `d21a06cb4a92c1d51b68fd6bd338f14a50d38788`
(PACK-EXPAND-039).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sesame | 56 trait slugs / 224 records | 10 traits / 40 records | 66 trait slugs / 264 records |

Every pre-existing record is byte-unchanged (224 record files, including all
embedded earlier lock entries); the 40 new records form ten
trait–method–scale–variable chains appended at ID/file suffixes 225–264. No
new source file was added; all new records cite existing source 01 (the 2004
*Descriptors for sesame (Sesamum spp.)*), which is byte-unchanged. Programme
totals on this commit: **45 packs, 4,114 records, 158 source files, 0 packs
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
| Access | Characterization descriptors 7.4.17–7.4.22 (Fig. 6, 7 and 10 references) on printed p.37; 7.5.4–7.5.7 (Fig. 17) on printed p.38 (local PDF pages 49–50) |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and printed-page locators are recorded. No
PDF, table, figure or long quotation is committed. Figures 6, 7, 10 and 17
were read from the manual by reference/caption only and are not reproduced or
image-analysed.

## Additions (2004 descriptors, printed pp.37–38)

Scales preserve printed states and units. Nominal scales preserve the printed
state lists; ordinal 7.4.21 preserves the printed source scale [0,3,5,7] and
ordinal 7.5.4 preserves [1,2,3,4] as ordered development/size classes; 7.4.17–
7.4.19 are continuous `cm` and 7.5.7 is continuous `mm`, each with
definitional minimum 0 and no printed maximum; 7.5.6 is an integer count with
minimum 0 and unit `nodes` recorded although no unit is printed.

| Descriptor | Trait slug | Printed stage / scope | Scale / unit | Domain(s) | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.4.17 Petiole length of basal leaf [cm] | `basal-leaf-petiole-length-2004` | no stage printed; five leaves from basal portion of main stem | continuous cm, minimum 0, no maximum | morphology | 37 |
| 7.4.18 Petiole length at middle (mid-level/mid-height) leaf [cm] | `middle-leaf-petiole-length-2004` | no stage printed; five leaves from middle portion of main stem | continuous cm, minimum 0, no maximum | morphology | 37 |
| 7.4.19 Petiole length of top leaf [cm] | `top-leaf-petiole-length-2004` | no stage printed; five leaves from top of main stem at five cm below apex | continuous cm, minimum 0, no maximum | morphology | 37 |
| 7.4.20 Petiole colour | `petiole-colour-2004` | no separate stage printed; observed on fully-formed, mature leaves | nominal [1, 2, 3, 4, 99] (99 other in descriptor 7.8 Remarks) | morphology | 37 |
| 7.4.21 Petiole hairiness | `petiole-hairiness-2004` | no stage printed; petiole hairiness (Fig. 6 and 10) | ordinal [0, 3, 5, 7] | morphology | 37 |
| 7.4.22 Shape of petiole hair | `petiole-hair-shape-2004` | no stage printed; shape of petiole hair (Fig. 7) | nominal [1, 2, 3] | morphology | 37 |
| 7.5.4 Extra-floral nectary development | `extra-floral-nectary-development-2004` | no stage printed; printed cross-reference (4.2.7), Fig. 17 | ordinal [1, 2, 3, 4] | morphology, reproductive | 38 |
| 7.5.5 Extra-floral nectar colour | `extra-floral-nectar-colour-2004` | no stage printed; extra-floral nectar colour | nominal [1, 2, 3] | morphology, reproductive | 38 |
| 7.5.6 Number of nodes to first flower | `nodes-to-first-flower-2004` | no stage printed; observed on the main stem; printed cross-reference (4.2.10) | integer count, minimum 0, unit `nodes` (no unit printed) | morphology, reproductive | 38 |
| 7.5.7 Corolla length [mm] | `corolla-length-2004` | no stage printed; average of five fully developed flowers | continuous mm, minimum 0, no maximum | morphology, reproductive | 38 |

Existing 7.4.1–7.4.16 and 7.5.2, 7.5.3 and 7.5.14 (encoded in earlier missions
including PACK-EXPAND-007, PACK-EXPAND-038 and PACK-EXPAND-039) were not
duplicated. With this mission section 7.4 leaf and petiole descriptors
7.4.1–7.4.22 are represented across the pack; 7.5.1 and 7.5.8–7.5.22 remain
outstanding.

## Scientific caveats preserved

- **7.4.17–7.4.19 petiole lengths.** Printed lines give means of five leaves
  from the basal portion of the main stem (7.4.17), middle (mid-level/
  mid-height) portion (7.4.18), or top of the main stem at five cm below the
  apex (7.4.19). For all three, no stage, portion boundary, whether five
  leaves come from one or several plants, leaf positions or ages, petiole
  endpoints (stem attachment to blade junction), whether the petiole or lamina
  base is included, handling of curved petioles, fresh or dried state,
  instrument or rounding is printed; declare them. Preserve the printed
  five-leaf mean wording and reconcile it explicitly with the section 7
  preamble's default of at least five measurements per accession. For 7.4.19
  declare whether `five cm below the apex` is a single sampling position or a
  zone boundary. Continuous `cm` scales with definitional minimum 0 and no
  printed maximum; do not substitute blade length or another leaf position.
- **7.4.20 petiole colour.** Prints `Observed on fully-formed, mature, leaves`
  and states 1 green, 2 greenish purple, 3 purple, 4 pink, 99 other (specify
  in descriptor 7.8 Remarks) (p.37). No leaf position or age beyond the
  fully-formed mature condition, separate plant stage, lighting, colour chart
  or reference, viewing surface, colour-shading threshold, sample size or
  replication is printed; declare them. Nominal [1,2,3,4,99] scale; 99 is an
  other category and not a quantity; do not rank or average codes. No stage
  key is asserted because no separate plant stage is printed beyond the leaf
  condition. Distinct from leaf colour (7.4.1), recorded at onset of flowering
  on a fully formed functional leaf, and from main stem colour; record the
  petiole organ only.
- **7.4.21 petiole hairiness.** Prints `Petiole hairiness`, `(See Fig. 6 and
  10)`, and states 0 glabrous (hair absent), 3 weak or sparse, 5 medium, 7
  strong or profuse (Fig. 6 p.31; Fig. 10 p.33; heading p.37). No stage, leaf
  position or age, lighting, magnification, petiole surface or margin area,
  density thresholds, sample size or replication is printed; declare them.
  Ordinal four-state [0,3,5,7] scale with no printed intermediate codes; do
  not interpolate (1, 2, 4, 6), convert to density without calibration, or
  average codes without a declared ordinal treatment. Distinct from leaf
  hairiness (7.4.2), stem hairiness (7.3.3), petiole hair shape (7.4.22) and
  leaf hair shape (7.4.3).
- **7.4.22 shape of petiole hair.** Prints `Shape of petiole hair`, states 1
  short and straight, 2 medium and straight, 3 long and bent, and `(See Fig.
  7)` (Fig. 7 p.31; heading p.37). No stage, leaf position or age,
  magnification, length thresholds for short/medium/long, definition of bent,
  sample size or replication is printed; declare them. Nominal [1,2,3] scale;
  do not treat codes as length measurements or average them. The heading is
  distinct from leaf hair shape (7.4.3) and stem hair shape (7.3.4), and the
  descriptor addresses shape rather than hairiness (7.4.21).
- **7.5.4 extra-floral nectary development.** Prints `Extra-floral nectary
  development`, printed cross-reference `(4.2.7)`, `(See Fig. 17)`, and states
  1 rudimentary, 2 small, 3 medium, 4 large (Fig. 17 p.38). The printed
  cross-reference is retained as printed only and not interpreted. No nectary
  location or organ, stage, lighting, magnification, size thresholds, sample
  size or replication is printed; declare them. Ordinal [1,2,3,4] scale
  reflecting ordered development or size classes; codes are not linear
  measurements, counts or equal intervals; do not average codes or infer
  dimensions from Fig. 17 without declared calibration and ordinal treatment.
  Distinct from extra-floral nectar colour (7.5.5) and leaf glands (7.4.15).
- **7.5.5 extra-floral nectar colour.** Prints the heading and states 1 light
  yellow, 2 yellow, 3 purple (p.38). No nectary location or organ, stage,
  nectar presence or secretion stage, lighting, colour reference, sample size
  or replication is printed; declare them. Nominal [1,2,3] scale; do not rank
  or average codes or treat them as a colour measurement; do not record other
  colours under the three printed states without a declared extension.
  Distinct from extra-floral nectary development (7.5.4), petiole colour
  (7.4.20), leaf colour (7.4.1) and corolla colours.
- **7.5.6 number of nodes to first flower.** Prints `Number of nodes to first
  flower`, printed cross-reference `(4.2.10)`, and `Observed on the main stem`
  (p.38). The printed cross-reference is retained as printed only and not
  interpreted. No starting node, node-counting rule, first-flower definition,
  plant stage, sample size, per-plant versus averaged count, replication or
  observer rule is printed; declare them. Integer count with definitional
  minimum 0 and no maximum printed; unit `nodes` is recorded although no unit
  is printed. Do not confuse nodes with days to first flower or flower
  counts. No stage is asserted; the quantitative preamble default of at least
  five measurements per accession and the actual stage/averaging basis must be
  declared. Distinct from days to 50% flowering (7.5.2), flowers per leaf axil
  (7.5.3), number of primary branches (7.3.10) and number of secondary
  branches (7.3.11); count nodes on the main stem only.
- **7.5.7 corolla length.** Prints `Corolla length [mm]` and `Average of five
  fully developed flowers` (p.38). No definition of fully developed, flower
  position or age, whether five flowers come from one or several plants,
  corolla endpoints (tube base to lobe tip or longest lip), whether the calyx
  is included, fresh or dried state, plant stage, instrument or rounding is
  printed; declare them. Continuous `mm` scale with definitional minimum 0 and
  no printed maximum; preserve the printed average-of-five wording and
  reconcile it explicitly with the section 7 preamble's default of at least
  five measurements per accession. Distinct from exterior corolla colour
  (7.5.14), interior corolla colour (7.5.15), length of the longest lip
  (7.5.18) and calyx lobe length (7.5.9).
- **General timing and sampling.** No stage is printed for any of the ten 040
  descriptors, so none is asserted; the leaf condition for 7.4.20 and the
  main-stem scope for 7.5.6 are not plant stages. The section 7 preamble says
  most observations are made at maximum vegetative growth stage (at 50%
  flowering) unless otherwise specified and quantitative descriptors record
  the mean of at least five measurements per accession; those defaults are
  disclosed in method assumptions, not silently stored as stage.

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
(PACK-EXPAND-037), 145–184 (PACK-EXPAND-038) and 185–224 (PACK-EXPAND-039) use
`-2004-` tokens, `source_release: "2004"`, accessed date `2026-12-24` and full
PDF SHA-256 locators. All 224 remain byte-unchanged. PACK-EXPAND-040 records
225–264 use `-2004-` tokens, `source_release: "2004"`, accessed date
`2026-12-24` and full PDF SHA-256 locators. Source `ipgri2004.json` remains
byte-unchanged with its legacy metadata retained.

Remaining manual descriptors not started here include 7.5.1 days to flower
initiation; 7.5.8 calyx tip colour, 7.5.9 length of calyx lobe, 7.5.10 calyx
hairiness, 7.5.11 shape of calyx hair, 7.5.12 corolla hairiness, 7.5.13 shape
of corolla hair, 7.5.15 interior corolla colour, 7.5.16 corolla interior
pigmentation, 7.5.17 lower lip colour, 7.5.18 length of the longest lip, 7.5.19
absence/presence of foveola, 7.5.20 anther filament colour, 7.5.21 anther
connective tip gland and 7.5.22 style length; section 7.6 capsule descriptors
other than those already encoded; 7.7.1 seed coat texture, 7.7.3 seed shape,
7.7.4 seed coat percentage and 7.7.5 1000-seed weight; evaluation 8.2.2 amino
acid composition, 8.2.4 oil composition, 8.2.5 oil stability, 8.3.2
micronutrients content and 8.3.3 anti-nutritional factors; and sections 9–14
stress, marker and cytological descriptors. They remain available for future
missions and human adjudication.

## Rights and status

All new records are candidate-only (`status: candidate`,
`evidence_class: verified-primary`, `experimental_verification: none`) with no
reviewer field or approval flag. Source licence status remains `unverified`
and redistribution is not allowed. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
