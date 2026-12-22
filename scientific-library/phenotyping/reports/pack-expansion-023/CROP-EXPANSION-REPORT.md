# PACK-EXPAND-023 crop expansion report — sesame evaluation and seed-quality descriptors

**Mission:** PACK-EXPAND-023 (add a bounded batch of unused evaluation and
seed-quality descriptors from the 2004 sesame manual).
**Starting commit (main):** `a96667f3c47db78907072ccf18fedbbfec82ace2` (PACK-EXPAND-022).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sesame | 16 trait slugs / 64 records | 10 traits / 40 records | 26 trait slugs / 104 records |

Every pre-existing record is byte-unchanged (64 record files, including every
earlier lock hash); the 40 new records form trait–method–scale–variable chains
appended at ID/file suffixes 65–104. No new source file was added and the
source metadata file is byte-unchanged; all new records cite existing source 01
(*Descriptors for sesame (Sesamum spp.)*, IPGRI, 2004).
Programme totals on this commit: **45 packs, 3,438 records, 158 source files,
0 packs below 16 distinct trait slugs.**

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for sesame (Sesamum spp.)* |
| Publisher | International Board for Plant Genetic Resources (IPGRI) |
| Release | 2004 |
| Pack source | `sources/ipgri2004.json` (existing; byte-unchanged) |
| URL | `https://hdl.handle.net/10568/72609` |
| PDF SHA-256 | `b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9` |
| Retrieval | Local 76-page copy re-verified 2026-12-22 against the recorded SHA-256 (CGSPACE item `10568/72609`); match confirmed |
| Access | Full original read; evaluation section 8.1–8.3 on printed pp.46–47 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

## Additions

| Descriptor | Printed name | Trait slug | Domains | Scale / unit | Printed page |
| --- | --- | --- | --- | --- | --- |
| 8.1.1 | Days to emergence [d] | `days-to-emergence-2004` | phenology | continuous days (min 0) | 46 |
| 8.1.3 | Stem height from base to first branch [cm] | `stem-height-to-first-branch-2004` | morphology | continuous cm (min 0) | 46 |
| 8.1.4 | Distance from base of lowest branch to first capsule [cm] | `lowest-branch-to-first-capsule-2004` | morphology, reproductive | continuous cm (min 0) | 46 |
| 8.1.5 | Lodging susceptibility [%] | `lodging-susceptibility-2004` | morphology, harvestability | ordinal `[0, 3, 5, 7]` | 46 |
| 8.1.6 | Biomass yield per plant [g] | `biomass-yield-per-plant-2004` | yield-components, biomass | continuous g (min 0) | 46 |
| 8.1.7 | Seed yield per plant [g] | `seed-yield-per-plant-2004` | yield-components | continuous g (min 0) | 46 |
| 8.1.8 | Harvest index [%] | `harvest-index-2004` | yield-components | continuous % (min 0) | 46 |
| 8.2.1 | Seed crude protein content [g/100g DW] | `seed-crude-protein-content-2004` | quality, seed | continuous g/100g DW (min 0) | 46 |
| 8.2.3 | Oil content [% DW] | `seed-oil-content-2004` | quality, seed | continuous % DW (min 0) | 47 |
| 8.3.1 | Dry matter content [g/100g DW] | `seed-dry-matter-content-2004` | quality, seed | continuous g/100g DW (min 0) | 47 |

These ten are the remaining agronomic evaluation descriptors 8.1.1 and
8.1.3–8.1.8 (8.1.2 days to physiological maturity was already present as
Mission 030 record 13–16 and was not duplicated), plus three seed-quality
descriptors: 8.2.1, 8.2.3 and 8.3.1. Section 8.2.1 appears at the foot of
printed p.46; 8.2.2 starts on printed p.47, which carries 8.2.3 and 8.3.1.

## Lodging susceptibility is ordinal, not a continuous percentage

Descriptor 8.1.5 is headed `Lodging susceptibility [%]` and its method line
mentions the percentage of plants lodged, but the source prints only four coded
states: 0 none (all plants standing), 3 low, 5 medium and 7 high. No percentage
cut-offs, denominator, intermediate codes or measurement rule are printed.
The record therefore uses `scale_type: ordinal`, `allowed_values: [0, 3, 5, 7]`
with explicit value meanings, no unit and no invented continuous percentage.

## Remaining descriptors and rationale

- **Characterization section 7:** the existing 16 traits cover selected growth
  and morphology descriptors (7.2.1, 7.2.2, 7.3.1, 7.4.x leaf/branch traits,
  7.5.2, 7.5.3, 7.6.4, 7.6.10–7.6.13, 7.7.1–7.7.3); remaining seedling
  descriptors 7.1.x, other leaf/capsule/inflorescence states, seed shape
  7.7.3, seed coat percentage 7.7.4 and 1000-seed weight 7.7.5 were not in
  this batch.
- **Evaluation section 8.2–8.3:** amino acid composition (8.2.2), oil
  composition (8.2.4), oil stability (8.2.5), micronutrients content (8.3.2)
  and anti-nutritional factors (8.3.3) remain. The source gives little method
  text for these and will need careful caveats.
- **Abiotic stress section 9:** 9.1–9.8 reaction to low/high temperature,
  drought, high soil moisture, salinity, high soil acidity, sunscald and
  constant winds on the 1–9 susceptibility scale.
- **Biotic stress section 10:** insect, fungal, bacterial, nematode and viral
  susceptibilities on the 1–9 scale with growth stage appended.

## Scientific and rights caveats

- **Sampling protocols are underspecified.** Each method record lists the
  declarations required:
  - 8.1.1: day-zero event (planting or first irrigation), emerged-seedling
    criterion, row/plant denominator for the 50% threshold, observation
    interval and census versus subsample rule.
  - 8.1.3: observation stage is not printed (the general 50% flowering note is
    under characterization section 7); also undefined are `base`, first branch,
    random selection, plot frame, border exclusion and instrument.
  - 8.1.4: observation stage, branch base, how the lowest branch is chosen,
    which capsule is `first`, selection/frame, borders and instrument.
  - 8.1.5: lodged-plant definition, scoring frequency, date/stage, sampling
    frame, border handling and the unprinted percentage cut-offs.
  - 8.1.6: biomass definition (plant parts, above-ground versus roots, fresh
    versus dry), moisture basis, physiological-maturity criterion, whether
    seed/capsules remain included and weighing instrument.
  - 8.1.7: observation stage, fresh/dry basis, moisture basis, seed cleaning,
    selection/frame, borders and weighing precision.
  - 8.1.8: plant number, row selection, pooling unit, definitions of grain and
    biological yield, fresh/dry basis, moisture basis and whether both yields
    are from the same plants.
- **Quality methods are unprinted.** 8.2.1 protein, 8.2.3 oil and 8.3.1 dry
  matter print only the trait name and unit. 8.2.3 additionally requires the
  recorder to briefly indicate the estimation method and references, but
  prescribes none. Units are recorded verbatim (`g/100g DW`, `% DW`,
  `g/100g DW`); 8.3.1's `dry matter content [g/100g DW]` basis is ambiguous
  and must not be reconciled by assumption. Do not impute an assay, conversion
  factor, extraction method or moisture formula from another crop.
- **No invented bounds.** The nine continuous scales store a minimum of 0 and
  no maximum because the source prints no maxima; rounding/precision must be
  declared. Averaged plant yields and percentages are continuous.
- **Distinct traits.** Keep stem height to first branch (8.1.3) distinct from
  branch-to-first-capsule distance (8.1.4), plant height at flower initiation
  (7.3.1), biomass yield (8.1.6), seed yield (8.1.7) and harvest index
  (8.1.8); keep lodging susceptibility (8.1.5) distinct from capsule
  dehiscence and mechanical seed loss.
- **Legacy metadata disclosed.** Records 01–16 (Mission 030) use short
  descriptor locators without a PDF SHA-256; records 17–64 (PACK-EXPAND-007)
  include the full PDF SHA-256 and locators. All 64 are byte-unchanged. New
  023 records carry full SHA-256 locators, `source_release: "2004"` and
  `-2004-` local-code tokens. Source 01 itself was left byte-unchanged.
- **Rights remain unverified.** `redistribution_allowed: false`; no PDF, table
  or figure is committed.

## CO cross-references

The tracked workbook registry (`scientific-library/phenotyping/external-sources/crop-ontology-workbooks/WORKBOOK-REGISTRY.json`)
contains no sesame workbook (its entries include CO_360 sugar kelp, CO_365 faba
bean, CO_366 bambara groundnut, CO_367 quinoa, CO_369, CO_370 apple,
CO_371 blueberry, CO_372 strawberry and CO_374 red clover, among others). No
local sesame crop-ontology index exists to search. `ONTOLOGY-CROSSWALK.md`
therefore records **none-found (index absent, not searched)** for each of the
ten descriptors; this does not assert absence from external crop ontologies.
No mapping was accepted and no equivalence is claimed.

## What was not done

- No field trial, physical measurement or independent re-measurement was
  performed; `experimental_verification` remains `none`.
- No CO mapping or equivalence was accepted; no local sesame CO lookup was
  possible and no external CO was queried.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted. Structural validation is not
  scientific or legal approval.
