# BTO-006 — Predictive uncertainty and adverse calibration evidence

## Historical negative control
BTO-005's **shim-based preliminary** synthetic experiment reported approximately 6.3% batch-group-held-out coverage for nominal 90% intervals at preparation-batch standard deviation 0.6. The original BTO-005 source and actual BTO-003 dependency must be exercised together before treating this historical result as independently reproduced. The BTO-006 exact-source test is designed to preserve and inspect this negative control.

## New bounded research protocol
The hierarchical reference is compared with an independent-vessel ordinary-least-squares (OLS) quadratic negative control under leave-one-preparation-batch-out holdout. Folds cannot share a held-out batch. Both methods get the same training/validation units. The mixed-effects predictive estimand is **new preparation batch AND new donor**, so it can be conservative where a donor appears in training. Nominal 90% coverage is measured separately from root-mean-square prediction error and mean logarithmic predictive density.

In one *local synthetic-only* pre-GitHub-run benchmark: 10 treatments, nine independent vessels per treatment (90 vessels), six batches, five donors, four campaign seeds per batch regime.

| True batch-effect standard deviation | Hierarchical average held-out coverage (successful folds) | Naive OLS average held-out coverage | Convergence |
| --- | ---: | ---: | --- |
| 0.00 | 0.9644 | 0.9056 | One hierarchical fold failed; average excludes that fold |
| 0.35 | 0.9000 | 0.8583 | All reported hierarchical folds succeeded |
| 0.60 | 0.8556 | 0.8083 | All reported hierarchical folds succeeded |

These are descriptive numbers from four synthetic seeds, not independent biological validation or a confidence interval for real experiments. At strong batch variance, both approaches can remain inadequately calibrated. This benchmark **does not show universal superiority** of a hierarchical model. The failed numerical fold, its cause and the successful-fold-only summary must remain visible; never substitute a zero-error fold or drop the failure without a trace.

## Missing gates
The existing BTO-005 grouped calibration can repeat group splits with overlapping training sets; such folds are not independent study replications. New donor-group holdouts, chronological incubation-round holdouts, sensitivity to variance estimation, independent campaign-level uncertainty intervals, and simultaneous batch/donor novel-group predictions are required. Predictions must be calibrated to the scientifically chosen latent-treatment versus next-vessel estimand. Hierarchical Expected Improvement acquisition remains blocked.


## Donor-group stress control
The initial local implementation also supports leave-one-donor-group-out diagnostics, separately from the preparation-batch holdouts. Using the same four seed campaigns per batch regime, the *synthetic exploratory* mean donor-group coverage for nominal 90% new-batch/new-donor prediction was approximately **0.8000** (batch standard deviation 0), **0.8917** (0.35) and **0.9167** (0.60). All five donor folds per seed completed in this local evaluation. These contrasting results are further evidence that calibration depends on both grouping and predictive estimand. The new benchmark runner records donor-fold results explicitly; actual GitHub workflow evidence must be refreshed after this amendment.
