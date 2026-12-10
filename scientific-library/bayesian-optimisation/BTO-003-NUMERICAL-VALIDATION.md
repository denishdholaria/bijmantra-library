# BTO-003 — Numerical verification and limitations

**Acceptance state: partial engineering prototype, not scientific approval.**

## Tested locally
12 deterministic `unittest` cases tested a known Branin minimiser (4 decimal places), seeded sampling replay, feasibility filtering, finite Gaussian-process predictions, supported acquisitions, pending candidate exclusion, rejection of duplicate treatments/constant data/noise variance zero or nonfinite/insufficient samples, bounds and infeasible constraints, explicit batch-method refusal, and retention of absent factors as absent rather than numeric zero. All 12 passed in the local execution.

The unmerged BTO-002 validator and its 18 adverse mutations were inspected remotely and intentionally left unchanged; the local test environment lacked checked-out fixture files. The repository workflow is configured to execute the original BTO-002 validator and **an additional integration test against those real fixtures**. CI status must be checked on the final commit before claiming that integration gate passed.

## Mathematical cautions
1. A Gaussian observation likelihood is inappropriate without a justified transform/likelihood for proportion, contaminated or count outcomes. These objectives are **not** trained in this pilot.
2. The Gaussian process's predicted latent standard deviation is conditional on the selected model and constant noise assumption, not empirically calibrated biological uncertainty.
3. Duplicate x settings are currently rejected rather than pooled: valid independent vessel replicates can share treatments; the production model must support them with a statistical replicate design, blocking and explicit variance model.
4. No complete numerical posterior predictive checks, interval coverage, calibration curves or seed/hyperparameter sensitivity study were performed.
5. A finite Sobol candidate pool and random maximum-acquisition selection provide no global acquisition optimum guarantee. Nonconvexity and covariance numerical problems remain important.
6. All synthetic constraints here are deterministic and mathematical; no biological stochastic feasibility model or probability guarantee exists.
7. Exact byte-for-byte replay of a timestamped manifest is not guaranteed. Dataset digest uses BTO-002's provisional Python-only profile and should not be declared cross-language canonical.
8. The BTO-002 data example has two vessel replicates and optional factors absent from recipes; it cannot responsibly become a trained Gaussian-process matrix without independently approved encoding, unit and estimand choices.

## Gate status
A: adapter coded, real-fixture CI unverified. B: local narrow mathematical tests pass, advanced validation incomplete. C: synthetic deterministic feasibility tests pass. D: seeded replay locally passes, cross-runtime replay unverified. E: small comparable-budget baseline runs generated, no inference-grade statistics. F: source isolation maintained. G: science/laboratory approval not claimed.