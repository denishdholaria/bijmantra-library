# BTO-001 — Phased roadmap and acceptance gates

**Status:** Proposed, dependency-ordered research-to-implementation plan. Future BTO identifiers are *proposed only* and not reserved by BTO-001. Independently recheck mission namespace, branch and source ancestry before each activation. No BTO mission may merge other agents' draft work without authorisation.

## Phase 0: BTO-001 (this mission) — research and architecture foundation

Deliver the seven BTO-001 documents, inspect existing software code and scientific sources, pin the foundation and application commits, establish non-overlap with phenotyping/GSS streams, record uncertainties and open a **draft** PR targeting the unmerged scientific-library foundation.

**Gate 0:** independent scientific and architecture review of research artefacts; no canonical trait publication, production migration or laboratory claim. A passing Markdown or repository check is not scientific validation.

## Phase 1: BTO-002 — experimental data contract and scientific vocabulary

Dependencies: BTO-001 review; scientific-library definition strategy and G1/H1 ownership decisions; target tissue-culture protocol expert.

Deliver a versioned trait/method/scale/variable candidate pack for a narrowly defined crop/protocol stage, with denominator, quality rubric and time semantics, source license/rights metadata, media component/recipe vocabulary, vessel/donor/preparation-batch lineage and a schema-mapping dossier showing ownership across F1/H1/G1/J1. Demonstrate synthetic *valid and deliberately invalid* records without falsely marking them approved.

**Gate 1:** approved *design* for pilot vocabulary, source/rights review, unit consistency, denominator and replicate independence; no irreversible migration or global import. If phenotyping scientific-library foundation remains draft, target it through appropriate review dependency or keep BTO scope self-contained.

## Phase 2: BTO-003 — algorithm prototype and numerical validation

Dependencies: frozen pilot dataset contract, feasibility constraints, objective/uncertainty definition, independent statistician review. No application deployment.

Build isolated reproducible Python prototype comparing Ax/BoTorch Gaussian process with random, space-filling and appropriate factorial/RSM baselines. Test continuous/mixed factors, noisy outcomes, blocked replicates, batch recommendations, pending runs, duplicate prevention, optimization reproducibility, numerical stability, deterministic constraints and stochastic contamination/quality guardrails. Keep exact version lock, seeds, fixtures and computational budget.

**Gate 2:** preregistered synthetic benchmark with performance uncertainty, no leakage, successful constraint adherence, and no unsupported claim of tissue-culture efficacy. Failure against simple baselines must be reported rather than concealed. Document why a general-purpose Python library or a pure Rust alternative is justified.

## Phase 3: BTO-004 — AuMatiKaya scientific computation adapter

Dependencies: operator decision on the *proposed* scientific-analysis ADR, BTO-003 validated numerical contracts, approved execution isolation/trust model, auth and schema reviews. Existing genomic-analysis routes/results must remain compatible.

Implement one bounded scientific-analysis slice: tenant-authorized immutable snapshot input, method/version registration, sandboxed algorithm execution or library adapter, run transitions, reproducible provenance, scoped result readback and bounded failures. Preserve one owner for runs and one PostgreSQL authority. Require separate role migrations and enforced row-level security tests.

**Gate 3:** Rust formatting/build/unit/integration checks; real PostgreSQL authorization isolation tests; equivalent in-memory and database composition verification; input tampering, timeouts, crash handling, version skew, and readback behavior. No REEVU execution authority or general worker framework inferred.

## Phase 4: BTO-005 — campaign, laboratory workflow and observations

Dependencies: BTO-002 approved data semantics; BTO-004 integration contract; F1/H1 capability owners. Build lab-specific campaign rounds, recipe versioning, lot/vessel/explant mappings, randomized allocations and controls, data capture/quality review, missingness and correction flow. Avoid turning phenotyping into a second trial/campaign owner.

**Gate 4:** end-to-end authorized test campaign with synthetic and manually verified records, multi-wave blocking, randomized assignments, repeatable dataset snapshotting, stable genealogy and corrected measurement revision. Include a laboratory scientist's usability review.

## Phase 5: BTO-006 — closed-loop suggestion and human approval

Dependencies: BTO-004/005 functional integration. Implement feasible batch suggestions with explicit uncertainty, comparative baseline, prior/campaign status and human scientist approve/reject/defer actions. Acceptance creates newly versioned and randomized next-round assignments, never auto-executes a protocol or instruments.

**Gate 5:** multi-tenant adversarial tests, duplicate approvals/races, permission revocation, changed objectives/snapshots, stale proposals, idempotency, incomplete outcomes, locked budgets and transparent explanation screens. No suggestion without approved inputs.

## Phase 6: BTO-007 — prospective biological validation

Dependencies: clinical-level-like scientific governance appropriate to plant lab work, independent lab team, preregistered objectives, validated measurement and agreed biological/technical replication.

Conduct real laboratory waves comparing Bayesian suggestions against contemporaneous controls and a budget-matched baseline under blocked independent replication. Assess reliability across preparation batches/donors and at least one holdout validation condition; document all negative, contaminated, delayed and non-improving outcomes.

**Gate 6:** scientist/statistician signed report with effect estimates and intervals, reproducibility evidence, quality/safety outcomes and cost/time accounting. Publication or deployment needs separate authorization even if primary endpoint improves.

## Phase 7: BTO-008 — multi-objective and cross-domain generalisation

Dependencies: demonstrable BTO-007 outcome and methodological need, not just architectural enthusiasm.

Evaluate regeneration vs hyperhydricity vs cost, viable multi-objective Pareto decisions, categorical genotypes and stages, and transfer to other agricultural experiments (e.g. propagation, greenhouse/nutrient response). Maintain independent methods and shared run contracts, not a tissue-culture-specific mathematical framework.

**Gate 7:** prospective cross-protocol validation, declared domain shift limitations, stable ownership and reviewed semantically compatible variables. No assumption that a medium-response surrogate transfers across species.

## Critical dependencies and stop conditions

- **Scientific library:** unmerged foundation PR #1 is the pinned documentation baseline, not approved terminology.
- **Architecture:** accepted ADR-008 applies; scientific-analysis ownership ADR is unaccepted. Do not create a new capability crate until that choice is approved.
- **Parallel streams:** phenotyping missions and GSS run independently, with separate PR and file scopes. BTO changes must not modify their candidate science or shared governance.
- **External model tools:** pin versions, review provenance/license, run numerical tests and isolate untrusted inputs.
- **Budget:** trial counts, timing, model-selection thresholds and staffing are unknown; do not invent fixed schedules or expected performance.
- **Human gate:** all future identifiers are proposals; collision check when activating each mission.
