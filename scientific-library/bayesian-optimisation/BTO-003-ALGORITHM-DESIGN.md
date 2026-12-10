# BTO-003 — Algorithm design and scientific boundary

**Research prototype only.** Based on unmerged BTO-002 PR #19, SHA `1d5666830cd1eecda03d473d0b574f9d86886e43`. Neither the scientific foundation nor tissue-culture vocabulary has been approved. Synthetic mathematical objectives are NOT prescriptions.

## Implemented
- Independent seeded feasible random, scrambled Sobol and Latin hypercube baseline candidate generators.
- Single-step Gaussian process using a Matérn 5/2 kernel, standardised numeric factor coordinates, known homoscedastic positive observation-noise variance and normalised outputs; optimisation convergence warnings and log marginal likelihood recorded.
- Plug-in Expected Improvement (EI), Upper Confidence Bound (UCB), Monte Carlo joint-posterior Noisy Expected Improvement (NEI) for one candidate; no logarithmic batch implementation.
- Explicit bounds and an optional **dimensionless synthetic sum constraint**; rejected points never become suggestions.
- Candidate exclusion for completed and pending numerical settings and fail-closed errors for duplicate settings, invalid bounds, nonfinite values, insufficient observations, constant outcomes, unsupported methods and unsupported batch sizes.
- BTO-002 fixture adapter consumes only schema- and semantics-validated pinned snapshots. Each independent vessel is one row; missing factors remain null rather than coerced to zero. Two-vessel example is **not** model-ready.

## Library decision
This proof-of-concept uses scikit-learn, NumPy and SciPy because the environment allows numerical testing without installing a large tensor stack. Ax (Adaptive Experimentation Platform) and BoTorch (Bayesian Optimisation in PyTorch) remain **unassessed library candidates** for a future extended pilot; no proof of their current reliability, integration, licence suitability or version compatibility is asserted. Direct BoTorch might offer richer constraint-aware and batch acquisition control; Ax may add experiment-management conveniences at the cost of more framework coupling. Pure Rust might reduce runtime diversity but would require independently checked Gaussian-process gradients, likelihoods, numerical tolerances and acquisition optimisers. None was adopted for the production Rust application.

## Explicitly unsupported
Multi-objective hypervolume optimisation and qLogNEI/qLogNEHVI; real categorical/mixed kernels; batch proposals; stochastic biological safety constraints; heterogeneous or correlated vessel/batch noise; full hierarchical effects; per-measurement count/proportion likelihoods; censored responses; posterior calibration validation; strict acquisition global optimum guarantees; arbitrary recipes and scientific dose generation. Do not reinterpret these omissions as completed requirements.

The optimizer never writes observations, creates datasets, executes untrusted serialized objects, controls experiment allocation or approves science. No external repository, runtime or database is touched.