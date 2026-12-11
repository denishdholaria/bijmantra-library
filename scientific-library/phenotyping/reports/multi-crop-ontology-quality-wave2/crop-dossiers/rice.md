# rice — CO reconciliation dossier (Wave 2 Batch H)

Ontology package: `rice-co320` · pack: `rice` · candidates: 15 · verdict proposals: {'related_concept': 7, 'scale_mismatch': 4, 'candidate_equivalent_pending_review': 2, 'insufficient_evidence': 2}

## Domain notes (from §8 investigation themes)
Flower/heading timing, panicle emergence and grain maturity must be separated by stage convention (CO growth-stage strings vs pack scope.stage); disease candidates already expose ordinal-vs-numeric scale mismatch (leaf blast). Yield candidates need area/plant denominator checks (§9 audit).

## Item-level summary
| Pack trait | CO trait | Verdict proposal | Key reasons | Missing evidence |
|---|---|---|---|---|
| grain-yield | CO_320:0000073 Grain yield | related_concept | partial overlap (Jaccard 0.07, tokens ['grain']) | — |
| leaf-blast | CO_320:0000176 Leaf blast damage | scale_mismatch | pack scale ordinal vs CO scale class numerical | — |
| bacterial-blight | CO_320:0000173 Bacterial blight damage | related_concept | partial overlap (Jaccard 0.10, tokens []) | — |
| drought-injury | CO_320:0000060 Drought injury | related_concept | partial overlap (Jaccard 0.10, tokens ['injury']) | — |
| drought-recovery | CO_320:0000058 Drought recovery | candidate_equivalent_pending_review | definition token Jaccard 0.20; entity/token overlap ['drought'] | — |
| submergence-survival | CO_320:0000067 Submergence tolerance | insufficient_evidence | low definition overlap (Jaccard 0.00) | — |
| spikelet-fertility | CO_320:0000090 Spikelet fertility | scale_mismatch | pack scale continuous vs CO scale class ordinal | — |
| grain-length | CO_320:0000004 Grain length | related_concept | partial overlap (Jaccard 0.11, tokens ['grain', 'length']) | — |
| grain-width | CO_320:0000005 Grain width | candidate_equivalent_pending_review | definition token Jaccard 0.54; entity/token overlap ['width'] | — |
| grain-weight | CO_320:0000100 Grain weight | related_concept | partial overlap (Jaccard 0.08, tokens []) | — |
| chalkiness | CO_320:0001125 Head milled rice rate | scale_mismatch | pack scale ordinal vs CO scale class numerical | — |
| brown-kernel-length | CO_320:0000111 Brown rice protein content | scale_mismatch | pack scale ordinal vs CO scale class numerical | — |
| culm-strength | CO_320:0000084 Culm strength | insufficient_evidence | low definition overlap (Jaccard 0.00) | — |
| leaf-senescence | CO_320:0000085 Leaf senescence | related_concept | partial overlap (Jaccard 0.08, tokens ['leaf']) | — |
| heat-injury | CO_320:0000090 Spikelet fertility | related_concept | partial overlap (Jaccard 0.06, tokens []) | — |

All verdicts are review proposals (0 approved). See per-candidate `deep_review` in the package JSON for full CO/pack evidence.
