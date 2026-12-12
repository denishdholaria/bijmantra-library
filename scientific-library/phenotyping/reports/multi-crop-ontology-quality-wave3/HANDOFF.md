# Wave 3 final handoff

**Repository:** `denishdholaria/bijmantra-library` · **Branch:** `main` (direct commits, no PRs touched; PLANT-003 #63 untouched)
**Starting commit:** `60201b8ae62003965304fd2036a4826e943c13fb` · **Final commit:** see git log (Batch J consolidation, pushed)

**Commits:** `b5c66c4` A+E packet generator/baseline (48 packets) · `66b8351` B+C nine dossiers ·
`234befb` D+F evidence matrix + safeguards · G/H/I commits (source versions, drift dossiers, readiness) · final J consolidation.

**Scientific research completed:**
- 9 dossiers (5 tentative + 4 further P1): sorghum panicle compactness **downgraded** (nominal-13 pack vs ordinal CO, truncated categories), pigeonpea flowering pattern **downgraded** (CO binary vs pack ternary), rice grain width **variable-level** (numeric mm vars only; ordinal UPOV var incompatible), drought recovery + shoot fly retained conditional, groundnut late-leaf-spot / rice bacterial blight / sorghum grain-number / main-stalk-height all related-conditional with named blockers.
- All 48 comparisons have research dispositions (matrix); 17 negative controls verified (14 safeguard-corroborated, 3 rationale-only flagged).
- Semantic safeguards (disease identity, dimension, date-vs-elapsed, scale class, mass-vs-percent, entity disjointness) with 11 regression fixtures — zero vetoes on the 5 remaining tentative proposals.
- Source versions pinned for the 9 (workbook SHA + upstream TD SHA + HEAD commits, 2026-12-11).
- Six major-drift dossiers with freeze/refresh recommendations (no packs rewritten).
- Readiness: 9 ready_for_reviewer · 9 evidence_complete · 25 scientifically_disputed · 5 evidence_incomplete · **0 independently approved** (structurally impossible in generator).

**Validation:** see `VALIDATION-REPORT.md` — all suites green; CI green on main.
**Files modified:** `co-ingestion/{decision_packet,evidence_matrix,readiness,semantic_safeguards}.py` (+tests),
`reports/multi-crop-ontology-quality-wave3/**`, regenerated evidence in 8 candidate-reconciliation.json files (deep_review only; original fields preserved).

**Next three priorities:**
1. Independent scientist review of the 9 ready_for_reviewer packets (start: rice grain width numeric vars, sorghum shoot fly timing/denominator).
2. Grade-table retrievals: rice drought-recovery SES bands, bacterial-blight SES bands, groundnut ICRISAT modified scale vs CO categories.
3. Major-drift refresh rulings (CO_321/327/337 packs exist) as new versioned snapshots only — never overwrite the 2025-04-10 layer.
