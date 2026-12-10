# BTO-006 — Continuous, count and proportion outcome tracks

**Scientific approval: none.** These are bounded synthetic mathematics, not universal tissue-culture endpoint rules.

| Family | Implemented reference | Unsupported inference |
| --- | --- | --- |
| Continuous | Gaussian crossed batch/donor random-intercept restricted-maximum-likelihood model, marginal new-vessel intervals | Empirical biological calibration, heteroscedastic effects, nonlinear learned GP |
| Count | Independent-unit intercept-only Poisson and negative-binomial log likelihood; positive exposure retained | Hierarchical count prediction, zero-inflation fitting, treatment response |
| Proportion | Independent-unit intercept-only binomial and beta-binomial log likelihood; numerator and eligible denominator preserved | Hierarchical binomial prediction, unmeasured contamination status assignment |

The count interface requires finite nonnegative integer counts, positive exposure and at least five observed independent-unit records. It estimates a pooled rate and examines observed versus Poisson-predicted zero fractions; it does not silently infer a zero-inflated mechanism. Negative-binomial dispersion is a bounded numerical likelihood estimate, not a latent biological variance parameter.

The proportion interface requires integer eligible denominators strictly greater than zero and numerators within the eligible population. Success and failure counts remain explicit. Degenerate all-zero/all-one probabilities are classified as unsupported for the current common-probability numerical reference rather than hidden behind arbitrary smoothing. Beta-binomial concentration is a comparison baseline only.

Contaminated, missing, censored or competing-risk endpoints require an approved separate observation/missingness policy and are not recoded as successes or failures. BTO-002 semantics are not modified. Count families and proportion families have independently checked reference log likelihoods against SciPy distribution evaluations where applicable. A larger log likelihood within this small toy sample does not establish that a biological likelihood is appropriate.

Ordinal quality scores, censored time to regeneration, correlated counts, missing-not-at-random contamination and joint longitudinal outcomes remain unimplemented research tracks.
