# Mission 020 — Cross-Crop Trait and Measurement Harmonization (Candidate Crosswalk)

- **Status:** `CANDIDATE_READY` (candidate comparability map — **no equivalence approval, no Crop Ontology IDs assigned**)
- **Branch:** `research/phenotyping-measurement-crosswalk-020` · **Base:** `8259a47…` (M018 PASS)
- Machine map: `CROSSWALK.json` via `build_crosswalk.py` (asserts every cited `(crop, local_code)` exists; fails closed otherwise).

## Inventory (actual records)
487 records indexed as 477 unique `(crop, local_code)` (finger-millet v2 revisions share local_codes with v1). Kinds: trait 139, method 99, scale 97, variable 99, protocol 52, derivation 1. Variables bind exact trait/method/scale refs; many records themselves state `comparability: insufficient evidence` — this crosswalk does **not** upgrade them.

Family coverage found in records: flowering/heading/anthesis (9 crops), maturity (7), plant height (8), yield (6+), moisture/12%-mass (3), disease (7), panicle/ear (4), minerals Fe/Zn/Ca/protein (2 mainly), stress/temperature (5).

## Relationships (22, evidence-qualified)
`different_biological_endpoint` ×11 · `method_comparable_with_conditions` ×5 · `same_label_only` ×4 · `incompatible_scale` ×2 · `same_construct_candidate` ×**0** (no pair met the bar on current evidence — deliberately none asserted).

Highlights (full conditions in JSON):
- Within-crop non-equivalences preserved: wheat GS55≠GS61; maize anthesis≠silking (ASI derived); pearl stigma≠pollen onset; cotton %plants-first-boll≠%bolls-open; FM ear-emergence≠main-ear-maturity.
- Scale incompatibilities: FM per-area vs five-plant yield denominators; FM 2012 ordinal neck-blast vs 2013 floret %; lint≠seed yield.
- Conditional comparables only with stated conditions: plant-height pairs (stage/endpoint differ), sorghum 100-seed-mass@12% vs pearl 1000-seed@12% (×10 rescale + moisture basis), FM vs pearl grain Fe (dry basis + assay QC), pigeonpea 1993 vs DUS07 half-flowering (threshold/day-zero check first).

## Explicit non-equivalences
See `explicit_non_equivalences` in JSON — includes rice/FM ordinal-vs-percent disease scales, concentration≠phytate-ratio≠bioaccessibility≠absorption, stay-green≠drought-recovery≠canopy-temperature, groundnut cohort≠whole-plant accounting.

## Gaps
Temperature-response thresholds, most mineral assays, and panicle/ear architecture are `not_assessed` (crop-specific organs/labels only). No foundation schema or original record was altered.

**Acceptance:** every positive (`method_comparable_with_conditions`) row carries conditions; all other rows are explicitly non-equivalent or label-only; no identity flattened.
