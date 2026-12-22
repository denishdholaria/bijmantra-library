# Sesame scientific knowledge research pack — Mission 030

**Taxon:** *Sesamum indicum L.*  **Date:** 2026-12-10  **Version:** 0.1.0, candidate only.

Desk-research candidate pack from original sources actually read (see `sources/`). **104 records = 26 source-specific trait→method→scale→variable tuples** (all candidate research; no field trials, independent review, licence determination or approval). Passing structural validation is NOT scientific correctness or redistribution rights.

## Expansion history
- **Mission 030 (2026-12-10):** initial 16 records / 4 traits (days to 50% flowering; plant height at flower initiation; capsule dehiscence; days to physiological maturity).
- **PACK-EXPAND-007 (2026-12-14):** added 12 characterization traits / 48 records from section 7 (plant growth type, growth habit, main stem colour, branching pattern, primary branch number, leaf shape, flowers per leaf axil, exterior corolla colour, capsules per plant, locules per capsule, capsule length, seed coat colour); total 64 records / 16 traits.
- **PACK-EXPAND-023 (2026-12-22):** added 10 evaluation and seed-quality traits / 40 records from evaluation section 8, printed pp.46–47: days to emergence (8.1.1); stem height from base to first branch (8.1.3); distance from base of lowest branch to first capsule (8.1.4); lodging susceptibility (8.1.5); biomass yield per plant (8.1.6); seed yield per plant (8.1.7); harvest index (8.1.8); seed crude protein content (8.2.1); oil content (8.2.3); dry matter content (8.3.1). Total 104 records / 26 traits. All 64 pre-existing records remain byte-unchanged.

## Unresolved gates and caveats
- Capsule dehiscence kept strictly as phenotype class; seed-loss percentages depend on genotype/environment/maturity/threshing and are not encoded.
- Oil-quality assay methods were not read in the initial descriptors. PACK-EXPAND-023 now records **oil content (8.2.3)** as a candidate only; the source requires the recorder to state the estimation method and references but prints no prescribed assay. Oil composition (8.2.4) and oil stability (8.2.5) remain absent.
- Sesamum spp. list scope: species-specific review for *S. indicum* required.
- **Lodging susceptibility (8.1.5)** is headed `[%]` but prints only ordinal states 0 none (all plants standing), 3 low, 5 medium and 7 high; no percentage cut-offs, denominator or intermediate codes are printed. It is recorded as ordinal `[0, 3, 5, 7]`, not a continuous percentage.
- **Sampling protocols are underspecified** in evaluation section 8: day-zero and 50% emergence denominator for 8.1.1; observation stage and first-branch/base definitions for 8.1.3; branch-base and first-capsule definitions and stage for 8.1.4; lodged-plant definition and sampling frame for 8.1.5; biomass parts, fresh/dry weight and moisture basis for 8.1.6; observation stage, moisture basis and cleaning for 8.1.7; plant number, row selection, grain/biological yield and moisture basis for 8.1.8. Declare protocols per study.
- **Quality methods unprinted:** 8.2.1 protein, 8.2.3 oil and 8.3.1 dry matter print no analytical or drying method (8.2.3 requires recording the method and references). Units are recorded verbatim (`g/100g DW`, `% DW`, `g/100g DW`); do not impute assays, conversion factors or a moisture-basis formula from another crop.
- **Legacy metadata:** records 01–16 (Mission 030) use short descriptor locators without a PDF SHA-256; records 17–64 (PACK-EXPAND-007) include the full manual SHA-256 and locators. Both remain byte-unchanged. PACK-EXPAND-023 records carry full SHA-256 locators, `source_release: "2004"` and local-code token `-2004-`.
- **Ontology crosswalk:** no local sesame crop-ontology workbook exists in the tracked workbook registry; PACK-EXPAND-007 and PACK-EXPAND-023 crosswalk entries therefore record index absent (not searched), not a claim of external absence. No CO mapping is accepted.
- **Source rights:** `licence_status: unverified`, `redistribution_allowed: false`; original source is cited with locators, not reproduced. The local manual PDF SHA-256 was re-verified on 2026-12-22 as `b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9` (CGSPACE item `10568/72609`).

Sources are cited, not reproduced. Independently authored summaries only.
