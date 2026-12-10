# Four-crop scientific inventory — Mission 005B

**Date:** 10 December 2026. **Evidence:** separately submitted locked candidate records, not synthetic foundation examples; no cross-branch merging.

| Crop | Records | Traits | Methods | Scales | Variables | Protocols | Derivations |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cotton | 50 | 19 | 9 | 7 | 9 | 6 | 0 |
| Rice | 92 | 16 | 19 | 19 | 19 | 19 | 0 |
| Wheat | 30 | 6 | 6 | 6 | 6 | 6 | 0 |
| Maize | 56 | 11 | 11 | 11 | 11 | 11 | 1 |
| **TOTAL** | **228** | **52** | **45** | **43** | **45** | **42** | **1** |

The total is a census of the records whose JSON `kind` is trait, method, scale, variable, protocol or derivation across draft pull requests #2, #3, #5 and #6. It excludes the foundation's synthetic examples, source metadata, manifests, checksums and narrative reports. A trait, method, scale, protocol and variable referring to one measurand are **not** five independent scientific measurements. One maize derivation is a distinct record, not a twelfth variable.

## Frozen submission references
- **Cotton:** draft [#2](https://github.com/denishdholaria/bijmantra-library/pull/2), head `1cda8e1cbb2f885485fdc8e07205de13e204903e`; taxon *Gossypium hirsutum L.*; 50 submitted records.
- **Rice:** draft [#3](https://github.com/denishdholaria/bijmantra-library/pull/3), head `676190868cedad647c8d188f0f27150815428603`; taxon *Oryza sativa L.*; 92 submitted records.
- **Wheat:** draft [#5](https://github.com/denishdholaria/bijmantra-library/pull/5), head `9ef6f57a86cbcdfa7a64c708ce273a962bda13cf`; taxon *Triticum aestivum L.*; 30 submitted records.
- **Maize:** draft [#6](https://github.com/denishdholaria/bijmantra-library/pull/6), head `e39254005b549c44554d0c54cd4946bb27cd5af6`; taxon *Zea mays L.*; 56 submitted records.

Foundation: [draft #1](https://github.com/denishdholaria/bijmantra-library/pull/1) at `4461e24e43eaa96678999a488586fb99f3ba7460`. Previous cotton–rice audit: [draft #4](https://github.com/denishdholaria/bijmantra-library/pull/4), head `188e316fea69dde20ba3602b908ee4ccf740c32f`, an input, not a substitute for this census.

**Reconciliation method:** parse JSON-added hunks from the four GitHub draft submissions, select records by scientific `kind`, cross-check against each submission's manifest and resolve each observation-variable trait/method/scale identifier within its own frozen crop. All 45 variable triples resolved. These are separate branches; do not describe the 228 as simultaneously merged on main.

**What counts do not prove:** uniqueness across biological synonyms; original-source accuracy; quality of scoring category descriptions; executable procedures; release-edition certainty; redistribution permission; observer or multi-site reproducibility.