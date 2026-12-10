# BTO-001 — Decision, alternative and risk register

**Status:** Research recommendations and unresolved architecture/science questions. These entries do not override accepted ADR-008 or approve the unmerged scientific-library foundation or proposed scientific-analysis ownership ADR. Owner decisions require explicit authorization.

| ID | Question and options | Proposed position | Status / approval needed |
| --- | --- | --- | --- |
| BTO-D01 | Scope: broad agri optimizer vs narrow tissue-culture pilot | Start with one species/genotype/phase and 2–3 approved factors; design mathematical kernel for later reuse | Research recommendation; scientist approval pending |
| BTO-D02 | True experimental unit: explant vs vessel vs independent preparation | Record hierarchy; independently randomized treatment unit determines replication, often vessel | Experimental unit **unresolved** for chosen protocol; statistician+lab signoff |
| BTO-D03 | Primary outcome: viable shoots/vessel vs regeneration proportion vs composite quality score | Prespecify one explicit estimand/denominator and secondary guardrails before initial data curation | Unresolved; biological scientist and statistician |
| BTO-D04 | Candidate algorithm: noisy Gaussian-process acquisition vs RSM vs random/space filling | Benchmark qLogNEI and simpler baselines under equal independent assay budget | Candidate; no performance claim |
| BTO-D05 | Mixed variables: categorical hormone identity and continuous dose | Typed mixed search space with conditional/mixture constraints; compare encodings and models | Unresolved until BTO-003 |
| BTO-D06 | Numerical runtime: Python Ax/BoTorch vs Rust implementation | Evaluate isolated, pinned Python compute adapter; Rust owns permissions/provenance | Proposal; technical/security approval |
| BTO-D07 | Scientific compute ownership | Prefer compatibility with proposed single scientific-analysis owner and existing run authority; do not preempt decision | **BLOCKED:** proposed ADR awaiting operator decision |
| BTO-D08 | Database topology: existing PostgreSQL vs new standalone DB | Keep authoritative lab/campaign/result data in existing PostgreSQL; avoid second authority | Proposed integration application of accepted direction; actual schema undecided |
| BTO-D09 | Operational ownership: F1/H1/G1/J1 | Trials own experiment; phenotyping owns observations; G1 vocabulary; J1 computation/results | Working crosswalk; confirm real interfaces with owners |
| BTO-D10 | Review control: autonomous engine vs scientist-approved recommendations | Scientists must approve/reject/defer before any next-wave assignment; no automatic lab execution | Required project safety/research governance candidate |
| BTO-D11 | REEVU: read-only explanation vs action agent | No model-run approval or source data mutations by default; defer action access | Separate security/privacy review |
| BTO-D12 | Data snapshots: mutable live reads vs pinned reproducible cutoffs | Immutable versioned snapshot with units, recipe, variable revision and correction lineage | Proposed; canonical hash method needs review |
| BTO-D13 | Optimization stopping rule: unconstrained vs budget/quality gates | Use predeclared independent experiment and time budgets, scientific quality hard stops and posterior diagnostics | Study protocol dependent |
| BTO-D14 | Research library branch: main vs scientific foundation draft | Research branch based on foundation PR #1 exact SHA and draft PR into foundation branch | Implemented workflow choice; foundation remains unapproved |
| BTO-D15 | Future mission numbers BTO-002...BTO-008 | Indicative ordering only, recheck collision on activation | **Not reserved** |
| BTO-D16 | Scientific claims: retrospective model fit vs prospective improvement | Keep distinct, require independent prospective bioassay for efficacy | Required publication/review gate |

## Architecture authority and compatibility

Accepted authority: [BijMantra consolidated AGENTS.md](https://github.com/denishdholaria/bijmantra-project/blob/main/AGENTS.md) and accepted ADR-008 referenced there define AuMatiKaya modular-monolith/one-PostgreSQL production track. Current [AuMatiKaya agent instructions](https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/AGENTS.md) also specify authority and assurance routes.

Proposed / not accepted: [scientific-analysis ADR](https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/docs/ADR-SCIENTIFIC-ANALYSIS-OWNERSHIP.md); [compute-island concept](https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/SCIENTIFIC-ANALYSIS-COMPUTE-ISLAND.md); [scientific-library foundation architecture](https://github.com/denishdholaria/bijmantra-library/blob/4461e24e43eaa96678999a488586fb99f3ba7460/scientific-library/phenotyping/foundation/ARCHITECTURE.md). Their existence alone grants no permission to introduce a crate, migrate a run table, publish ontology IDs, or deploy.

## Principal risks and mitigations

1. **Pseudoreplication and false confidence:** capture vessel/batch/donor hierarchy and use independent randomized units; preregister analysis.
2. **Confounding:** separate operator, rack, preparation batch and treatment effects through blocking and cross-batch controls.
3. **Sparse or biased historical data:** benchmark baselines and use prospective allocation; do not claim that retrospective predictions validate causal optimization.
4. **Contamination-dependent missingness:** retain all failed and incomplete vessels with defined observation status and model exclusions; never erase adverse outcomes.
5. **Unsafe/nonperformable mixtures:** whitelist physicochemical and protocol feasibility constraints, plus expert approval for any new factor domain.
6. **Ill-calibrated model uncertainty:** assess held-out predictive coverage, sensitivity to kernel/priors, stability under different seeds and objective definitions.
7. **Tenant leakage and excessive agent powers:** explicit gateway/tenant checks for every snapshot, run and decision; REEVU remains nonauthoritative.
8. **Nonreproducible compute:** pinned dependency lock, seeds, input snapshots, numeric tolerances, fit diagnostics and artifact hashes.
9. **Unmerged research contamination:** isolated branch and explicit draft-base dependency; zero edits to parallel candidate data.
10. **Scientific publication rights:** source-release, license, original attribution and named reviewer gates before importing canonical vocabulary.

## Open questions for next review meeting

- Which species/genotype, source donor system, tissue-culture stage and specific efficacy hypothesis should be piloted?
- Is treatment allocation at vessel, tray, medium-preparation batch or independently prepared vessel level?
- Which effects matter most: usable shoots, contamination, hyperhydricity, rooting, latency or total cost? Which are hard constraints?
- What lab capabilities and available prior independent measurements determine plausible search bounds, independent replicate count and budget?
- Which existing F1/H1 schema and correction rules can support the vessel-level model without overloading field-plot semantics?
- Does the operator accept, amend or reject scientific-analysis ownership ADR before computation integration?
- Are separate Python process isolation and dependency audits acceptable, or is a pure Rust first implementation required?
- What dataset retention, legal/ethical source rights, approval signatures and model-result disclosure policies apply?

## Review checklist and evidence fidelity

BTO-001 docs are research artifacts only. Require named principal architect, independent plant tissue-culture scientist, statistician and source-rights reviewer signoff. Validate every claim against pinned repository paths; check embedded links, mission identifiers and no overlap with GSS/phenotyping. The GitHub contents operations used to author this mission do not execute local Rust, Python, database or laboratory tests. Document their nonexecution explicitly rather than assigning a passing result.

**Proposed follow-on:** BTO-002 as a new, separately collision-checked and reviewed mission for experimental vocabulary and reproducible treatment/observation contract.
