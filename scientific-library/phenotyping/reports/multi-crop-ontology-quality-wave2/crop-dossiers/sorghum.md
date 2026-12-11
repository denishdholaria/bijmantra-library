# sorghum — CO reconciliation dossier (Wave 2 Batch H)

Ontology package: `sorghum-co324` · pack: `sorghum` · candidates: 9 · verdict proposals: {'scale_mismatch': 1, 'related_concept': 6, 'candidate_equivalent_pending_review': 2}

## Domain notes (from §8 investigation themes)
Panicle emergence vs flowering vs maturity are distinct CO traits; stay-green/drought candidates are related-only in deep review -- stress treatment vs response must not be conflated. Biomass vs grain-use variables need unit/denominator checks.

## Item-level summary
| Pack trait | CO trait | Verdict proposal | Key reasons | Missing evidence |
|---|---|---|---|---|
| days-to-fifty-percent-flowering | CO_324:0000027 Flowering time | scale_mismatch | pack scale integer vs CO scale class duration | — |
| main-stalk-height-at-flowering | CO_324:0000974 Main shoot stem height based on the position of the base of the panicle | related_concept | partial overlap (Jaccard 0.07, tokens ['main']) | — |
| panicle-compactness-and-shape-1993 | CO_324:0000050 Panicle compactness and shape | candidate_equivalent_pending_review | definition token Jaccard 0.18; entity/token overlap ['compactness', 'panicle'] | — |
| hundred-seed-mass-twelve-percent | CO_324:0000405 Grain moisture content | related_concept | partial overlap (Jaccard 0.10, tokens ['grain', 'moisture']) | — |
| grain-number-per-panicle-five | CO_324:0000009 Grain number per panicle | related_concept | partial overlap (Jaccard 0.00, tokens ['grain', 'panicle']) | — |
| shootfly-deadheart-incidence-28dae | CO_324:0000067 Sorghum shoot fly incidence | candidate_equivalent_pending_review | definition token Jaccard 0.15; entity/token overlap ['shoot'] | — |
| grain-yield-per-plant-ten-2021 | CO_324:0000006 Grain dry matter basis yield | related_concept | partial overlap (Jaccard 0.05, tokens ['grain']) | — |
| sweet-stalk-soluble-solids | CO_324:0000063 Sorghum rust incidence | related_concept | partial overlap (Jaccard 0.05, tokens ['sorghum']) | pack method procedure absent |
| grain-mould-visual-symptoms | CO_324:0000106 Grain anthracnose severity | related_concept | partial overlap (Jaccard 0.05, tokens ['grain']) | pack method procedure absent |

All verdicts are review proposals (0 approved). See per-candidate `deep_review` in the package JSON for full CO/pack evidence.
