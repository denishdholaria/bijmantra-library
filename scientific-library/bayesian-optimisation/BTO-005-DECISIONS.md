# BTO-005 — Research decisions, blockers and review

**Status:** Restricted synthetic research. All experimental and architectural approvals remain open.

| ID | Question | Research disposition | Required reviewer |
| --- | --- | --- | --- |
| BTO5-D01 | Which level is independently randomized? | Vessel-only toy profile; fail when batch-level randomization is reported | Tissue-culture scientist and statistician |
| BTO5-D02 | Can identically treated vessels be retained? | **Yes**, separate unit and assignment identities with identical X are valid | Statistician |
| BTO5-D03 | Are explants and repeated timepoints independent? | **No**, preserve hierarchy and fit one prespecified vessel endpoint | Scientist |
| BTO5-D04 | Unknown, correlated or heteroscedastic noise? | Implement known positive heteroscedastic independent diagonal noise; unmodeled batch/donor shifts deliberately tested; unknown variance blocked | Statistician |
| BTO5-D05 | Treatment-level aggregation? | Not implemented, cannot aggregate without variance/correlation justification | Statistician |
| BTO5-D06 | Should extra replication use noisy acquisition? | Explicit explore/replicate/confirm/control intent; only explore uses plug-in Expected Improvement, others heuristics; exact value of replication is unvalidated | Algorithm reviewer |
| BTO5-D07 | What constitutes calibrated uncertainty? | Report observed coverage and proper scoring with grouped holdouts; failed coverage remains visible; no biological claim | Independent statistical reviewer |
| BTO5-D08 | How should batch confounding be handled? | Restricted pilot rejects treatment coordinates represented by a single batch; this guard is not a universal scientific design rule | Scientist and design expert |
| BTO5-D09 | What is the research contract version? | Additive separate bto005-research-0.1.0, no changes to BTO-002/003; candidate, not adopted | Scientific data-contract owner |
| BTO5-D10 | Is an application integration approved? | **No**. BTO-004 remains BLOCKED, proposed scientific-run owner still unapproved | Operator and security owner |
| BTO5-D11 | Count, proportion, ordinal, survival, censoring outcomes? | Explicit unsupported likelihoods; must not label Gaussian surrogate valid for them | Scientist and statistician |
| BTO5-D12 | Should a follow-up laboratory mission start? | No automatic reservation or implementation; recommend further hierarchical-noise and calibration research first | Operator |

## Outcome likelihood reference (unimplemented)

| Biological endpoint | Candidate likelihood / concern |
| --- | --- |
| Shoot count | Poisson or negative binomial with exposure, overdispersion and vessel/batch effects |
| Regeneration proportion | Binomial or beta-binomial using documented eligible numerator and denominator |
| Contamination events | Binomial/event-process model; may be informative censoring or competing failure |
| Survival and rooting success | Binary or grouped binomial with protocol and at-risk population |
| Ordinal morphological score | Ordered categorical/threshold model with prespecified rubrics |
| Time to regeneration | Survival or event-time model with explicit censoring/competing risk |

These are **candidate methodological families**, not approved fits or validated biology. No real-world treatment concentrations are generated.

## Stop conditions

Unreviewed experimental unit, unmodeled strong batch correlation, invalid factor/endpoint, unidentified denominator, biased missingness, insufficient unit replication, invalid noise, unreliable calibration, stale source corrections, or unapproved worker data access: **do not generate laboratory recommendations**.

### Gate outcome

- **A experimental identity:** implemented for restricted synthetic vessel profile; human validation open.
- **B replicate-aware computation:** implemented, conditional on assumed independent noise.
- **C numerical reliability:** analytic fixed-kernel reference and adversarial tests included; broader independent method comparison open.
- **D predictive calibration:** exercised with positive and severe negative cases; **not established for biology**.
- **E comparative validity:** shared starting designs, independent vessel budgets and common noise stream; limited seeds, not inferential.
- **F contract preservation:** BTO-002/003 unchanged; additive prototype, full compatibility pending.
- **G isolation:** library-only additions.
- **H governance:** no lab protocol, production integration or scientific approval.

**Readiness verdict:** Conditionally ready for further **isolated synthetic methods research**. Blocked for real plant tissue-culture inference and for any AuMatiKaya application/laboratory integration. 
