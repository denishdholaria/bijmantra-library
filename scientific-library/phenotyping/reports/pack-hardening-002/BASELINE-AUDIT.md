# PACK-HARDEN-002 baseline audit (Batch A)

Starting commit (verified at execution): `28ec3a3cc9de29f67d14667a96ed5d2211b902bc` (origin/main fetched; HEAD == origin/main; reference plan commit bd72948 is ancestor).
Open PR check: PR #63 (PLANT-003, draft) is the only open PR; its paths were not touched. No other open PRs.

## Recomputed live counts
- Packs (all): 45 (expected 45)
- New-27 packs: 27 · live records (all versions, 27 packs): 443
- Wave-4 audited rows: 432 · flagged: 98
- Wave-4 v1 (pack,id,version) missing from live repo: 0; extra live v1 not in Wave-4: 5
- Methods in 27 packs (v1): 108 (expected 108)
- Claim ledger rows: 432 · claim_status_counts: {'claim_supported': 398, 'partially_supported': 34}
- Method reproducibility counts: {'reproducible_from_verified_source_instructions': 48, 'reproducible_when_explicitly_identified_study_parameters_are_supplied': 56, 'partially_documented': 4}
- Flag dispositions: {'legitimate_source_omission_study_specific_parameter': 70, 'false_positive_legitimate_instrument_free_observation': 25, 'genuine_scientific_omission_source_prescribes': 3}

## Methodological correction (Phase A1)
Wave-4 `evidence_classification` used locator length + resolving source IDs as a proxy
(`verified_primary` / `source_partially_verified`). That heuristic is preserved as
`wave4_evidence_classification` in CLAIM-EVIDENCE-LEDGER.json but is NOT used as claim
support in this mission. The 002 ledger grades ten separate levels (registered, accessible,
edition verified, original inspected, section located, claim supported / partially supported,
contradictory, unavailable, review pending). Historical Wave-4 outputs are untouched.

## Validation baseline (run before edits)
- `validation/validate.py`: PASS (20 locked fixtures, 2 examples, 45 packs, 9 legacy mutations) — pre-edit run, 2026-12-12.
