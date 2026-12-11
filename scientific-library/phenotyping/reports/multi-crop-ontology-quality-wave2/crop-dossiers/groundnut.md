# groundnut — CO reconciliation dossier (Wave 2 Batch H)

Ontology package: `groundnut-co337` · pack: `groundnut` · candidates: 5 · verdict proposals: {'scale_mismatch': 2, 'related_concept': 2, 'candidate_equivalent_pending_review': 1}

## Domain notes (from §8 investigation themes)
Flowering→peg→pod→kernel chain: CO trait names span stages the pack separates (cohort vs whole-plant denominators from Missions 038-039). Shelling/pod-yield candidates need mass-basis checks.

## Item-level summary
| Pack trait | CO trait | Verdict proposal | Key reasons | Missing evidence |
|---|---|---|---|---|
| main-stem-height-1992-trait | CO_337:0000603 Main stem | scale_mismatch | pack scale continuous vs CO scale class ordinal | — |
| plant-spread-1992-trait | CO_337:0000601 Groundnut bruchid | related_concept | partial overlap (Jaccard 0.04, tokens ['groundnut']) | — |
| hundred-seed-mass-1992-trait | CO_337:0000010 Seed sound mature proportion | candidate_equivalent_pending_review | definition token Jaccard 0.17; entity/token overlap ['mature', 'seed'] | — |
| late-leaf-spot-modified-1995-trait | CO_337:0000242 Late leaf spot severity | related_concept | partial overlap (Jaccard 0.14, tokens ['leaf', 'severity', 'spot']) | — |
| whole-structure-peg-to-pod-2013-trait | CO_337:0000004 Harvest time | scale_mismatch | pack scale continuous vs CO scale class duration | — |

All verdicts are review proposals (0 approved). See per-candidate `deep_review` in the package JSON for full CO/pack evidence.
