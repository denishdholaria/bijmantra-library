# PACK-EXPAND-022 crop expansion report — bambara groundnut evaluation descriptors

**Mission:** PACK-EXPAND-022 (add a bounded batch of unused vegetative
evaluation descriptors from the 2000 bambara groundnut manual).
**Starting commit (main):** `8e1ea742b502c4b3b84c6700ad95f2af7bdb1be2`.
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| bambara-groundnut | 16 trait slugs / 64 records | 10 traits / 40 records | 26 trait slugs / 104 records |

Every pre-existing record is byte-unchanged (64 record files, including all
embedded earlier lock entries); the 40 new records form
trait–method–scale–variable chains appended at ID/file suffixes 65–104. No
new source file was added; all new records cite existing source 01 (the 2000
*Descriptors for bambara groundnut (Vigna subterranea)*).
Programme totals on this commit: **45 packs, 3,398 records, 158 source files,
0 packs below 16 distinct trait slugs.**

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for bambara groundnut (Vigna subterranea)* |
| Publisher | IPGRI, IITA and BAMNET |
| Release | 2000 (revision of IBPGR/IITA/GTZ 1987) |
| Pack source | `sources/01-source.json` (existing; unchanged) |
| PDF SHA-256 | `711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9` |
| Retrieval | Local copy re-verified 2026-12-22 against the recorded SHA-256 (CGSPACE item `10568/72704`); match confirmed |
| Access | Full original read; evaluation descriptors on printed pp.32–33 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

## Additions

| Descriptor | Printed name | Trait slug | Scale / unit | Domain | Printed page |
| --- | --- | --- | --- | --- | --- |
| 8.1.1 | Peduncle length [mm] | `peduncle-length-2000` | continuous mean mm (min 0) | morphology | 32 |
| 8.1.2 | Number of flowers per peduncle | `flowers-per-peduncle-2000` | continuous mean count, flowers per peduncle (min 0) | morphology | 32 |
| 8.1.3 | Number of leaves | `number-of-leaves-2000` | continuous mean count, leaves per plant (min 0) | morphology | 32 |
| 8.1.4 | Terminal leaflet length [mm] | `terminal-leaflet-length-2000` | continuous mean mm (min 0) | morphology | 32 |
| 8.1.5 | Terminal leaflet width [mm] | `terminal-leaflet-width-2000` | continuous mean mm (min 0) | morphology | 32 |
| 8.1.6 | Petiole length [mm] | `petiole-length-2000` | continuous mean mm (min 0) | morphology | 32 |
| 8.1.10 | Internode length [mm] | `internode-length-2000` | continuous mean mm (min 0) | morphology | 33 |
| 8.1.11 | Number of nodes per stem | `nodes-per-stem-2000` | continuous mean count, nodes per stem (min 0) | morphology | 33 |
| 8.1.12 | Number of branches per stem | `branches-per-stem-2000` | continuous mean count, branches per stem (min 0) | morphology | 33 |
| 8.1.13 | Number of stems per plant | `stems-per-plant-2000` | continuous mean count, stems per plant (min 0) | morphology | 33 |

These ten are the remaining vegetative block of evaluation section 8.1 after
the pre-existing 8.1.7 plant spread, 8.1.8 plant height and 8.1.9 nodulation
capacity. The only other 8.1 descriptor, 8.1.14 days from planting to
maturity, was left for a later mission.

## Why count means are continuous

Descriptors 8.1.2, 8.1.3, 8.1.11, 8.1.12 and 8.1.13 instruct the recorder to
**average** counts across plants, stems or peduncles. An average can be
fractional (for example 3.5 flowers per peduncle), so these five records use
`scale_type: continuous` with count-derived units (`flowers per peduncle`,
`leaves per plant`, `nodes per stem`, `branches per stem`, `stems per plant`)
and a minimum of 0. They are not represented as integers; a study that wants
to record a rounded integer must declare its rounding rule and precision.

## Remaining descriptors and rationale

- **Characterization section 7** — 7.1.5 photoperiodic reaction type
  (short-day / day-neutral / long-day); 7.2.3 banner length; 7.2.4 dark
  pigmentation on wings and banner; the large 7.4.2.2 and 7.4.2.3 testa
  colour/pattern subgroups (12 and 19 states) were not in this batch.
- **Evaluation section 8.1** — 8.1.14 number of days from planting to
  maturity remains.
- **Evaluation section 8.2 (yield)** — remaining: pod length, pod width, shell
  thickness (source unit `[1/100 mm]`), shelling percentage (basis 12% seed
  moisture), number of seeds per pod, yield in g/m² (12% moisture), seed
  length and seed width. Existing records already cover pods per plant
  (8.2.5) and 100-seed weight (8.2.7).
- **Quality section 8.3** — protein, fat and carbohydrate content (`% DW`);
  the manual prints names only with no assay method or conversion factor.
- **Abiotic stress section 9** — 9.1 reaction to low temperature and 9.2
  reaction to drought, on a 1–9 susceptibility scale under artificial and/or
  natural conditions.
- **Biotic stress section 10** and sections 11–14 (biochemical/molecular
  markers, cytology, genes) remain for later design decisions.

## Scientific and rights caveats

- **Sampling designs are underspecified.** The manual prints exact plant,
  leaf, peduncle and stem counts for several descriptors but does not resolve
  the sampling unit in others. Each new method record lists the open
  questions for the study to declare:
  - 8.1.1/8.1.2: two peduncles on each of five healthy plants (10 peduncles
    total; confirmed by 8.1.2's wording "the 10 peduncles used in 8.1.1"),
    but no peduncle position, endpoints, instrument or rounding.
  - 8.1.3: average of 10 plants two weeks after first flowering, but no
    definition of which leaves are counted (all, fully expanded, green;
    leaves versus leaflets).
  - 8.1.4–8.1.6: "three leaves at the fourth node of five healthy plants"
    without clarifying whether three leaves were measured per plant
    (15 measurements) or another design; node direction, leaflet axis,
    petiole endpoints and instrument are unstated.
  - 8.1.10: fourth internode of the three longest stems of five healthy
    plants, without stating whether three longest stems were picked per plant
    or across the five, how stems are ranked, or whether the fourth internode
    is counted from the base or apex.
  - 8.1.11/8.1.12: at harvest, average over three stems of five healthy
    plants, without whether three stems per plant, stem selection criteria,
    node definition or branch definition (branch order, minimum length,
    reproductive/damaged branches).
  - 8.1.13: at harvest, average over five healthy plants, without defining a
    stem (main versus lateral, viable/reproductive) or exclusion of damaged
    stems or border plants.
- **No instrument, rounding or maximum printed.** All ten scales carry a
  minimum of 0 and no maximum; mm and count means are continuous and rounding
  must be declared.
- **Do not pool distinct traits.** Stems per plant (8.1.13), branches per stem
  (8.1.12) and nodes per stem (8.1.11) are separate variables; leaf/leaflet
  measures (8.1.4–8.1.6) are also distinct from whole-plant spread (8.1.7).
- **Legacy metadata disclosed.** Pre-existing records 01–16 carry
  `source_release: "2000"` and records 17–64 carry
  `source_release: "2000 (revision of IBPGR/IITA/GTZ 1987)"`; all keep the
  `-2000-` local-code token and were left byte-unchanged. New 022 records use
  `-2000-` and the revision release string from source 01.
- **Rights remain unverified.** `redistribution_allowed: false`; no PDF or
  table is committed.

## CO cross-references

Workbook lookups were name/trait/method/scale searches against the tracked
local `scientific-library/resources/CO_366.xlsx` (sha256
`94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe`) only; no
workbook text was copied and no mapping is accepted. Detail is in the pack's
`ONTOLOGY-CROSSWALK.md`. All ten descriptors had candidate variable matches:

| Descriptor | CO_366 candidate | Note |
| --- | --- | --- |
| 8.1.1 peduncle length | `CO_366:0000206` | candidate related; workbook method text says "banner length" despite peduncle trait/method names — resolve |
| 8.1.2 flowers per peduncle | `CO_366:0000180` | candidate related; generic workbook method lacks 10-peduncle sampling — confirm |
| 8.1.3 number of leaves | `CO_366:0000197` | candidate; method matches, leaf-counting unit undefined |
| 8.1.4 terminal leaflet length | `CO_366:0000224` | candidate; method matches, sampling/endpoints ambiguous |
| 8.1.5 terminal leaflet width | `CO_366:0000227` | candidate; width axis undefined |
| 8.1.6 petiole length | `CO_366:0000209` | candidate; petiole endpoints and sampling design open |
| 8.1.10 internode length | `CO_366:0000203` | candidate related; workbook growth-stage field says "Harvest" while method text says 10 weeks — resolve |
| 8.1.11 nodes per stem | `CO_366:0000231` | candidate; stem sampling design open |
| 8.1.12 branches per stem | `CO_366:0000154` | candidate; branch definition open |
| 8.1.13 stems per plant | `CO_366:0000243` | candidate; stem definition and distinctness from branches open |

## What was not done

- No field trial, physical measurement or independent re-measurement was
  performed; `experimental_verification` remains `none`.
- No CO mapping or equivalence was accepted; candidates remain human review
  questions.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted. Structural validation is not
  scientific or legal approval.
