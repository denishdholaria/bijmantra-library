# BTO-005 — Replicate-aware modelling and method selection

## Restricted implemented model

\`prototype/bto005.py\` fits a Matérn-5/2 Gaussian-process (GP, Gaussian Process) surrogate to a single continuous **synthetic** vessel endpoint. Independent vessel responses may share identical treatment coordinates. Every vessel retains its own unit identity, response and **known positive observation-noise variance**, supplied as the diagonal \`alpha\` vector to scikit-learn's Gaussian-process regressor.

With training response variance \`s²\` and \`normalize_y=True\`, pass \`alpha_i = original_variance_i / s²\` so noise is correctly expressed in the normalized output units. This explicitly preserves the BTO-003 noise-scale correction. A positive diagonal noise term regularizes repeated treatment coordinates; no arbitrary hidden jitter is injected. The fitted kernel and warning list are emitted in diagnostics.

### Alternative methods evaluated

- **A: Individual independent-vessel rows — implemented.** Retain every true independently assigned vessel response at the same factor coordinates. Preserves replicate information, provided the stated independence and known variance assumptions are defensible.
- **B: Treatment-mean aggregation — documented only.** Aggregation would require proof that contributing vessels are exchangeable under the estimand, appropriate independent-unit sample size and variance of the mean, and no unmodeled correlated batch/donor effects. We do not silently aggregate.
- **C: Mixed-effects/hierarchical batch/donor model — not implemented.** Shared batch and donor shifts are present in the generator to expose misspecification. Current fit does not include batch/donor covariance. This **blocks** biological predictive-interval claims and can cause severe undercoverage.

## Model output semantics

\`predict\` returns \`latent_mean\` and \`latent_std\` for the estimated underlying response surface, plus \`future_observation_std = sqrt(latent_std² + known_new_observation_variance)\` where valid. These are **conditional on model/known-noise assumptions**, not empirically calibrated biological uncertainty. Repeated settings make the kernel matrix noninvertible in a zero-noise limit; zero/nonfinite declared noise and ill-identified response designs fail closed.

The Gaussian likelihood is not a substitute for the appropriate binary, count, binomial, beta-binomial, ordinal or censored-event likelihood.

## Sampling and candidates

\`propose_action\` distinguishes \`explore\`, \`replicate_existing\`, \`confirm_best\`, and \`control\`. A **new unit identity is required for every action**, and previously assigned identities are rejected; a repeated factor vector with a fresh independently assigned vessel is not an accidental duplicate job.

- \`explore\`: plug-in single-candidate Expected Improvement on unobserved numerical coordinates. **Not** exact noisy Expected Improvement or uncertainty-aware replication allocation.
- \`replicate_existing\`: simple design heuristic that repeats the least replicated treatment.
- \`confirm_best\`: repeats the current observed treatment mean leader; selection bias remains possible.
- \`control\`: repeats the explicitly named existing control treatment.
- The last three are **not** acquisition-optimal Bayesian decisions. Modelled batch correlation, estimated noise, the value of information from replicates and scientifically approved physical feasibility remain unimplemented.

All outputs are \`synthetic-design-proposal-only\`, with \`scientific_approval: false\`. No worker, real recipe, experiment allocation, instrument control or human-approval mechanism is present.

## Numerical reference

\`tests/test_bto005_reference.py\` independently computes \`K_*X (K_XX + diag(v))^-1 y\` for repeated coordinates and heterogeneous positive noise, comparing it against a fixed-kernel scikit-learn regressor within absolute and relative tolerances of 1e-9. This reference checks the covariance algebra for a **fixed kernel**, not the correctness of fitted hyperparameters or scientific calibration.

## Model selection gate

Research support is restricted to continuous, dimensionless synthetic objectives with known independent noise. Strong batch effects, unknown noise, biological endpoints, categorical factors, invalid replicates, batch-level randomization and incomplete protocols remain unsupported. Passing a fitting test is not approval of the model's assumptions.
