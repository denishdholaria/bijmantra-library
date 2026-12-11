# pearl-millet — CO reconciliation dossier (Wave 2 Batch H)

Ontology package: `pearl-millet-co327` · pack: `pearl-millet` · candidates: 7 · verdict proposals: {'scale_mismatch': 3, 'insufficient_evidence': 2, 'related_concept': 2}

## Domain notes (from §8 investigation themes)
Weakest candidate set: emergence/maturity/harvest token matches are mostly generic-date traits (deep verdicts: 3 scale mismatch, 2 insufficient). Plot-level (pack) vs plant-level (CO subsample-style) denominators are the key incompatibility to resolve before any mapping.

## Item-level summary
| Pack trait | CO trait | Verdict proposal | Key reasons | Missing evidence |
|---|---|---|---|---|
| seedling-vigour-18-days | CO_327:0000003 Date of emergence | scale_mismatch | pack scale ordinal vs CO scale class date | — |
| spike-density-at-maturity | CO_327:0000015 Date of physiological maturity | scale_mismatch | pack scale ordinal vs CO scale class date | — |
| panicle-harvest-index | CO_327:0000018 Date of harvest | scale_mismatch | pack scale continuous vs CO scale class date | — |
| first-stigma-emergence | CO_327:0000003 Date of emergence | insufficient_evidence | low definition overlap (Jaccard 0.00) | pack method procedure absent |
| downy-mildew-incidence | CO_327:0000039 Downy mildew infected plant number | related_concept | partial overlap (Jaccard 0.06, tokens []) | pack method procedure absent |
| infector-row-downy-mildew-response | CO_327:0000039 Downy mildew infected plant number | insufficient_evidence | low definition overlap (Jaccard 0.00) | pack method procedure absent |
| grain-yield-per-area | CO_327:0000229 Grain Yield (Qualitative) | related_concept | partial overlap (Jaccard 0.00, tokens ['grain', 'yield']) | CO trait description blank; pack method procedure absent |

All verdicts are review proposals (0 approved). See per-candidate `deep_review` in the package JSON for full CO/pack evidence.
