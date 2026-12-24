# PACK-EXPAND-036 crop expansion report — bambara groundnut characterization, quality, stress and ploidy descriptors

**Mission:** PACK-EXPAND-036 (add ten unused 2000 descriptors from the
bambara groundnut manual to the bambara groundnut pack).
**Starting commit (main):** `25ca3dddb8477b391168d678a87f65a6a53f1497`
(PACK-EXPAND-035).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| bambara-groundnut | 36 trait slugs / 144 records | 10 traits / 40 records | 46 trait slugs / 184 records |

Every pre-existing record is byte-unchanged (144 record files, including all
embedded earlier lock entries); the 40 new records form ten
trait–method–scale–variable chains appended at ID/file suffixes 145–184. No
new source file was added; all new records cite existing source 01 (the 2000
*Descriptors for bambara groundnut (Vigna subterranea)*), which is
byte-unchanged. Programme totals on this commit: **45 packs, 3,954 records,
158 source files, 0 packs below 16 distinct trait slugs.**

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for bambara groundnut (Vigna subterranea)* |
| Citation | IPGRI/IITA/BAMNET, 2000 (revision of IBPGR/IITA/GTZ 1987) |
| Pack source | `sources/01-source.json` (existing; byte-unchanged; legacy metadata retained) |
| PDF SHA-256 | `711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9` |
| Retrieval | Local full-manual PDF re-verified on 2026-12-24 against the SHA-256 recorded in source 01 (CGSPACE item 10568/72704) |
| Access | Characterization descriptors 7.1.5, 7.2.3, 7.2.4 on printed p.27; 7.4.2.2 on printed p.29; 7.4.2.3 on printed p.30; evaluation descriptors 8.3.2, 8.3.3, 9.1, 9.2 on printed p.34; cytological descriptor 13.2 on printed p.37 (local PDF pages 35, 37–38, 42, 45) |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and printed-page locators are recorded. No
PDF, table, figure or long quotation is committed.

## Additions (2000 descriptors, printed pp.27, 29–30, 34, 37)

Scales preserve printed states and units. Nominal scales preserve the printed
state lists; continuous and integer scales have explicit lower bounds and no
invented maximum; the stress scales use the printed section 9 susceptibility
states.

| Descriptor | Trait slug | Printed stage / scope | Scale / unit | Domain(s) | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.1.5 Photoperiodic reaction type | `photoperiodic-reaction-type-2000` | no stage printed; whole plant (photoperiodic reaction) | nominal [1, 2, 3] | physiology | 27 |
| 7.2.3 Banner length [mm] | `banner-length-2000` | no explicit stage printed; flower (banner) | continuous mm, minimum 0, no maximum | morphology | 27 |
| 7.2.4 Dark pigmentation on wings and banner | `dark-pigmentation-wings-banner-2000` | no stage printed; flower (wings and banner) | nominal [0, 1] | morphology | 27 |
| 7.4.2.2 Testa with pure colour with an eye pattern around hilum | `seed-testa-pure-colour-eye-pattern-2000` | no timing printed for this subgroup; seed | nominal [1–12, 99] | seed, quality | 29 |
| 7.4.2.3 Testa with mixed colour, with or without eye pattern around hilum | `seed-testa-mixed-colour-2000` | within two months after harvest (see caveat); seed | nominal [1–19, 99] | seed, quality | 30 |
| 8.3.2 Fat content [% DW] | `fat-content-2000` | no stage printed; seed | continuous `% DW`, minimum 0, no maximum | quality, seed | 34 |
| 8.3.3 Carbohydrate content [% DW] | `carbohydrate-content-2000` | no stage printed; seed | continuous `% DW`, minimum 0, no maximum | quality, seed | 34 |
| 9.1 Reaction to low temperature | `reaction-to-low-temperature-2000` | no stage printed; whole plant | ordinal [1, 3, 5, 7, 9] | abiotic-stress | 34 |
| 9.2 Reaction to drought | `reaction-to-drought-2000` | no stage printed; whole plant | ordinal [1, 3, 5, 7, 9] | abiotic-stress | 34 |
| 13.2 Ploidy level | `ploidy-level-2000` | no stage printed; chromosomes (ploidy) | integer x (ploidy level), minimum 1, no maximum | morphology | 37 |

## Scientific caveats preserved

- **7.1.5 photoperiodic reaction type.** Prints only the heading and the three
  states: 1 short-day, 2 day-neutral, 3 long-day. No daylength values,
  treatment duration, light quality, temperature, plant stage, sample size,
  replication, scoring event or classification rule is printed; declare them.
  Nominal [1,2,3] scale; do not average codes as a linear response, and no
  'other' code is printed. Distinct from days from sowing to first flowering
  (7.2.1) and to 50% flowering (7.2.2); a flowering-time record alone does not
  establish photoperiodic reaction type without a declared photoperiod
  experiment.
- **7.2.3 banner length.** Prints only `Banner length [mm]` and
  `Average length of two flowers of five plants`. No explicit observation
  stage, whether two flowers are taken per plant (ten total) or pooled across
  five plants, banner endpoints or included parts, flower age/opening stage,
  instrument, hydration or moisture condition, selection rule or rounding is
  printed; declare them. Continuous mm with definitional lower bound 0 and no
  printed maximum; distinct from peduncle, leaflet, pod and seed dimensions.
- **7.2.4 dark pigmentation on wings and banner.** Prints only the heading and
  0 absent / 1 present. No plant stage or timing, flower age, lighting, colour
  reference, threshold for 'dark', whether either or both wings and banner
  must be pigmented, sample size, replication or observer rule is printed;
  declare them. Nominal binary [0,1] scale; do not extend to other organs or
  the testa colour/pattern subgroups.
- **7.4.2.2 testa with pure colour with an eye pattern around hilum.** Prints
  the subgroup heading, the 12 states plus 99 other, and states that background
  colour follows 7.4.2.1 and eye pattern follows Fig. 5. Unlike 7.4.2.1 and
  7.4.2.3, this subgroup prints no 'Recorded within ...' timing line. It prints
  no Munsell codes for combined states, sample size, seed age or moisture
  condition, illumination, colour chart, observer replication or boundary
  rules; declare them. Nominal 12-state scale plus 99 other; states jointly
  encode background colour and eye pattern, so do not rank or average codes or
  split/merge with the other testa subgroups without a declared crosswalk.
- **7.4.2.3 testa with mixed colour, with or without eye pattern around
  hilum.** Prints the subgroup heading, 19 states plus 99 other, and states
  that the group combines testa background colour (as in 7.4.2.1), eye pattern
  (Fig. 5) and testa pattern (Fig. 6); the source line says `Recorded within
  two months` without explicitly adding 'after harvest'. No Munsell codes for
  mixed states, definition of the two-month start point, sample size, seed
  condition, illumination, colour chart, replication or boundary rules among
  dotted/mottled/marbled/rhomboid/striped/Holstein patterns are printed;
  declare them. The stored stage follows the sibling 7.4.2.1 convention
  (`within two months after harvest`) and the caveat discloses the source
  wording and requires the actual start point to be declared. Nominal 19-state
  scale plus 99 other; do not rank or average codes, and do not split or merge
  with 7.4.2.1 or 7.4.2.2 without a declared crosswalk.
- **8.3.2/8.3.3 fat and carbohydrate content.** Each prints only its heading
  (`Fat content [% DW]`, `Carbohydrate content [% DW]`). No analytical method,
  solvent or extraction procedure, hydrolysis or by-difference basis,
  monosaccharide/available-carbohydrate definition, sample preparation or
  size, replication, dry-weight determination or observation stage is printed;
  declare them. Literal unit `% DW` is preserved with continuous minimum 0 and
  no printed maximum; do not silently substitute fresh-weight `%`, g/100g or
  another basis.
- **9.1/9.2 reaction to low temperature and drought.** Print only the two
  headings; section 9 states that scoring is under artificial and/or natural
  conditions, which should be clearly specified, and prints the susceptibility
  scale from 1 to 9 with states 1 very low or no visible sign of
  susceptibility, 3 low, 5 intermediate, 7 high, 9 very high. No stress
  temperature/intensity, duration, soil moisture or irrigation/water regime,
  plant stage, symptom or plant part, sample size, replication, recovery
  period or scoring timing is printed; declare them. Ordinal scale with
  allowed printed states [1,3,5,7,9]; lower score means lower susceptibility
  (greater tolerance) and 9 means very high susceptibility; do not invert,
  average or treat codes as interval measurements without a declared
  transformation. Do not pool artificial and natural assessments or different
  stress intensities, stages or recovery times without a declared design.
- **13.2 ploidy level.** Prints only the heading and the examples `(2x, 3x, 4x,
  etc.)`. No cytological or molecular assay, tissue, cell stage, number of
  cells counted, reference basic chromosome number, observer replication or
  numeric bounds are printed; declare them. Represented as a positive integer
  multiple of x (minimum 1, no stored maximum because the source gives open
  examples 'etc.' rather than a closed state list); if labels such as 2x are
  recorded, declare their mapping to the stored integer and unit x. Distinct
  from chromosome number (13.1), meiosis chromosome associations (13.3,
  average of 50 microspore mother cells observed during metaphase 1) and genes
  (section 14); do not store 2n counts or a closed diploid/tetraploid list as
  ploidy level without a declared conversion.

## CO_366 candidate lookups (unapproved)

The tracked local workbook `scientific-library/resources/CO_366.xlsx` (sha256
`94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe`; 163 data
rows) was inspected on 2026-12-24 by variable/trait/method/scale names and
descriptions. No mapping or equivalence was accepted; details are appended to
`ONTOLOGY-CROSSWALK.md`.

- **7.1.5 — candidate only.** `CO_366:0000304` PhotoReacTpe_E_1to3 (trait
  `CO_366:0000301` Photoperiodic reaction type, Physiological; method
  `CO_366:0000302`; scale `CO_366:0000303` 1 to 3 Nominal with Short day, Day
  neutral, Long day). States/class align, but the method says only "Estimation
  of reaction with three different scales" and gives no photoperiod treatment
  or protocol; confirm method and trial conditions before any equivalence.
- **7.2.3 — candidate related.** `CO_366:0000200` BLng_M_mm (trait
  `CO_366:0000198`; method `CO_366:0000199` mentions measuring banner length
  and usually averaging two flowers of five plants; scale `CO_366:0000016` mm
  numerical). Workbook Growth stage is Flowering and wording is "Usually
  recorded"; no endpoints/instrument; resolve stage and measurement protocol.
- **7.2.4 — no direct candidate.** No CO_366 row found by wing/dark-
  pigmentation search. `CO_366:0000278` OpenflwCol_E_col (Open flower colour,
  text scale, visual plot classification) is a different entity/scale and is
  not a match.
- **7.4.2.2 — candidate related.** `CO_366:0000254` EyePat_E_1to12 (Eye
  pattern; method `CO_366:0000252` uses an IITA diagram; scale
  `CO_366:0000253` 1 to 12 Nominal) has only Categories 1–10 populated and no
  99 visible, and treats eye pattern separately from background colour.
  `CO_366:0000262` GColSdTta_E (ground colour of seed testa; text scale;
  method observes seeds less than three months old), `CO_366:0000266`
  PigArEye_E (pigmentation around eye; ordinal scale with no categories
  supplied) and `CO_366:0000308` SdCol_E_1to9 (Seed colour; Harvest stage;
  three-subgroup method note but scale only 1–9 with no categories) are
  component/collapsed variables, not direct matches.
- **7.4.2.3 — candidate related.** `CO_366:0000297` TestPat_E_1to19 (Testa
  pattern; visual method `CO_366:0000296`; scale `CO_366:0000017` 1 to 19
  Nominal) has only Categories 1–10 populated, no within-two-month timing and
  is testa-pattern-oriented whereas the descriptor combines background colour,
  eye pattern and testa pattern. `CO_366:0000254` and `CO_366:0000308` are
  component/collapsed variables; resolve state coverage, timing and subgroup
  boundaries before any equivalence.
- **8.3.2 — candidate related.** `CO_366:0000024` SdFat_M_pct (Seed fat
  content; scale `CO_366:0000009` `%` numerical; method `CO_366:0000023` only
  "Standard chemical method for seed fat content method"; Growth stage
  Post-Harvest) uses `%` rather than literal `% DW` and lacks solvent,
  dry-weight basis and sample protocol.
- **8.3.3 — candidate related with conflict.** `CO_366:0000312` SdCarb_Cp_pct
  (Seed carbohydrate content; scale `CO_366:0000311` pct numerical; method
  `CO_366:0000310` class Computation but description "Standard chemical method
  for carbohydrate content method", an internal conflict; unit `pct` vs
  literal `% DW`; no stage). `CO_366:0000451` AvaCarb_M_g/100g is available
  carbohydrate concentration on g/100g (dry-weight formula), a different
  analyte/unit, not a match.
- **9.1 — candidate related.** `CO_366:0000316` LTemp_E_Reac (Reaction to low
  temperature; method `CO_366:0000314` matches the artificial and/or natural
  condition wording; scale `CO_366:0000315` unnamed Nominal with no state
  list), whereas the manual prints an ordinal susceptibility scale with states
  1,3,5,7,9; resolve scale/symptom definitions.
- **9.2 — candidates related only.** `CO_366:0000320` Drght_E_Reac (Reaction
  to drought; method `CO_366:0000318` matches condition wording; scale
  `CO_366:0000319` unnamed Numerical with no states). `CO_366:0000069`
  DroSus_E_1to9 (Drought susceptibility; scale `CO_366:0000010` 1–9
  Susceptibility Ordinal with all nine categories; method `CO_366:0000068`
  observes growth under droughted condition) expands to nine categories and
  uses a droughted-condition method, differing from the manual's five printed
  states and artificial-and/or-natural specification; resolve mapping/protocol.
- **13.2 — no candidate found.** No chromosome-number or ploidy variable was
  found in the CO_366 workbook by entity/name search; no candidate asserted.
  Do not substitute another crop's ploidy variable or chromosome count without
  human review.

## Legacy metadata disclosed

Records 01–16 (initial pack) use legacy `-2000-` tokens, `source_release:
"2000"` and short locators without a PDF SHA; records 17–64 (PACK-EXPAND-001)
use `-2000-` tokens, `source_release: "2000 (revision of IBPGR/IITA/GTZ
1987)"` and truncated PDF SHA locators; records 65–104 (PACK-EXPAND-022) use
that same release, full PDF SHA-256 locators and accessed date `2026-12-22`;
records 105–144 (PACK-EXPAND-035) use `-2000-` tokens, that same release,
accessed date `2026-12-24` and full PDF SHA-256 locators. All 144 remain
byte-unchanged. PACK-EXPAND-036 records 145–184 use `-2000-` tokens, that same
release, accessed date `2026-12-24` and full PDF SHA-256 locators. Source 01
remains byte-unchanged with its legacy metadata retained.

Remaining manual descriptors not started here include 13.1 chromosome number,
13.3 meiosis chromosome associations, 13.4 other cytological characters,
section 14 identified genes, section 10 biotic stress susceptibility, passport
/ management / site sections, and biochemical and molecular marker sections.
They remain available for future missions and human adjudication.

## Rights and status

All new records are candidate-only (`status: candidate`,
`evidence_class: verified-primary`, `experimental_verification: none`) with no
reviewer field or approval flag. Source licence status remains `unverified`
and redistribution is not allowed. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
