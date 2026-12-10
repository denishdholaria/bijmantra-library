# BTO-005 — Predictive validation and failure interpretation

**Purpose:** Assess both predictive accuracy and **empirical predictive interval coverage** in an explicitly artificial experimental hierarchy. No real plant outcome is studied.

## Evaluation design

- Generator: \`synthetic_records(seed=11)\` uses 8 toy treatments, 3 independent vessel assignments per treatment, 2 nested explants and 2 repeated timepoints per vessel, plus batch/donor/block/round labels.
- True synthetic continuous response: \`1 − (x0−0.27)² − 1.8(x1−0.63)²\` plus batch shift, donor shift, and independent measurement error.
- Known heteroscedastic variance: \`0.0025 × (1+3*x0)\`; batch-effect standard deviations stressed at 0, 0.2 and 0.6. These numbers are **dimensionless toy constants**, not hormone concentrations or lab variability estimates.
- GroupShuffleSplit with \`unit_id\`, \`batch_id\`, \`donor_id\`. Split by groups, and assert no exact group identity appears in both training and testing.
- Predictive interval: Gaussian 90% interval using \`latent_std² + new_observation_variance\`, with nominal target 0.90. Report root mean squared error (RMSE), mean absolute error (MAE), mean log predictive density, fold success/failure and number of held-out predictions.
- Eight repeated grouped holdouts per scenario; these **reuse observations**, so their nominal counts are not eight independent experiments. No inferential confidence intervals or significance claims follow.

## Preliminary local demonstration (important verification limit)

The following are reproduced by a local execution of BTO-005 with a **local compatibility shim implementing BTO-003's imported domain/sampling/acquisition signatures**, not with the exact BTO-003 GitHub source file. The repository-runner is supplied to repeat the experiment against the exact pinned BTO-003 branch; that upstream integration execution has not yet been verified. Therefore treat the values below as **preliminary**, not accepted regression baselines.

| Synthetic batch shift SD | Vessel-out coverage / RMSE | Batch-out coverage / RMSE | Donor-out coverage / RMSE |
| --- | --- | --- | --- |
| 0.0 | 0.854 / 0.106 | 0.896 / 0.088 | 0.922 / 0.094 |
| 0.2 | 0.333 / 0.298 | 0.438 / 0.254 | 0.344 / 0.258 |
| 0.6 | 0.083 / 0.788 | 0.063 / 0.682 | 0.016 / 0.690 |

**Negative result:** When strong correlated batch effects are generated but the model assumes only independent vessel errors, the nominal 90% predictive interval can cover far less than 90% of held-out outcomes. This is evidence of misspecification in these specific artificial settings and blocks interpreting conditional GP uncertainty as a calibrated biological prediction interval.

## Holdout limitations and next numerical gate

- Current generator has one round; leave-round-out correctly refuses validation rather than creating a fake split.
- Leaving vessels out while keeping their other treatment replicates in training tests response prediction at *known* coordinates; leave-treatment-out is a different extrapolation question and remains open.
- Leave-batch/donor-out does not by itself estimate a hierarchical covariance or solve confounding.
- New unseen treatments are selected through a separate numerical benchmark, not this repeated-vessel calibration.
- Generated contaminated/missing responses are excluded **with a ledger**, but missing-not-at-random bias is not corrected; survival/contamination needs a separate likelihood and estimand.
- Add more independently simulated campaigns, treatment-level splits, round-level splits, posterior predictive reference distributions, sensitivity to kernel/hyperparameters and empirical coverage controls before any scientific deployment.

**Conclusion:** Predictive calibration is **not established** for actual tissue-culture experiments; BTO-005 provides a repeatable negative test demonstrating why batch effects matter.
