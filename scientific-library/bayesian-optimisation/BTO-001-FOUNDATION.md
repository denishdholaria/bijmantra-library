# BTO-001 — Bayesian Tissue-culture Optimisation: Scientific foundation

**Status:** Draft scientific/architecture research; no scientific approval, runtime implementation, or prospective validation.
**Date:** 2026-12-10. **Namespace:** BTO (Bayesian Tissue-culture Optimisation).
**Primary repository:** denishdholaria/bijmantra-library. **Future implementation:** denishdholaria/aumatikaya.
**Scope:** Tissue-culture medium optimisation pilot; method-neutral optimisation concepts for future scientific reuse.

## Purpose and falsifiable research question

Determine whether an uncertainty-aware, sequential experimental-design procedure can improve plant tissue-culture outcomes with fewer *independent* laboratory treatment evaluations than appropriately budget-matched design-of-experiments and random/space-filling baselines, without violating biological, safety, cost or laboratory constraints. This is a testable hypothesis, not an outcome claimed by BTO-001.

Initial suggested pilot: one named species, genotype or clearly defined genotype stratum; one culture stage (for example, shoot multiplication); a frozen basal medium and protocol; two or three experimentally adjustable plant growth regulator concentrations; a primary, explicitly defined response such as viable shoots per independently randomised vessel; and predeclared contamination and hyperhydricity guardrails. Exact factors, bounds, replication and sample size require scientist approval and a pilot power/variance assessment. No numerical recipes or optimal concentrations are asserted here.

## Closed-loop contract

1. Scientist registers protocol revision, biological context, objective, exclusion rules, search domain, units and run budget.
2. Scientist approves initial randomized and blocked treatment designs, including controls and biological replication.
3. Lab records preparation-batch/vessel/explant identities, actual dosages, departures, contamination and measurements (including negative/missing outcomes).
4. Data-curation gate creates an immutable, tenant-scoped, permission-checked training snapshot with exact variable/protocol versions and experimental unit definitions.
5. A version-pinned candidate algorithm fits a surrogate, evaluates uncertainty and generates feasible next-treatment suggestions.
6. The scientist inspects predicted mean, uncertainty, constraints, alternative baseline, cost and potential failure modes; can accept, edit, defer or reject.
7. Approved work orders undergo fresh randomization, are executed and independently measured. The cycle closes with immutable linkage to campaign, round, and run.
8. A pre-registered stopping condition or the scientist ends the campaign. Independent prospective validation compares held-out and baseline outcomes.

The engine never autonomously changes a laboratory protocol, fabricates lab observations, or equates model prediction with demonstrated biological improvement.

## Preflight and branch dependency

Checked 2026-12-10: library main at 44fd80155266442cf373aa51d27fb414643bed44; current scientific-library foundation is draft PR #1 at 4461e24e43eaa96678999a488586fb99f3ba7460, branch research/scientific-library-foundation-001. All visible library branches and draft PRs were inspected; phenotyping Missions 001–009 and GSS (Global Seed Standards) Missions 001–005 are parallel and unmerged. No BTO branch, PR or repository search hit was present before branch creation. Dedicated research branch research/bto-001-bayesian-tissue-culture-foundation is based *exactly* on the draft foundation head and should target that foundation branch, **not** main. Before any follow-on change, rerun collision checks. BTO-002 through BTO-008 are suggestions, not reserved identifiers.

No files in scientific-library/phenotyping, scientific-library/seed-standards, AGENTS.md, application/runtime repositories, or BrAPI-GenX are changed by this mission. The proposed bayesian-optimisation directory is new and disjoint. The foundation is draft and must not be represented as merged, canonical, or scientifically approved.

## Evidence hierarchy

**Code-inspected, limited evidence** means paths and concrete declarations exist at the pinned AuMatiKaya main commit. It does *not* demonstrate successful builds, production deployment, complete security, or the scientific validity of a new optimizer. The capability audit distinguishes partial wiring, actual typed stores, design-only documents and reference user interfaces.

**Research evidence**:
- Plant-cell-culture medium studies (not automatically transferrable to plant tissue culture) support investigating constrained sequential Bayesian design: https://pmc.ncbi.nlm.nih.gov/articles/PMC12218302/ .
- Plant tissue-culture-specific alternatives and comparison problems: ADAM (2026) used evolutionary algorithm methods and examined chrysanthemum regeneration; it is **not evidence that BijMantra implements Bayesian optimisation**: https://pmc.ncbi.nlm.nih.gov/articles/PMC13130802/ .
- Response surface methodology is a credible benchmark in plant micropropagation: https://pmc.ncbi.nlm.nih.gov/articles/PMC11644219/ .
- Independent replication and pseudoreplication are foundational design issues: https://doi.org/10.1093/jxb/erab268 .
- Ax experimentation and BoTorch acquisition methods are candidate external tools, not installed or production-approved dependencies: https://ax.dev/docs/experiment/ and https://botorch.readthedocs.io/en/stable/acquisition.html .

## Existing BijMantra architecture constraints

- The accepted AuMatiKaya production track and Vegas Principle are set by ADR-008 in the consolidation repository; it chooses destination, not readiness.
- The 2026-11-20 [scientific analysis ownership ADR](https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/docs/ADR-SCIENTIFIC-ANALYSIS-OWNERSHIP.md) is **proposed**, not accepted. A separate proposed compute-island document is likewise design-only.
- The [scientific-library foundation architecture](https://github.com/denishdholaria/bijmantra-library/blob/4461e24e43eaa96678999a488586fb99f3ba7460/scientific-library/phenotyping/foundation/ARCHITECTURE.md) is also **proposed**: candidate definitions, source rights, reviewer signatures and G1 vocabulary import are not authorized.
- A production tissue-culture optimisation loop, objective-definition schema, optimizer, audited scientific recommendation approval and validated lab workflow were **not verified** in the inspected AuMatiKaya code.

## BTO-001 deliverables and exit criteria

See the six companion documents for code-anchored capability inventory, scientific method comparison, proposed ownership, data and metadata contracts, roadmap and decision register. Completion of *research documentation* means (1) traceable evidence and uncertainty, (2) no unexplained scientific assumptions, (3) explicit proposed-vs-accepted separation, (4) collision-free isolated changes, (5) human review pending. It does **not** imply a laboratory outcome, a model test, or an accepted architecture decision.

**Immediate follow-up:** independent review by a tissue-culture scientist, statistician and principal architect, followed by a separately authorized BTO-002 scientific vocabulary/data-contract mission.
