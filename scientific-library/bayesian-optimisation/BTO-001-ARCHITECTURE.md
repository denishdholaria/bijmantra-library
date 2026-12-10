# BTO-001 — Architecture, ownership and integration proposal

**Status: Proposed design; no implementation in this mission.** The current production-track authority is the accepted ADR-008 in bijmantra-project; the [2026-11-20 scientific-analysis ownership ADR](https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/docs/ADR-SCIENTIFIC-ANALYSIS-OWNERSHIP.md) remains **proposed**. This paper does not approve that ADR or introduce a new runtime service.

## Ownership boundaries and Vegas Principle

| Responsibility | Candidate owner | Contract / restriction |
| --- | --- | --- |
| Campaign context, experimental allocation, randomisation, treatment execution | Existing F1/trials/study capability, with a narrowly defined extension after audit | Own study/experimental-unit assignments and performed protocols. The optimisation capability may not rewrite executed treatments. |
| Curated variable definitions, methods, scales and protocol templates | G1/phenotyping knowledge authority via reviewed scientific-library revisions | Library contains candidate reference definitions, not observations. Source identifiers and licenses persist. |
| Recorded biological observations, revisions, sample/vessel lineage | H1/phenotyping and relevant laboratory workflow owner | Single observational write authority. Version-pinned, immutable read snapshot for computation. |
| Optimizer configuration, surrogate fit, candidate feasibility, suggestion run | Proposed scientific analysis capability aligned with J1 | Application service owns algorithm-specific validation and run orchestration; pure numerical kernels in a tested Python compute adapter if approved. |
| Scientific run provenance, results, events, readback | Existing tenant-scoped analysis-run store initially, **subject to an explicit approved ownership migration** | Prefer a shared run lifecycle only after compatibility; no parallel duplicate write authority. |
| Human approval and audit of proposed next experiments | Experiment campaign owner with permissioned review action and signed audit | A model recommendation is not an approved treatment. |
| REEVU | Optional read-only commentary/explanation channel | No authority to approve, modify or execute scientific laboratory work without separate security review. |

Application backend remains Rust, frontend React, authoritative scientific/campaign data PostgreSQL. One modular-monolith application process and one PostgreSQL authority remain the default. A Python worker/library or sub-process is an **evaluated option**, not an accepted platform obligation. Numerical libraries Ax and BoTorch have not been proven compatible with BijMantra deployment, offline reproducibility, licensing policy or trust model.

## Data and event flow (logical, not implemented)

Scientist → F1 experiment campaign (protocol, objective, budget) → randomized laboratory execution → H1 observation + correction history → version-pinned authorized dataset snapshot → scientific analysis submit → model fit/evaluate → candidate set with predicted response, uncertainty and feasibility → immutable proposal event → independent scientist review → approved new treatment assignments via F1 → next wave H1 observations.

- Only F1/H1 write operational data. J1 reads a validated snapshot and writes method-run/proposal results; it never mutates observation rows or authoritative treatment facts.
- Store stable opaque identifiers for tenant, campaign, study, round, treatment revision, culture vessel, media preparation batch, observation variable revision, snapshot, run, proposal and decision.
- Every state transition carries principal, permissions, timestamp, recorded precondition, input digest and idempotency key. Readback must reauthorize current tenant membership; a stale token or stale approval cannot authorize new work.
- Correction or withdrawal of a measurement produces a new dataset snapshot; it never mutates the original fitted run or silently updates previously signed decisions.
- Snapshot hash must specify canonicalization and byte encoding (do not assume existing compact JSON input hash is a portable scientific semantic fingerprint).
- Keep original measurement, instrument, culture-stage and laboratory batch identifiers so uncertainty and confounding are auditable.

## Proposed campaign and run lifecycle

Campaign: draft → scientist-approved design → active → paused/completed/aborted. Each iteration: designed → randomized → executed → measurements pending → data curated → snapshot sealed → model submitted → model succeeded/failed → recommendations pending review → approved/rejected/deferred → next wave created or stopped.

These are **new domain lifecycle proposals**, not existing database states. Existing [analysis.rs](https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/capabilities/aum-genx/src/analysis.rs) supports only running/succeeded/failed runs. It does not prove queued, retrying, canceled or durable asynchronous status, so BTO-004 must explicitly decide whether to extend lifecycle or provide bounded idempotent orchestration without a new scheduler. Existing [PostgreSQL migration](https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/capabilities/aum-genx/migrations/002_create_analysis_runs.sql) demonstrates forced row-level security but needs method-specific threat testing.

A recommendation event is immutable and distinct from an F1 treatment order. Acceptance requires matching campaign revision, original proposal and current user permissions; editing a proposal creates a new revision and requires revalidation.

## Candidate compute integration choices

**A. Rust service + Python isolated compute adapter (preferred evaluation candidate):** Rust validates permissions and dataset scope, creates run metadata, exports minimized immutable inputs, invokes a pinned Python environment, validates outputs, commits result and events. Python has no database credentials, identity tokens, production network access or scientific write authority. Enforce CPU/memory/time limits and sandbox input/output size; never pass user-controlled Python code. Serialize finite numbers and units with explicit schema versions.

**B. Pure Rust numerical implementation:** avoids a second language but introduces higher implementation/verification cost for state-of-the-art constrained batch mixed-domain Gaussian processes; compare only after a bounded algorithm spike.

**C. External network model service:** defer. It introduces extra deployment, tenant, data leakage, reproducibility and operational boundaries without demonstrated need.

The [existing compute-kernel crate](https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/hrleem/aum-compute/src/lib.rs) contains genomic numerical methods; it is not a ready tissue-culture Gaussian-process stack. The [proposed compute island](https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/SCIENTIFIC-ANALYSIS-COMPUTE-ISLAND.md) must not be treated as present. Do not add a generic scheduler, shared crate or second database in BTO-001.

## Proposed backend contracts (names illustrative)

- Create campaign: validate organization/study rights, variable definitions, declared objective, recipe schema, constraints, control treatments and design budget.
- Seal snapshot: query H1 under tenant and study authorization; resolve audit revisions and missingness; pin response variable/protocol releases and lineage; create immutable content digest.
- Submit optimisation run: exact snapshot reference, method identifier/version, search space revision, objective version, random seed, resource caps and idempotency token.
- Retrieve run and proposals: tenant-scoped read; return scientific assumptions, input snapshot digest, model diagnostics, mean/variance or interval, feasibility, alternatives, pending-data treatment and version provenance.
- Decide proposal: authenticated scientist approves/rejects/defer with reason and optimistic concurrency; approval authorizes F1 to generate *reviewed* next-wave assignments, not direct instrument control.

Do not introduce these routes into BrAPI or BrAPI-GenX merely to reuse familiar names. Version public contracts deliberately; preserve existing routes and historic run retrieval during any migration.

## Security and resilience checks needed later

Adversarial tests: cross-tenant run and snapshot reads, forged approval, stale permissions, dataset fingerprint confusion, malformed/out-of-bounds recipes, stale accepted proposals, replay with changed content, double spending the experimental budget, process crash between submit/commit, unbounded matrix/input payloads, poisoned Python pickle or executable injection, and multi-tenant concurrency. Cache models/snapshots only behind tenant and revision keys. Compute worker must use least privilege; no dynamic source code execution or untrusted serialized artifacts.

## Required architecture gate

Obtain an explicit operator decision on scientific-analysis ownership ADR; agree F1/H1/G1 interfaces; select a compute-adapter execution mode only after BTO-003 benchmark. Document source-level versus database-backed behavior; do not treat architecture diagrams as shipped capabilities.
