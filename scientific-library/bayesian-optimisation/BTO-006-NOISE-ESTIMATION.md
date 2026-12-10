# BTO-006 — Unknown, correlated and heterogeneous noise

**Status: research candidate.** Earlier BTO-005 used *known*, positive vessel-specific observation noise. That assumption does not transfer to real biological experiments.

## What is implemented
The BTO-006 continuous reference estimates three unknown Gaussian variance components: independent-vessel residual, shared preparation-batch intercept and shared donor intercept. A restricted maximum-likelihood objective is evaluated with a full covariance matrix. Covariance parameters are constrained positive by log parameterization with finite optimizer bounds; estimates at bounds must be treated as potentially weakly identified and investigated, not accepted as exact zeros or truths.

Different batches and donors need repeated, crossed assignment across treatments to separate their contributions from the treatment response. Multiple reads of one culture vessel do not contribute independent residual replicates. Separate independent preparations and donor sources are necessary to identify their respective variance effects.

## What is not supported
Treatment-dependent residual variances, unknown measurement repeatability decomposition, random incubation-run effects, serial correlation, crossed-by-nested complex structures, robust heavy-tailed noise and measurement-error-in-variables are not fitted. A single vessel's repeated readings cannot identify independent-vessel variance. Positive numeric parameter estimates do not imply scientific identifiability.

BTO-006's count and proportion functions implement intercept-only independent-unit likelihood comparisons. Their dispersion or concentration estimates do **not** estimate mixed-effects variance or laboratory variability.

## Numerical safeguards
Input must have unique unit and assignment identifiers, observed finite outcomes, declared group identities and sufficient treatment/batch crossing. Singular fixed-effect designs and unconverged optimization are classified rather than silently repaired. Prediction beyond the normalized numerical factor range is rejected. Regularization is limited to finite parameter bounds; numerical controls are documented in prototype/bto006.py. No imputed replicates, estimated noise as known ground truth, or false certainty is allowed.

## Research gap
Future validation must compare optimized estimates to known generating variance across many independent campaigns and unbalanced/weakly identified designs; inspect boundary estimates and optimizer sensitivity; and model treatment-heteroscedastic residual noise before any general-purpose Gaussian-process acquisition is authorized.
