# BTO-006 — Non-destructive dependency consolidation and merge readiness

**Assessment date: 2026-12-10. No merges authorized or performed.** Live GitHub state and file scopes were checked before creating the isolated BTO-006 branch. All listed pull requests remained draft at that preflight. Refresh these identifiers and branches immediately before any human-supervised merge.

| Dependency | Draft pull request | Base branch | Verified pinned head | Merge readiness |
| --- | --- | --- | --- | --- |
| Scientific Library Foundation | bijmantra-library #1 | main | 4461e24e43eaa96678999a488586fb99f3ba7460 | Engineering audit reported passed; rights/science/architecture approvals still required |
| BTO-001 | bijmantra-library #18 | research/scientific-library-foundation-001 | ea30fe621ab5d015252aee12e9bdbaecd3202acc | Candidate research only, scientific review pending |
| BTO-002 | bijmantra-library #19 | research/bto-001-bayesian-tissue-culture-foundation | 1d5666830cd1eecda03d473d0b574f9d86886e43 | Schema/semantic and source rights review pending |
| BTO-003 | bijmantra-library #22 | research/bto-002-experimental-data-contracts | 3a64fc8bc2268a1833b79dc331200754436a2610 | Numerical and prototype research review pending |
| BTO-005 | bijmantra-library #28 | research/bto-003-bayesian-optimisation-algorithms | 8a3c9ed81a4adc4090592b7d8eebec0d7974f032 | Exact upstream execution was not previously verified; material uncertainty-calibration failure unresolved |
| BTO-006 | Proposed dedicated draft PR | research/bto-005-replicate-aware-model-validation | Current BTO-006 branch, independently verify at review | Mathematical candidates only; workflow, statistical and specialist review required |

Independent architecture dependency: AuMatiKaya BTO-004 draft PR #1 at commit 490ad85bf1276afcdceca3de86b05d4de15650fb. It is **BLOCKED for implementation**. Its acceptance cannot be inferred from any scientific-library merge.

## Cross-stream isolation
BTO-006 adds under scientific-library/bayesian-optimisation, plus a dedicated .github/workflows/bto-006-research.yml. No changes to phenotyping, Global Seed Standards, seed regulation, crop research, REEVU, AuMatiKaya, BrAPI or BrAPI-GenX. Concurrent phenotyping Mission 014 draft #30 and GSS-010 draft #31 are distinct coordination streams. Their pull requests and branches must not be retargeted, rebased or merged as a side effect.

## Proposed controlled merge sequence — NOT an instruction to merge now
1. Independently review the Scientific Library Foundation; resolve its authoritative identity/rights/publication gates and merge to main *only* when owners approve research candidate integration.
2. Revalidate BTO-001 against the accepted foundation, then review and merge candidate foundation research.
3. Revalidate BTO-002 against BTO-001, including original candidate schema and source provenance. Merge only if scientific vocabulary remains explicitly provisional and authorized reviewers accept it.
4. Revalidate BTO-003 exact numerical source, tests and benchmark against BTO-002. Merge to main as synthetic research only.
5. Run BTO-005 original source against the actual merged BTO-003 dependency and preserve failures, especially omitted correlated batch uncertainty. Merge BTO-005 as **restricted research**, not as validated biological inference.
6. Review BTO-006 separately after the earlier five dependencies are integrated, or keep it temporarily stacked to BTO-005 until review; do not carry a permanent long-lived stack by default. Perform branch/base changes only after verified ancestry and direct operator decision, never automatically.

## Required pre-merge checks
Refresh exact head/base/source commits; inspect file manifests and conflict scope; execute required continuous integration workflows on the *actual proposed merge commit*; verify independent statistical review, plant tissue-culture scientific-unit review, source licensing/reuse and publication decisions; obtain documented owner approvals. Passing tests does not authorize regulatory standard approval, biological treatment advice, public publishing or application integration.

**Current verdict:** Engineering candidate consolidation is conceptually sequenced, but actual integration remains review-blocked. Do not merge, squash, rebase or retarget automatically.
