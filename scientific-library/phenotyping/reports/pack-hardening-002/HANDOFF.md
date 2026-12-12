# PACK-HARDEN-002 handoff

See git log for per-batch commits on main. Starting commit 28ec3a3cc9de29f67d14667a96ed5d2211b902bc.

## Headline findings
- All 432 v1 records retained and re-graded on a 10-level claim-evidence scale; Wave-4 heuristic preserved separately, not reused as support.
- 28/28 sources re-fetched; recorded SHAs reproduce except barley (wrong handle — corrected) and woody-plant (portal URL; workbook verified locally).
- 98/98 flags individually dispositioned; 108/108 methods classified across 25 reproducibility dimensions.
- Nine scientist packets re-verified with layered consistency (algorithmic vs dossier vs 002); reviewer fields empty; zero approvals.
- Cassava harvest index: component (4) recovered from Fukuda et al. 2010 Annex III (aboveground biomass = stems+branches+leaves, fresh basis) — v2 chain + derivation implemented; v1 untouched.
- Five gaps: 4 remain evidence-incomplete with precise blockers (pearl-millet downy-mildew count-vs-incidence denominator; infector-row protocol; rice culm-strength grade direction; rice submergence duration/recovery/check), 1 closed as explicitly incompatible (pearl-millet qualitative yield rank vs measured mass/area).
- Counts: claims 398 supported / 34 partially_supported (cassava HI v1 chain included); methods 48 reproducible-from-source / 56 reproducible-with-study-parameters / 4 partially documented; flags 25 false-positive instrument-free / 70 legitimate source omission (study-specific) / 3 genuine omission (2 resolved by sainfoin v2 methods, 1 brachiaria IVDMD fraction recommended-not-created).
- Crosswalks: apple no-candidate outcome stands with corrected rationale (size-class counts incompatible); sainfoin candidates recovered from TD v1.2 (4 variables).

## Remaining blockers / next priorities
1. Independent scientist review of the nine packets (rights review also required).
2. Pack-scale direction declaration for rice culm strength; submergence duration/recovery/check declarations.
3. Pearl-millet denominator + full infector-row protocol retrieval.
4. Reviewer-approved v2 enrichment for genuine-omission methods listed in FLAG-RESOLUTION-REGISTER.json.
5. Licensing-track rulings before any redistribution upgrade.

## Commits (direct to main)
- 3cd3b2b Batches A+B+C (baseline, claim ledger, source verification)
- 93ec927 Batches D+E+K (98 flags, 108 methods, tests)
- 3dae4c0 Batches F+G+H (nine dossiers, cassava investigation, five gaps)
- 8b53090 Batches J+L (crosswalk semantics, CO_334/CO_335 snapshots, drift decisions)
- 02403d8 Batch M (barley correction; cassava HI v2 + derivation; sainfoin v2 methods)
- Batch N consolidation commit (this handoff): regenerated registers, Wave-4 cassava
  assertion superseded with comment, validation report. Final pushed SHA = this commit.
Approvals granted: 0. PLANT-003 PR #63 untouched. Wave-4 historical outputs untouched.
