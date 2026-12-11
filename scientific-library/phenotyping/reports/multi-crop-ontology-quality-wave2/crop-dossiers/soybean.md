# soybean — CO reconciliation dossier (Wave 2 Batch H)

Ontology package: `soybean-co336` · pack: `soybean` · candidates: 4 · verdict proposals: {'scale_mismatch': 2, 'insufficient_evidence': 1, 'related_concept': 1}

## Domain notes (from §8 investigation themes)
Vegetative/reproductive stage conventions differ (CO growth-stage strings vs pack stage labels); protein/oil candidates are assay-scale sensitive. 2 scale mismatches already flagged.

## Item-level summary
| Pack trait | CO trait | Verdict proposal | Key reasons | Missing evidence |
|---|---|---|---|---|
| days-to-flowering-r1-1984-trait | CO_336:0000204 Soybean anthracnose | scale_mismatch | pack scale continuous vs CO scale class nominal | — |
| plant-height-at-r1-1984-trait | CO_336:0000204 Soybean anthracnose | scale_mismatch | pack scale continuous vs CO scale class nominal | — |
| stem-determination-1984-trait | CO_336:0000204 Soybean anthracnose | insufficient_evidence | low definition overlap (Jaccard 0.00) | — |
| hundred-seed-weight-1984-trait | CO_336:0000195 Seed moisture content | related_concept | partial overlap (Jaccard 0.12, tokens ['moisture']) | — |

All verdicts are review proposals (0 approved). See per-candidate `deep_review` in the package JSON for full CO/pack evidence.
