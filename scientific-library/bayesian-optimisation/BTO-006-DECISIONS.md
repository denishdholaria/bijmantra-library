# BTO-006 — Research decisions, unresolved approvals and next gate

| ID | Candidate decision | Status |
| --- | --- | --- |
| BTO6-D01 | Preserve independently randomized vessels as evaluation units; do not multiply explants/timepoints into fake replicates | Proposed, biological unit review pending |
| BTO6-D02 | Use crossed preparation-batch/donor random-intercept Gaussian restricted maximum likelihood only as a synthetic statistical baseline | Implemented research candidate; NOT approved for biology |
| BTO6-D03 | Keep estimated batch/donor/residual variances and model-based new-group predictive intervals separate from empirical calibration status | Implemented research candidate |
| BTO6-D04 | Implement only intercept-only independent-unit count and proportion likelihood diagnostics; hierarchical non-Gaussian fit remains unsupported | Implemented limited reference; scientific decision pending |
| BTO6-D05 | Fail closed on confounding, missing independent assignment identity, non-observed endpoints and failed numerical optimisation | Implemented within supported research assumptions |
| BTO6-D06 | Do not invoke hierarchical expected-improvement acquisition or issue real laboratory treatment recommendations | Blocked; explicit safe-design intent carries no dose or approval |
| BTO6-D07 | Use actual BTO-002/003/005 source and checksum assertions in dedicated GitHub Actions workflow | Implemented workflow; acceptance conditional on observed passing run |
| BTO6-D08 | Preserve stack, prepare controlled merge order, do not merge or rebase parallel branches | Adopted as mission conduct, not merge approval |
| BTO6-D09 | Defer production architecture, scientific-run ownership and REEVU authority until BTO-004 and designated human owners resolve open decisions | BLOCKED |

## Negative evidence register
- Prior BTO-005 shim-based batch-effect stress has reported approximately 6.3% coverage versus nominal 90%; not erased or upgraded to real-source evidence without the exact combined execution.
- BTO-006 local independent mathematical tests pass for bounded synthetic examples; a zero-batch-effect leave-group-out fold did not converge in the four-seed preliminary campaign set. Successful-fold calibration is not silently extrapolated to that missing fold.
- Even when hierarchical modelling improves held-out coverage relative to a misspecified ordinary-least-squares reference, the strong-batch regime can remain short of nominal coverage.
- Gaussian quadratic fixed effects do not validate Gaussian-process treatment functions, plant biological likelihoods or adaptive replication policies.
- Sparse, unbalanced, confounded or unknown-group experiments are not made identifiable by converged numerical optimisers.

## BTO-007 — first implementation authorisation gate
Do not start BTO-007 automatically. Required independent decisions: the plant scientist validates a real experimental unit and endpoint, statistician validates variance identification, estimand and grouped/chronological calibration, numerical reviewer validates exact upstream tests and sensitivity, curator/rights owner resolves candidate vocabulary and reuse, and architect/security owner resolves BTO-004 run ownership and isolation. The operator must explicitly authorize any implementation. Pending any critical decision, the correct conclusion is **RESEARCH ONLY / NOT READY FOR PRODUCTION OR LABORATORY USE**.


## Additional calibration limitation
In the same bounded synthetic scenarios, donor-group coverage can be materially below the nominal 90% target even when batch-group coverage improves. No calibration is authorized until both grouped estimands, replication and chronology are examined with enough independently randomized campaigns.
