# PACK-EXPAND-041 crop expansion report — sesame inflorescence descriptors

**Mission:** PACK-EXPAND-041 (add ten unused 2004 characterization
descriptors from the sesame manual section 7.5 to the sesame pack).
**Starting commit (main):** `1fefb4d053fc4508e1de9c4828f224a7f0488652`
(PACK-EXPAND-040).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sesame | 66 trait slugs / 264 records | 10 traits / 40 records | 76 trait slugs / 304 records |

Every pre-existing record is byte-unchanged (264 record files, including all
embedded earlier lock entries); the 40 new records form ten
trait–method–scale–variable chains appended at ID/file suffixes 265–304. No
new source file was added; all new records cite existing source 01 (the 2004
*Descriptors for sesame (Sesamum spp.)*), which is byte-unchanged. Programme
totals on this commit: **45 packs, 4,154 records, 158 source files, 0 packs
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
| Access | Characterization descriptors 7.5.1 on printed p.37; 7.5.8 on printed p.38; 7.5.9–7.5.13 on printed p.39; 7.5.15–7.5.17 on printed p.40 (local PDF pages 49–52). Figure pages confirmed by caption: Fig. 6 and Fig. 7 printed p.31; Fig. 10 printed p.33 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and printed-page locators are recorded. No
PDF, table, figure or long quotation is committed. Figures 6, 7 and 10 were
read from the manual by reference/caption only and are not reproduced or
image-analysed.

## Additions (2004 descriptors, printed pp.37–40)

Scales preserve printed states and units. Nominal scales preserve the printed
state lists; ordinal 7.5.10 and 7.5.12 preserve [0,3,5,7]; 7.5.1 is continuous
`days` with printed symbol `[d]` following the existing 7.5.2 convention; 7.5.9
is continuous `mm`. Both continuous scales carry definitional minimum 0 and no
printed maximum.

| Descriptor | Trait slug | Printed stage / scope | Scale / unit | Domain(s) | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.5.1 Days to flower initiation [d] | `days-to-flower-initiation-2004` | no stage printed; number of days from sowing or first irrigation to first flower initiation | continuous days (printed `[d]`), minimum 0, no maximum | phenology | 37 |
| 7.5.8 Calyx tip colour | `calyx-tip-colour-2004` | no stage printed; calyx tip colour | nominal [1, 2, 99] (green, purple, 99 other in descriptor 7.8 Remarks) | reproductive, quality | 38 |
| 7.5.9 Length of calyx lobe [mm] | `calyx-lobe-length-2004` | no stage printed; average of five fully developed flowers | continuous mm, minimum 0, no maximum | morphology, reproductive | 39 |
| 7.5.10 Calyx hairiness | `calyx-hairiness-2004` | no stage printed; calyx hairiness (Fig. 6 and 10) | ordinal [0, 3, 5, 7] | morphology, reproductive | 39 |
| 7.5.11 Shape of calyx hair | `calyx-hair-shape-2004` | no stage printed; shape of calyx hair (Fig. 7) | nominal [1, 2, 3] | morphology, reproductive | 39 |
| 7.5.12 Corolla hairiness | `corolla-hairiness-2004` | no stage printed; corolla hairiness (Fig. 6 and 10), printed cross-reference (4.2.8) | ordinal [0, 3, 5, 7] | morphology, reproductive | 39 |
| 7.5.13 Shape of corolla hair | `corolla-hair-shape-2004` | no stage printed; shape of corolla hair (Fig. 7) | nominal [1, 2, 3] | morphology, reproductive | 39 |
| 7.5.15 Interior corolla colour | `interior-corolla-colour-2004` | no stage printed; interior corolla colour | nominal [1, 2, 3, 4, 5, 6, 7, 8, 9, 99] (state 9 light maroon; 99 other in descriptor 7.8 Remarks) | reproductive, quality | 40 |
| 7.5.16 Corolla interior pigmentation | `corolla-interior-pigmentation-2004` | no stage printed; corolla interior pigmentation, source note dark violet/purple/red flakes | nominal [0, 1, 2, 3, 4, 99] (pattern/location categories; 99 other in descriptor 7.8 Remarks) | reproductive, quality | 40 |
| 7.5.17 Lower lip colour | `lower-lip-colour-2004` | no stage printed; lower lip colour, printed cross-reference (4.2.3) | nominal [0, 1] (colourless, coloured) | reproductive, quality | 40 |

Existing 7.5.2–7.5.7 and 7.5.14 (encoded in Mission 030, PACK-EXPAND-007 and
PACK-EXPAND-040) were not duplicated. With this mission 7.5.1–7.5.17 are
represented across the pack; 7.5.18–7.5.22 remain outstanding.

## Scientific caveats preserved

- **7.5.1 days to flower initiation.** Prints `Days to flower initiation [d]`
  and `Number of days from sowing or first irrigation to first flower
  initiation` (p.37). No definition of first flower initiation, sampling row or
  plants, observation frequency or time of day, per-plant versus plot or
  accession count, averaging basis or observer rule is printed; declare them.
  Preserve the dual sowing/first-irrigation day-zero origin and do not silently
  choose one. Continuous days with definitional minimum 0 and no printed
  maximum; unit recorded as `days` although the printed symbol is `[d]`,
  following the existing 7.5.2 convention. No stage key is asserted; the event
  is first flower initiation, and the quantitative preamble default of at
  least five measurements per accession must be reconciled explicitly.
  Distinct from days to 50% flowering (7.5.2), nodes to first flower (7.5.6),
  flowers per leaf axil (7.5.3) and plant height at flower initiation (7.3.1).
- **7.5.8 calyx tip colour.** Prints states 1 green, 2 purple, 99 other
  (specify in descriptor 7.8 Remarks) (p.38). No definition or boundary for
  calyx tip, flower position or age, plant stage, lighting, colour chart or
  reference, threshold between green and purple, sample size or replication is
  printed; declare them. Nominal [1,2,99]; 99 is an other category, not a
  quantity; do not rank or average codes. Distinct from exterior corolla
  colour (7.5.14), interior corolla colour (7.5.15), lower lip colour (7.5.17)
  and calyx lobe/hair descriptors.
- **7.5.9 length of calyx lobe.** Prints `Length of calyx lobe [mm]` and
  `Average of five fully developed flowers` (p.39). No definition of fully
  developed, flower position or age, whether five flowers come from one or
  multiple plants, calyx lobe endpoints or which lobe if unequal, whether the
  calyx tube is included, fresh or dried state, plant stage, instrument or
  rounding is printed; declare them. Continuous `mm` with definitional minimum
  0 and no printed maximum; preserve the printed average-of-five wording and
  reconcile it explicitly with the section 7 preamble's at-least-five-
  measurements default. Distinct from corolla length (7.5.7), length of the
  longest lip (7.5.18), calyx tip colour (7.5.8), calyx hairiness (7.5.10) and
  shape of calyx hair (7.5.11).
- **7.5.10 calyx hairiness.** Prints `Calyx hairiness`, `(See Fig. 6 and 10)`
  and states 0 glabrous (hair absent), 3 weak or sparse, 5 medium, 7 strong or
  profuse (Fig. 6 p.31; Fig. 10 p.33; heading p.39). No flower position or
  age, plant stage, lighting, magnification, calyx region, density thresholds,
  sample size or replication is printed; declare them. Ordinal four-state
  [0,3,5,7]; codes are not hair counts or densities; do not interpolate missing
  codes (1, 2, 4, 6), convert to density without calibration, or average codes
  without a declared ordinal treatment. Distinct from corolla hairiness
  (7.5.12), shape of calyx hair (7.5.11), shape of corolla hair (7.5.13), leaf
  hairiness (7.4.2), stem hairiness (7.3.3) and petiole hairiness (7.4.21).
- **7.5.11 shape of calyx hair.** Prints `Shape of calyx hair`, states 1 short
  and straight, 2 medium and straight, 3 long and bent, and `(See Fig. 7)`
  (Fig. 7 p.31; heading p.39). No flower position or age, plant stage, calyx
  region, magnification, length thresholds for short/medium/long, definition of
  bent, sample size or replication is printed; declare them. Nominal [1,2,3];
  do not treat codes as length measurements or average them. Distinct from
  leaf hair shape (7.4.3), stem hair shape (7.3.4), petiole hair shape
  (7.4.22) and shape of corolla hair (7.5.13), and from amount-scoring calyx
  hairiness (7.5.10).
- **7.5.12 corolla hairiness.** Prints `Corolla hairiness`, printed
  cross-reference `(4.2.8)`, `(See Fig. 6 and 10)` and the same four states 0
  glabrous (hair absent), 3 weak or sparse, 5 medium, 7 strong or profuse
  (Fig. 6 p.31; Fig. 10 p.33; heading p.39). No flower position or age, plant
  stage, corolla region or surface, lighting, magnification, density
  thresholds, sample size or replication is printed; declare them. The printed
  cross-reference is retained as printed only and not interpreted. Ordinal
  [0,3,5,7] with no intermediate codes; do not interpolate or average codes
  without declared ordinal treatment. Distinct from calyx hairiness (7.5.10),
  shape of corolla hair (7.5.13), leaf/stem/petiole hairiness and hair shape.
- **7.5.13 shape of corolla hair.** Prints `Shape of corolla hair`, states 1
  short and straight, 2 medium and straight, 3 long and bent, and `(See Fig.
  7)` (Fig. 7 p.31; heading p.39). No flower position or age, plant stage,
  corolla region or surface, magnification, length thresholds, definition of
  bent, sample size or replication is printed; declare them. Nominal [1,2,3];
  do not treat codes as length measurements or average them. Distinct from
  shape of calyx hair (7.5.11), leaf/stem/petiole hair shape and
  amount-scoring corolla hairiness (7.5.12).
- **7.5.15 interior corolla colour.** Prints states 1 white, 2 white with pink
  shading, 3 white with deep pink shading, 4 pink, 5 light violet, 6 dark
  violet, 7 purple, 8 red, 9 light maroon, 99 other (specify in descriptor 7.8
  Remarks) (p.40). No flower position or age, plant stage, interior region,
  lighting, colour chart or reference, colour or shading threshold, sample
  size or replication is printed; declare them. Nominal [1..9,99]; 99 is an
  other category, not a quantity; do not rank or average codes. State 9 is
  `light maroon` here whereas exterior corolla colour (7.5.14) prints state 9
  as `maroon`; do not interchange the two scales. Distinct from exterior
  corolla colour (7.5.14), lower lip colour (7.5.17), corolla interior
  pigmentation (7.5.16) and calyx tip colour (7.5.8).
- **7.5.16 corolla interior pigmentation.** Prints `Corolla interior
  pigmentation`, the source note `(Dark violet/purple/red flakes)`, and states
  0 absent, 1 pigmented throughout, 2 pigmentation along the lip region of
  corolla tube, 3 pigmentation in the supra foveolate region, 4 pigmentation
  in the infra foveolate region, 99 other (specify in descriptor 7.8 Remarks)
  (p.40). No flower position or age, plant stage, definition of the lip or
  supra/infra foveolate regions, lighting, colour reference, flake size or
  density threshold, sample size or replication is printed; declare them.
  Nominal [0,1,2,3,4,99]: states 1–4 are pattern or location categories, not an
  ordered severity scale; 0 is absent and 99 is other, not quantities; do not
  rank, average or interpolate codes. Descriptor 7.5.19 later defines foveola
  as a small V or W shaped depression in the interior middle of the corolla
  below the lower lip, but 7.5.16 itself prints no anatomical boundary for the
  lip or supra/infra foveolate regions; declare the anatomical reference used.
  Distinct from background exterior/interior corolla colour, lower lip colour
  and foveola presence (7.5.19).
- **7.5.17 lower lip colour.** Prints `Lower lip colour`, printed
  cross-reference `(4.2.3)`, and states 0 colourless, 1 coloured (p.40). The
  printed cross-reference is retained as printed only and not interpreted. No
  definition or boundary of the lower lip, flower position or age, plant
  stage, lighting, colour reference, coloured/colourless threshold, sample
  size or replication is printed; declare them. Nominal binary [0,1]; the codes
  are colour classes, not quantities; do not rank, average or treat as
  pigmentation intensity without a declared extension. Distinct from exterior
  and interior corolla colour, corolla interior pigmentation, calyx tip colour
  and leaf/petiole colours.
- **General timing and sampling.** No stage is printed for any of the ten 041
  descriptors, so none is asserted. The section 7 preamble says most
  observations are made at maximum vegetative growth stage (at 50% flowering)
  unless otherwise specified and quantitative descriptors record the mean of
  at least five measurements per accession; those defaults are disclosed in
  method assumptions, not stored as stage.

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
(PACK-EXPAND-037), 145–184 (PACK-EXPAND-038), 185–224 (PACK-EXPAND-039) and
225–264 (PACK-EXPAND-040) use `-2004-` tokens, `source_release: "2004"`,
accessed date `2026-12-24` and full PDF SHA-256 locators. All 264 remain
byte-unchanged. PACK-EXPAND-041 records 265–304 use `-2004-` tokens,
`source_release: "2004"`, accessed date `2026-12-24` and full PDF SHA-256
locators. Source `ipgri2004.json` remains byte-unchanged with its legacy
metadata retained.

Remaining manual descriptors not started here include 7.5.18 length of the
longest lip, 7.5.19 absence/presence of foveola, 7.5.20 anther filament
colour, 7.5.21 anther connective tip gland and 7.5.22 style length; section 7.6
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
