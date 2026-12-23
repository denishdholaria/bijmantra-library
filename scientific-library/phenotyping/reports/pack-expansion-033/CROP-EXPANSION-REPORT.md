# PACK-EXPAND-033 crop expansion report — quinoa stem, branch, panicle and grain descriptors

**Mission:** PACK-EXPAND-033 (add 10 unused 2013 quinoa stem, branch, panicle
and grain characterization descriptors to the quinoa pack).
**Starting commit (main):** `2ede2488cc075756e8bd0b41d2f73d615e95a291`
(PLANT-003 source-integrity work).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| quinoa | 46 trait slugs / 184 records | 10 traits / 40 records | 56 trait slugs / 224 records |

Every pre-existing record is byte-unchanged (184 record files, including all
embedded earlier lock entries); the 40 new records form
trait–method–scale–variable chains appended at ID/file suffixes 185–224. No
new source file was added; all new records cite existing source 01 (the 2013
*Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives*),
which is byte-unchanged. Programme totals on this commit: **45 packs, 3,866
records, 158 source files, 0 packs below 16 distinct trait slugs.**

The quinoa pack now includes 56 source-specific trait slugs across eight
domains; remaining manual descriptors (for example 7.9.12 episperm colour,
8.12 harvest index and 8.14/8.14.1 protein composition) were not started and
remain available for future bounded missions.

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives* |
| Citation | Bioversity International/FAO/PROINPA/INIAF/IFAD, 2013 |
| Pack source | `sources/01-source.json` (existing; byte-unchanged; legacy release string retained) |
| PDF SHA-256 | `ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d` |
| Retrieval | Local full-manual PDF re-verified on 2026-12-23 against the SHA-256 recorded in source 01 (CGSPACE item 10568/69165) |
| Access | Characterization descriptors on printed pp.30–35 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

## Additions (2013 stem, branch, panicle and grain characterization descriptors, printed pp.30–35)

Seven scales are nominal and three are continuous (plant lodging percentage,
grain thickness and grain hectolitre weight). Printed stages and scopes are
preserved; no stage is invented where the source prints none. Descriptor 7.8.7
is the only asterisked minimum descriptor in this set. Sub-descriptor 7.5.7.1
(Phenological phase) is a required qualifier with no printed states and is
declared in method metadata rather than modeled as a separate state scale.

| Descriptor | Trait slug | Stage / scope | Scale (states) | Domain | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.5.6 Striae colour | `striae-colour-2013` | full flowering; striae in the middle part of the mid third (section 7.5 Stem context) | nominal 1 green, 2 yellow, 3 red, 4 purple, 99 other | morphology | 30 |
| 7.5.7 Plant lodging [%] | `plant-lodging-percent-2013` | no stage printed; accession stand (whole plants, lodging); lodged/total accession plant ratio; 7.5.7.1 phenological phase qualifier | continuous % (definitional bounds minimum 0, maximum 100; no printed thresholds) | harvestability | 30 |
| 7.6.3 Position of primary branches | `position-of-primary-branches-2013` | no stage printed; primary branches | nominal 1 oblique from main stem, 2 slightly curved from the base | morphology | 30 |
| 7.8.7 Panicle density | `panicle-density-2013` | no stage printed; panicle | nominal 1 lax, 2 intermediate, 3 compact (minimum descriptor) | morphology | 33 |
| 7.9.2 Perigonium appearance | `perigonium-appearance-2013` | physiological maturity; perigonium (around grain) | nominal 1 semi-opened, 2 closed (completely covers the grain) | morphology, seed | 34 |
| 7.9.3 Perigonium colour | `perigonium-colour-2013` | no stage printed; perigonium (around grain) | nominal 1–15 + 99 other (elaborate in 7.10 Remarks) | quality, seed | 34 |
| 7.9.5 Grain thickness [mm] | `grain-thickness-2013` | no stage printed; grain (perigonium excluded); average of 20 grains | continuous mm (minimum 0; no printed maximum or thresholds) | morphology, seed | 34 |
| 7.9.7 Grain hectolitre weight [g/cm³] | `grain-hectolitre-weight-2013` | no stage printed; grain (known volume); grain weight in a known volume | continuous g/cm³ (minimum 0; no printed maximum or thresholds) | quality, seed | 35 |
| 7.9.9 Pericarp aspect | `pericarp-aspect-2013` | no stage printed; grain pericarp | nominal 1 ashen, 2 sucrose (literal printed labels; no definitions printed) | quality, seed | 35 |
| 7.9.11 Episperm appearance | `episperm-appearance-2013` | no stage printed; grain episperm | nominal 1 vitreous (translucent hyaline), 2 opaque | quality, seed | 35 |

## Scientific caveats preserved

- **7.5.6 striae colour.** Observed in the middle part of the mid third at
  full flowering. Nominal states are 1 green, 2 yellow, 3 red, 4 purple and 99
  other (elaborate in descriptor 7.9, Remarks). The manual prints collector
  remarks as 7.10 and has no 7.9 Remarks subsection; the printed
  cross-reference is preserved and the discrepancy is disclosed. No sample
  size, magnification, lighting, colour chart or exact portion of the mid
  third is printed; declare them. Distinct from presence of striae (7.5.5) and
  main stem colour (7.5.3).
- **7.5.7 plant lodging [%] and 7.5.7.1 phenological phase.** Recorded as the
  ratio between the number of lodged plants and the total number of plants of
  the accession, expressed in %. Bounds minimum 0 and maximum 100 are
  definitional percentage bounds, not source-printed thresholds; the source
  prints no lodged definition, sample size, assessment method or timing.
  Sub-descriptor 7.5.7.1 instructs to indicate the phenological phase when
  lodging occurred but prints no states or vocabulary; it is a required
  qualifier recorded in method/study metadata and not modeled as a separate
  state scale. Do not substitute ordinal lodging susceptibility scales or
  lodging scores for this percentage ratio.
- **7.6.3 position of primary branches.** States are 1 oblique from main stem
  and 2 slightly curved from the base. No observation stage, sample size,
  branch definition, angle/curvature threshold or measurement method is
  printed; declare them and do not import physiological maturity from
  descriptor 7.6.2. States are nominal orientation categories, not an ordered
  severity scale or angle measurement.
- **7.8.7 panicle density.** Asterisked minimum descriptor. States are 1 lax,
  2 intermediate and 3 compact. The source prints no observation stage,
  sample size, panicle part, density definition or measurement protocol;
  declare them and do not infer physiological maturity from adjacent panicle
  length/width descriptors (7.8.5–7.8.6). Nominal three-class categories, not
  a continuous compactness measurement.
- **7.9.2 perigonium appearance.** Recorded at physiological maturity; states
  are 1 semi-opened and 2 closed (completely covers the grain). The
  parenthetical belongs to state 2 as printed. No sample size, scoring unit
  (grain/panicle/plant), lighting, magnification or handling is printed;
  declare them. Distinct from perigonium colour (7.9.3), dehiscence degree
  (7.9.1), grain width (7.9.4) and grain thickness (7.9.5, which excludes the
  perigonium).
- **7.9.3 perigonium colour.** Prints states 1–15 (green, white, cream,
  yellow, golden yellow, pink, red, orange, light coffee, coffee, dark coffee,
  reddish coffee, purple, grey, black) plus 99 other elaborated in descriptor
  7.10 Remarks. No observation stage, sample size, perigonium part, lighting
  or colour chart is printed; declare them and do not import physiological
  maturity from adjacent descriptors 7.9.2/7.9.4. Keep the coffee shade series
  as printed nominal categories; do not treat them as an ordered scale or
  average codes as linear values. Keep grain layers distinct: perigonium
  colour (7.9.3), pericarp colour (7.9.10) and episperm colour (7.9.12).
- **7.9.5 grain thickness [mm].** Average of 20 grains, excluding the
  perigonium. Printed in millimetres with no observation stage, measuring
  device, grain orientation/axis defining thickness versus width,
  hydration/moisture condition or rounding; declare them. Minimum 0 is a
  definitional lower bound for a dimension, not a printed threshold. Distinct
  from grain width (7.9.4, also average of 20 grains excluding perigonium),
  1000-grain weight (7.9.6) and grain shape (7.9.13); do not substitute
  thickness for width or compute volume without a declared geometry.
- **7.9.7 grain hectolitre weight [g/cm³].** Source wording is only "Grain
  weight in a known volume" with heading unit [g/cm³]. No observation stage,
  sample size, volume/device, filling or tapping protocol, moisture basis,
  impurity/perigonium handling or rounding is printed; declare them. Minimum 0
  is a definitional lower bound for density, not a printed threshold. Preserve
  the printed title and unit g/cm³; do not silently convert to kg/hL or
  another test-weight unit without a declared conversion. Distinct from
  1000-grain weight (7.9.6), grain width (7.9.4), grain thickness (7.9.5) and
  seed yield per plant (7.9.8).
- **7.9.9 pericarp aspect.** Prints exactly states 1 Ashen and 2 Sucrose with
  no definitions, observation stage, sample size, lighting, magnification or
  handling. State 2's label "Sucrose" is ambiguous and retained verbatim; it
  must not be interpreted as a sucrose-content measurement or replaced without
  explicit adjudication. Nominal categories, not an ordered severity scale;
  state definitions beyond the labels are not printed and must be declared.
  Distinct from pericarp colour (7.9.10), episperm appearance (7.9.11),
  episperm colour (7.9.12) and grain shape (7.9.13).
- **7.9.11 episperm appearance.** Prints only states 1 vitreous (translucent
  hyaline) and 2 opaque. No observation stage, sample size, lighting,
  magnification, grain preparation or definitions beyond the printed state
  labels; declare them. The parenthetical "translucent hyaline" belongs to
  state 1 as printed; do not recode it as a transparency measurement. Nominal
  categories, not an ordered severity scale. Keep grain layers distinct from
  episperm colour (7.9.12), pericarp colour (7.9.10), pericarp aspect (7.9.9)
  and grain shape (7.9.13).

## CO_367 candidate lookups (unapproved)

The tracked local workbook `scientific-library/resources/CO_367.xlsx` (sha256
`a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`; 41 data
rows) was inspected on 2026-12-23 by variable/trait/method/scale names,
descriptions, categories and growth stages. No mapping or equivalence was
accepted; details are appended to `ONTOLOGY-CROSSWALK.md`.

- **7.5.7 candidate only:** `CO_367:0000025` (`StmLodg_E_1to9`, trait
  `CO_367:0000026` Stem lodging incidence, method `CO_367:0000027` Stem
  lodging incidence estimation, scale `CO_367:0000028` Stem lodging incidence
  1-3-5-7-9 Ordinal with percentage-bin categories, stage Maturity (~ BBCH
  89)). Conflicts needing human review: source is a continuous lodged/total
  ratio with no printed stage/states/definition; CO is ordinal bins at
  maturity with a different definition. 7.5.7.1's phase qualifier has no CO
  equivalent printed.
- **7.8.7 candidate only:** `CO_367:0000063` (`PcleDen_E_1to7`, trait
  `CO_367:0000064` Panicle density, method `CO_367:0000065` Panicle density
  estimation, scale `CO_367:0000066` Panicle density 1-3-5-7 Ordinal, stage
  Maturity (~ BBCH 89)). Conflicts needing human review: source has three
  nominal states and no stage; CO has four ordinal codes at maturity.
- **7.9.7 candidate only:** `CO_367:0000129` (`SdHlW_M_g`, trait
  `CO_367:0000130` Seed hectoliter weight, method `CO_367:0000131` Seed
  hectoliter weight measurement, scale `CO_367:0000109` g Numerical, stage
  Maturity (~ BBCH 99)). Conflicts needing human review: CO scale/unit is g
  and stage is maturity (~ BBCH 99), while source prints [g/cm³] from grain
  weight in a known volume and no stage; confirm quantity/volume, moisture,
  sample and stage before any verdict and do not silently convert units.
- **No direct candidate found for** 7.5.6, 7.6.3, 7.9.2, 7.9.3, 7.9.5, 7.9.9
  or 7.9.11. Related non-matches recorded: `CO_367:0000079` Stem striae is
  presence 0/1 not striae colour; `CO_367:0000009` Plant branchiness and
  `CO_367:0000013` Plant growth habit are not primary-branch position;
  `CO_367:0000075` Stem color is a different organ; `CO_367:0000132` and
  `CO_367:0000135` are seed average area/perimeter (image analysis), not
  grain thickness. Other seed RGB image colour variables are not categorical
  perigonium/episperm colour or pericarp aspect. These are recorded as
  none-found in the crosswalk, not invented mappings.

## Legacy metadata disclosed

Records 01–16 (initial pack) use legacy `-2010-` local-code tokens and
`source_release: "2010"`; records 17–64 (PACK-EXPAND-003) use legacy `-2010-`
tokens and `source_release: "IPGRI quinoa descriptors book (descriptor
numbering as printed)"`; records 65–104 (PACK-EXPAND-021), 105–144
(PACK-EXPAND-031) and 145–184 (PACK-EXPAND-032) use `-2013-` tokens and
`source_release: "2013"`. All 184 remain byte-unchanged. PACK-EXPAND-033
records 185–224 use `-2013-` tokens, `source_release: "2013"`, accessed date
`2026-12-23` and full PDF SHA-256 locators. Source 01 remains byte-unchanged
with its legacy release metadata retained.

## Rights and status

All new records are candidate-only (`status: candidate`,
`evidence_class: verified-primary`, `experimental_verification: none`) with no
reviewer field or approval flag. Source licence status remains `unverified`
and redistribution is not allowed. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
