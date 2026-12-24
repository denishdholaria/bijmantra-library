# PACK-EXPAND-039 crop expansion report — sesame leaf margin, dimensions, glands and angle

**Mission:** PACK-EXPAND-039 (add ten unused 2004 characterization
descriptors from the sesame manual to the sesame pack).
**Starting commit (main):** `d5f09b97bffa4424667a9466673395f322c03553`
(PACK-EXPAND-038).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sesame | 46 trait slugs / 184 records | 10 traits / 40 records | 56 trait slugs / 224 records |

Every pre-existing record is byte-unchanged (184 record files, including all
embedded earlier lock entries); the 40 new records form ten
trait–method–scale–variable chains appended at ID/file suffixes 185–224. No
new source file was added; all new records cite existing source 01 (the 2004
*Descriptors for sesame (Sesamum spp.)*), which is byte-unchanged. Programme
totals on this commit: **45 packs, 4,074 records, 158 source files, 0 packs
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
| Access | Characterization descriptors 7.4.7 (Fig. 14) and 7.4.8 (Fig. 15) on printed p.35; 7.4.9–7.4.16 (Fig. 16) on printed p.36 (local PDF pages 47–48) |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and printed-page locators are recorded. No
PDF, table, figure or long quotation is committed. Figures 14–16 were read
from the manual by reference/caption only and are not reproduced or
image-analysed.

## Additions (2004 descriptors, printed pp.35–36)

Scales preserve printed states and units. Nominal scales preserve the printed
state lists; ordinal 7.4.8 preserves the printed source scale [0,3,5,7] as
ordered incision classes and ordinal 7.4.16 preserves the printed threshold
classes [1,2,3]; 7.4.9–7.4.14 are continuous `cm` with definitional minimum 0
and no printed maximum.

| Descriptor | Trait slug | Printed stage / scope | Scale / unit | Domain(s) | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.4.7 Basal leaf margin | `basal-leaf-margin-2004` | no stage printed; basal leaf (margin) | nominal [1, 2, 3] (Fig. 14) | morphology | 35 |
| 7.4.8 Lobe incision of basal leaf | `basal-leaf-lobe-incision-2004` | beginning of flowering; basal leaf (lobe incision, lower half of main stem) | ordinal [0, 3, 5, 7] (Fig. 15), most common state | morphology | 35 |
| 7.4.9 Length of basal leaf [cm] | `basal-leaf-length-2004` | no stage printed; basal leaf | continuous cm, minimum 0, no maximum | morphology | 36 |
| 7.4.10 Width of basal leaf [cm] | `basal-leaf-width-2004` | no stage printed; basal leaf | continuous cm, minimum 0, no maximum | morphology | 36 |
| 7.4.11 Length of middle (mid-level/mid-height) leaf [cm] | `middle-leaf-length-2004` | no stage printed; middle leaf | continuous cm, minimum 0, no maximum | morphology | 36 |
| 7.4.12 Width of middle (mid-level/mid-height) leaf [cm] | `middle-leaf-width-2004` | no stage printed; middle leaf | continuous cm, minimum 0, no maximum (widest point) | morphology | 36 |
| 7.4.13 Length of top leaf [cm] | `top-leaf-length-2004` | no stage printed; top leaf | continuous cm, minimum 0, no maximum (top at five cm below apex) | morphology | 36 |
| 7.4.14 Width of top leaf [cm] | `top-leaf-width-2004` | no stage printed; top leaf | continuous cm, minimum 0, no maximum (widest point; top at five cm below apex) | morphology | 36 |
| 7.4.15 Leaf glands | `leaf-glands-2004` | no stage printed; leaf (glands) | nominal [0, 1] | morphology | 36 |
| 7.4.16 Leaf angle to main stem | `leaf-angle-main-stem-2004` | no stage printed; leaf angle to main stem | ordinal [1, 2, 3] (Fig. 16), threshold classes | morphology | 36 |

Existing 7.4.1–7.4.6 (including 7.4.5 leaf shape and 7.4.6 basal leaf profile)
were not duplicated. With this mission section 7.4 descriptors 7.4.1–7.4.16
are represented across PACK-EXPAND-038 and PACK-EXPAND-039; petiole descriptors
7.4.17–7.4.22 remain outstanding.

## Scientific caveats preserved

- **7.4.7 basal leaf margin.** Prints the heading, states 1 entire, 2 serrate,
  3 dentate, and `(See Fig. 14)` (p.35). No stage, definition of basal leaf,
  leaf age or position, magnification, tooth-orientation criteria,
  mixed-margin rule, sample size, replication or observer rule is printed;
  declare them. Nominal [1,2,3] scale; do not rank or average codes. Distinct
  from lobe incision of basal leaf (7.4.8) and basal leaf profile (7.4.6).
- **7.4.8 lobe incision of basal leaf.** Prints `Recorded on the lower half of
  the main stem at beginning of flowering based on the most common state. (See
  Fig. 15)` and states 0 absent (leaf entire), 3 weak, 5 medium, 7 strong
  (three or more lobes) (Fig. 15 p.35). Stage `beginning of flowering` is
  recorded in scope. No boundary for the lower half, sampling frame, leaves or
  plants assessed, computation of the most common state, weak/medium lobe-depth
  thresholds, tie handling, sample size, replication or observer rule is
  printed; declare them. Ordinal four-state [0,3,5,7] scale with no printed
  intermediate codes; do not interpolate (1, 2, 4, 6), average codes without a
  declared ordinal treatment, or treat classes as raw lobe counts or
  continuous depth. The source's modal summary must not be recorded as a mean
  score without a declared method. Distinct from basal leaf margin (7.4.7),
  leaf shape (7.4.5) and basal leaf profile (7.4.6).
- **7.4.9–7.4.14 leaf dimensions.** Printed lines give means of five leaves:
  7.4.9 mean length of five leaves from the basal portion of the main stem;
  7.4.10 mean width of five leaves from the basal portion (no widest-point
  wording printed for 7.4.10); 7.4.11 mean length of five leaves from the
  middle (mid-level/mid-height) portion; 7.4.12 mean width measured at the
  widest point of five leaves from the middle portion; 7.4.13 mean length of
  five leaves from the top of the main stem at five cm below the apex; 7.4.14
  mean width measured at the widest point of five leaves from the top of the
  main stem at five cm below the apex. For all six, no stage, portion
  boundaries, whether five leaves come from one or several plants, leaf ages
  or positions, length endpoints (whether petiole is included), blade
  flattening, fresh or dried state, instrument or rounding is printed; declare
  them. For 7.4.13/7.4.14 declare whether `five cm below the apex` is a single
  sampling position or a zone boundary. Preserve the printed five-leaf mean
  wording and reconcile it explicitly with the section 7 preamble's default of
  at least five measurements per accession. Continuous `cm` scales with
  definitional minimum 0 and no printed maximum; do not substitute another
  leaf position, organ dimension or unit. Do not import the widest-point
  wording from 7.4.12/7.4.14 into 7.4.10.
- **7.4.15 leaf glands.** Prints the heading and states 0 absent, 1 present;
  no definition or size threshold for a gland, leaf position or age, surface,
  lighting, magnification, sample size, replication or observer rule is
  printed; declare them. Nominal binary [0,1] scale; do not treat as gland
  count, density or severity score. Distinct from leaf enations (7.1.1), leaf
  hairiness (7.4.2), leaf colour (7.4.1) and petiole hairiness (7.4.21).
- **7.4.16 leaf angle to main stem.** Prints `Measured on the main stem and
  not on the branches. (See Fig. 16)` and states 1 acute (<90°), 2 horizontal
  (=90°), 3 drooping (>90°) (Fig. 16 p.36). The main-stem-not-branches
  restriction is recorded. No leaf position or age, angle reference line,
  instrument, near-90° boundary rule, plant stage, sample size, replication or
  observer rule is printed; declare them. Ordinal three-class [1,2,3] scale
  reflecting ordered printed threshold classes; grouped classes are not
  measured degrees, and codes must not be converted to continuous degree
  values or averaged without a declared ordinal treatment. Distinct from leaf
  arrangement (7.4.4) and stem branching (7.3.7); do not measure branch leaves
  under this descriptor.
- **General timing and sampling.** No stage is printed for 7.4.7 or
  7.4.9–7.4.16, so none is asserted; 7.4.8 prints `beginning of flowering` and
  that stage is recorded. The section 7 preamble says most observations are
  made at maximum vegetative growth stage (at 50% flowering) unless otherwise
  specified and quantitative descriptors record the mean of at least five
  measurements per individual accession; those defaults are disclosed in
  method assumptions, not silently stored as stage.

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
(PACK-EXPAND-037) and 145–184 (PACK-EXPAND-038) use `-2004-` tokens,
`source_release: "2004"`, accessed date `2026-12-24` and full PDF SHA-256
locators. All 184 remain byte-unchanged. PACK-EXPAND-039 records 185–224 use
`-2004-` tokens, `source_release: "2004"`, accessed date `2026-12-24` and full
PDF SHA-256 locators. Source `ipgri2004.json` remains byte-unchanged with its
legacy metadata retained.

Remaining manual descriptors not started here include 7.4.17–7.4.19 petiole
lengths, 7.4.20 petiole colour, 7.4.21 petiole hairiness and 7.4.22 shape of
petiole hair; section 7.5 inflorescence 7.5.1 and 7.5.4–7.5.22; section 7.6
capsule descriptors other than those already encoded; 7.7.1 seed coat texture,
7.7.3 seed shape, 7.7.4 seed coat percentage and 7.7.5 1000-seed weight;
evaluation 8.2.2 amino acid composition, 8.2.4 oil composition, 8.2.5 oil
stability, 8.3.2 micronutrients content and 8.3.3 anti-nutritional factors;
and sections 9–14 stress, marker and cytological descriptors. They remain
available for future missions and human adjudication.

## Rights and status

All new records are candidate-only (`status: candidate`,
`evidence_class: verified-primary`, `experimental_verification: none`) with no
reviewer field or approval flag. Source licence status remains `unverified`
and redistribution is not allowed. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
