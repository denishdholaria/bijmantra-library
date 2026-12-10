# BTO-006 — Additive candidate contract implications

## Compatibility status
The actual BTO-002 experimental validator, candidate vocabulary and snapshot structure are upstream dependencies, **not redefined by this mission**. BTO-003's synthetic numerical domain and BTO-005's replicate-aware vessel curation are preserved without modification. BTO-006 adds only a research Python module, reference tests, benchmark and analysis documents, plus an isolated validation workflow.

The BTO-006 module accepts minimal synthetic vessel records with unique unit_id and assignment_id, treatment_id, batch_id, donor_id, normalized two-element factors, observed endpoint_status and finite y. These keys are a **temporary mathematical research interface**, not an approved published schema and not an alternative live BTO-002 record contract. The actual BTO-002 data adapter remains authoritative for that candidate contract; it needs independent approval and mapping before BTO-006 can accept application records.

## Candidate additive versioning
Research interface version: bto006-research-0.1.0. Proposed future records could carry an explicit grouping provenance, randomization-unit identity, a declared continuous/count/proportion endpoint family, original count exposures or original eligible denominators, observation/missing/censoring status, variance-estimation method, calibration evidence, and a distinction between latent treatment-response and new-vessel predictive estimand. No authoritative vocabulary or fields are changed here.

## Failure vocabulary
Representative failure classes: IDENTITY, GROUP_ID, MISSINGNESS, FACTOR_DOMAIN, CONFOUNDING, GROUP_COUNT, RANK, NUMERICAL_RANK, INSUFFICIENT_UNITS, OPTIMISATION, NUMERICAL_VARIANCE, PREDICTION_REGION, COUNT_EXPOSURE, COUNT_OUTCOME, COUNT_DEGENERATE, PROPORTION_SHAPE, DENOMINATOR, PROPORTION_DEGENERATE, HOLDOUT, COVERAGE_LEVEL and ACQUISITION_UNSUPPORTED. These are prototype exceptions; they are not stable application error codes.

## Future application architecture
Scientific computation may eventually use a bounded Rust-to-Python mathematical process or a reviewed native numerical implementation. BTO-004 currently blocks the production integration decision. Any future contract must place tenant/study permission, scientific-run ownership, snapshot access, immutable input evidence, authorization, audit, model provenance, acceptance gates and rejection of unsupported outcomes in the Rust-controlled application layer. The model may produce research scores; it cannot write the main database, change a study, approve treatments, schedule a laboratory action or grant REEVU autonomous scientific authority.

No database migration, production service, application route, experimental workspace permission or accepted architecture decision is introduced.
