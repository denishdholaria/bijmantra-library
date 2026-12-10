# BTO-006 — Numerical evidence and reproducible benchmark procedure

**Evidence status: local bounded synthetic tests passed; exact combined upstream GitHub Actions evidence pending confirmation.**

## Frozen dependency references
- Scientific Library Foundation PR #1: head 4461e24e43eaa96678999a488586fb99f3ba7460.
- BTO-001 PR #18: head ea30fe621ab5d015252aee12e9bdbaecd3202acc.
- BTO-002 PR #19: head 1d5666830cd1eecda03d473d0b574f9d86886e43.
- BTO-003 PR #22: head 3a64fc8bc2268a1833b79dc331200754436a2610.
- BTO-005 PR #28: head 8a3c9ed81a4adc4090592b7d8eebec0d7974f032.

The exact files bto003.py, bto005.py and validate_bto002.py have pinned Git object digests in tests/test_bto006_integration.py. This check deliberately fails on unreconciled upstream modifications. Unlike the previous BTO-005 shim-based run, the workflow imports the actual sources in their repository paths. This must be *observed passing* before Gate A is satisfied.

## Execution recipe from the BTO-006 branch
1. Install the exact dependencies from prototype/requirements.txt (NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0 and associated pinned packages).
2. Execute validation/validate_bto002.py against its actual fixture/schema files.
3. Execute Python unittest discovery over the scientific-library/bayesian-optimisation/tests directory, including BTO-003, BTO-005 and BTO-006 tests.
4. Run prototype/run_bto005.py with the actual BTO-003 imports.
5. Run prototype/run_bto006.py. Machine-readable data is written to prototype/bto006-results.json; GitHub Actions retains both BTO-005 and BTO-006 generated files as a synthetic evidence artifact.

The source contains no network calls, external data access or run-time file deserialization. The workflow constrains BLAS (Basic Linear Algebra Subprograms) threads to one for reproducibility. Exact numerical floats remain dependent on versions and computing platform. The result digest is Python's sorted-key JavaScript Object Notation serialization profile, NOT an accepted cross-runtime canonicalization.

## Experimental accounting
BTO-006 scenarios: true preparation-batch standard deviation 0, 0.35 and 0.60; donor standard deviation 0.20; independent-vessel residual standard deviation 0.08; seeds 11, 23, 33 and 41; 10 treatment settings × nine vessel evaluations = 90 independent vessels per simulated campaign. Each method evaluates identical held-out batches, and each policy has identical vessel counts. Methods are the restricted hierarchical Gaussian mixed-effects reference and a deliberately batch-misspecified quadratic OLS baseline.

Outputs per group: vessel count, observed nominal 90% coverage, root-mean-square error, mean log predictive density and fitted variance components (hierarchical only). Coverage is *not* independently calibrated; in-sample confidence and prospective scientific validity are not claimed. One zero-batch-effect fold in the local run failed numerical convergence and remains recorded rather than being silently dropped. Reported mean hierarchical coverage averages over successful folds only and must never be compared as if it included the failed unit group.

## Scope boundaries
BTO-005's toy random/Sobol/Latin-hypercube/Expected-Improvement policies are replayed only as the upstream regression benchmark. No calibrated hierarchical acquisition or comparative value-of-replication policy has been implemented; equal-budget sequential optimisation claims remain unsupported. Count/proportion likelihoods are checked mathematically, not compared for biological predictive performance. A hierarchical Gaussian process and independent campaign-bootstrap uncertainty remain future work.


## Independent donor-group sensitivity (candidate amendment)
The runner also evaluates leave-one-donor-group-out calibration for each of the same 12 simulated campaigns, reporting donor-specific fold failures and successful-fold coverage separately from batch holdouts. This is an additional sensitivity check, **not** a fully crossed new-batch/new-donor holdout because preparation batches can recur across training and donor-held-out validation folds. Do not interpret donor and batch holdouts as independent campaigns or as evidence for deployment.
