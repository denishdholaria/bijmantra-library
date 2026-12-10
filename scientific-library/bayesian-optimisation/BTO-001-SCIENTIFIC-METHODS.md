# BTO-001 — Tissue-culture science and optimization methods

**Status:** Methods for candidate research; no validated performance claim or recommended species-specific media formulation.

## Pilot definition: deliberately narrow

Select one species and genotype (or declared stratification), one explant type, one fixed protocol stage, one basal medium revision, and two or three continuous adjustable factors. Consider plant growth regulators (auxins, cytokinins), sucrose, mineral fractions, pH (potential of hydrogen), gelling agent, vessel atmosphere, photoperiod and temperature as a **catalogue of possible variables**, not an invitation to optimize all at once. Plant growth regulator identities must be represented as categorical identities with units and compatibility rules, not treated as interchangeable numeric concentrations. Biological/genotype and lab-batch conditions are recorded regardless of whether they are allowed as decision variables.

Pilot primary estimand might be the expected number of viable shoots per independently randomized vessel by an agreed observation day, or the probability of a regeneration success per eligible explant. These imply different likelihoods, denominators, censoring and unit-of-analysis requirements. A scientist and statistician must choose exactly one primary estimand and define contamination treatment before fitting.

Secondary outcomes: survival, viable shoots per explant, rooting, hyperhydricity, contamination incidence, regeneration latency, quality grade, time and consumable cost. Keep each response's sampled population, scale, follow-up window, missingness and desirability direction explicit. For latency, capture right-censoring instead of using a false duration. For contamination, a failed vessel is not simply a missing favorable observation.

## Experimental design and biological independence

The experimental unit is the smallest unit independently assigned a treatment. It may be a vessel for shared medium; explants inside it are often clustered subsamples. A media preparation batch can induce correlated outcomes across vessels. Use **independent vessels and independent preparation events** across randomised blocks to identify treatment effects. Recording five explants in the same vessel is not necessarily five independent biological replicates. Store vessel and donor lineages, batch, rack/position, technician, incubation run and observation day.

Plan contemporaneous standard-medium controls every experimental wave; randomize treatment-to-vessel placement and allocate controls across blocks; blind image scorers where possible. Preserve a full randomization manifest with a reproducible random seed, execution timestamp, and version; manually changed assignments are separately audited. Predefine exclusion rules *before* observing responses; distinguish protocol deviation, missing measurement, contamination and biologically valid zero response. The statistical analysis should account for vessel clustering/batch effects by aggregation or a reviewed hierarchical model, rather than increasing apparent sample size using explant-level pseudo-replicates. Reference: https://doi.org/10.1093/jxb/erab268 and https://www.nist.gov/programs-projects/nistsematech-engineering-statistics-handbook .

## Initial design and fair comparison

Before adaptive recommendations, start with an appropriate space-filling design (for example scrambled Sobol or Latin hypercube for continuous domains) plus fixed reference controls, subject to mixing feasibility and blocked replication. Where 2–3 continuous factors and a smooth local response are plausible, compare a factorial/central-composite or response-surface design. Random/space-filling policies, fixed factorial designs, and response-surface methodology (RSM) are serious alternatives; Bayesian optimisation is not automatically superior.

For an audit-grade comparison, equalize independent experimental treatment budget, number of vessels, elapsed culture time, baseline observations and stopping opportunity. Evaluate across multiple simulated functions, bootstrapped empirical datasets and prospective independent lab runs; report paired outcomes and uncertainty. Retrospective replay must respect chronological availability, including pending long-duration responses and changes in medium preparation.

Reference plant RSM example: https://pmc.ncbi.nlm.nih.gov/articles/PMC11644219/ . Plant tissue-culture multi-objective alternatives in ADAM: https://pmc.ncbi.nlm.nih.gov/articles/PMC13130802/ .

## Candidate statistical workflow

1. Specify typed search domain: continuous concentrations, bounded integers, categories and conditionally active parameters; enforce total concentration, ingredient compatibility, solubility, cost, forbidden mixtures and handling limits.
2. Normalize independent factors; preserve original laboratory units and source recipes. Encode categories carefully; one-hot or specialized categorical kernels must be justified and compared.
3. Prepare a training snapshot with blocked design metadata, response transformations, variance estimates and missingness indicators. Do not compute per-observation standard error from clustered pseudo-replicates.
4. Fit a Gaussian process (GP) surrogate with calibrated observation noise or explicitly compare non-GP models if data characteristics warrant. Small-data uncertainty requires posterior predictive checks and sensitivity analysis; avoid treating a model's credible interval as empirically calibrated without validation.
5. Candidate acquisition: for noisy single-objective batch suggestions evaluate qLogNoisyExpectedImprovement (qLogNEI), which BoTorch currently recommends over the original qNoisyExpectedImprovement for improved numerical behavior. Include known feasible baseline and pending experiments. For constraints, distinguish deterministic recipe rules from stochastic biological response thresholds. For multi-objective extensions, consider qLogNoisyExpectedHypervolumeImprovement after objective review.
6. Enforce recipe feasibility **before** human review. Deduplicate within design resolution, prevent extrapolation beyond agreed safe bounds, and attach a predicted effect, uncertainty and constraint feasibility score.
7. Scientist approves or rejects each candidate with reason. Rejected candidates are never silently launched; accepted ones are newly randomized and tracked.
8. Refit only on observations actually available at the cutoff, with immutable versioning, deterministic seeds where applicable, saved environment/library versions, and hardware/numerical tolerance notes.

**Caution:** A standard single-output Gaussian process with homoscedastic Gaussian likelihood may be unsuitable for zero-inflated regeneration counts, severe contamination, categorical high-dimensional recipes or heterogeneous genotype effects. Compare likelihood/transform and robust models before making inferential promises.

Method references: https://botorch.readthedocs.io/en/stable/acquisition.html ; https://botorch.readthedocs.io/en/stable/optim.html ; https://botorch.org/docs/next/tutorials/closed_loop_botorch_only ; https://ax.dev/docs/experiment/ .

## Appropriateness decision

Use closed-loop Bayesian optimisation when independent assays are expensive or slow, one can choose the next experimental conditions, measurements arrive in several waves, and plausible factor ranges can be defined with meaningful prior evidence. Use ordinary randomized designs for causal estimation of a handful of treatment effects, RSM for simple smooth low-dimensional regions, and random/space-filling design when data are too sparse or mixed-factor modeling is unstable. For large unstructured historical-only datasets, offline modelling does not itself constitute closed-loop optimisation.

Research precedent: 2025 iterative cell-culture medium optimisation illustrates method feasibility in a **different biological system**, not a transferable plant-regeneration effect size: https://pmc.ncbi.nlm.nih.gov/articles/PMC12218302/ . A 2026 study compares optimization methods on cell-culture datasets, but benchmark outcomes are not prospective tissue-culture proof: https://pmc.ncbi.nlm.nih.gov/articles/PMC13529365/ .

## Pre-registered stopping and scientific success gates

Stop at an agreed independent vessel budget, culture time, or repeated absence of credible improvement; stop earlier for contamination/quality hazards or model failure. Do not optimize until minimum independently replicated control variance and assay stability can be estimated.

Primary success: on separately executed prospective batches, the recommended treatment improves the prespecified estimand relative to a contemporaneous standard-medium control and the budget-matched baseline under an analysis that respects vessel/batch clustering. Report absolute response, uncertainty intervals, variation across donors/genotypes, safety/quality adverse outcomes, economic efficiency and failure-to-improve cases. Model convergence alone is **not** biological validation.

Every numerical threshold, acquisition choice, replicate count, objective and outcome definition in BTO-001 is an **illustrative proposal** until reviewed; do not use it as a laboratory prescription.
