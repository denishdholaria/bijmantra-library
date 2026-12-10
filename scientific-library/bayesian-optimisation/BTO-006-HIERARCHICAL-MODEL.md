# BTO-006 — Hierarchical continuous-response reference

**Status: bounded synthetic mathematical research; NOT a laboratory or scientific approval.**

## Biological unit and estimand
One independently assigned, randomized culture vessel contributes one prespecified terminal continuous response. Multiple explants, observations and assays belonging to the same vessel cannot be treated as independent replicates. Preparation-batch and donor identifiers are carried independently; the reference design intentionally crosses treatments, batches and donors. Incubation run and time effects are *not fitted*: their dependence remains unvalidated.

The restricted model is:

y_i = f(x_i; beta) + u_batch(i) + v_donor(i) + epsilon_i

where f is an intercept plus two normalized numerical factors, their squares and interaction; the two group intercepts are independent zero-mean Gaussian variables with separate variance components; and epsilon_i is independent Gaussian vessel residual variance. All variables and responses are dimensionless synthetic constructs, NOT medium ingredients, hormone doses, biological measurements or protocols.

The covariance is C_ij = s_batch^2 I[same batch] + s_donor^2 I[same donor] + s_residual^2 I[i=j]. There is no diagonal-only substitution and no assumption that shared-batch vessels are independent. Covariance is factored by Cholesky decomposition; fixed effects use generalized least squares. Non-negative variance components are numerically parameterized on logarithmic scales, and three components are estimated by restricted maximum likelihood. A positive numeric estimate does *not* establish that a variance component is biologically identifiable.

## Supported mathematical interface
The additive candidate module is prototype/bto006.py, version bto006-research-0.1.0. fit_hierarchical returns fixed effects, fixed-effect covariance and three estimated variances. predict_new returns **marginal new-vessel, new-batch, new-donor** mean, latent-function uncertainty and total future-observation uncertainty separately. It does not estimate conditional random effects for previously observed groups. The latter matters because donor identity can recur between training and test folds; a new-donor predictive distribution is then deliberately conservative, not a correctly conditioned donor-specific interval.

The tests independently check generalized least squares and restricted-likelihood algebra against direct inverse-matrix calculations, covariance positive-definiteness, distinct independent unit identities and prediction uncertainty decomposition.

## Explicit limitations
This is a parametric quadratic mixed-effects reference, **not** a hierarchical Gaussian-process implementation. A Gaussian process (GP) with treatment-response kernel plus batch/donor kernels remains an exploratory candidate, not a supported predictive interface. There is no validated length-scale/kernel selection, heteroscedastic residual model, repeated-measures model, nested explant model or statistically defensible claim of variance recovery from few independent groups. No experimental control has been randomized by this software. Model selection, uncertainty calibration and laboratory efficacy remain independent gates.


## Hierarchical Gaussian-process candidate — mathematical investigation only
A prospective *separate* GP treatment-response term could use covariance

K_ij = k_Matern-5/2(x_i,x_j) + s_batch^2 I[batch_i=batch_j] + s_donor^2 I[donor_i=donor_j] + s_residual^2 I[i=j].

The treatment kernel captures smooth latent response similarity; the batch and donor kernels encode observational correlation. Predictive uncertainty for a new batch/donor differs from a future vessel in an already observed group. Kernel amplitude, treatment length scales, random-effect variances and treatment noise can be weakly confounded, especially where treatments do not cross batches. Gaussian-process hyperparameters have **not** been fitted or independently validated for this candidate; BTO-006 therefore deliberately restricts the executable reference to a quadratic mixed-effects baseline, and rejects GP-based acquisition claims.
