# BTO-005 — Execution record and reproducibility gate

**Date:** 2026-12-10. **Scope:** Synthetic-only numerical research. No application integration or biological recommendation.

## Immutable evidence and scientific dependency

- Research branch base: BTO-003 `3a64fc8bc2268a1833b79dc331200754436a2610` (draft pull request #22).
- Candidate data foundation: BTO-002 `1d5666830cd1eecda03d473d0b574f9d86886e43` (draft pull request #19).
- Architecture gate: BTO-004 AuMatiKaya `490ad85bf1276afcdceca3de86b05d4de15650fb` (draft pull request #1).
- Source model under test: `prototype/bto005.py`, Git content-object Secure Hash Algorithm 1 (SHA-1) `3ba700257d59dd82aecef4e223dcc9ef61b537d1`. The locally tested file has **the same Git blob digest** as the committed remote source.
- Local execution used a minimal BTO-003 compatibility shim for the imported `Domain`, `candidates`, `acquisition` and `InvalidExperiment` interfaces. The complete original BTO-003 source and its 12/13 upstream tests were **not** executed in this local environment.

## Executed locally

```sh
cd /mnt/data/bto005_work
PYTHONWARNINGS=ignore python -m unittest test_bto005.py test_bto005_reference.py -q
PYTHONWARNINGS=ignore python run_bto005.py
git hash-object bto005.py
```

- Environment: Python 3.13.5, NumPy (Numerical Python) 2.3.5, SciPy (Scientific Python library) 1.17.0, scikit-learn 1.8.0.
- Result: **26/26 local tests passed**, no reported failures, 0.441 seconds on the repeated final local run.
- Numerical reference: positive-definite fixed Matérn-5/2 kernel with repeated factor coordinates and known diagonal observation variances; direct linear algebra agrees with a scikit-learn regressor to absolute and relative tolerance `1e-9`.
- Generator/runner: **40 toy policy-runs** = 2 scenarios × 5 seeds × 4 methods, 13 independent evaluations per run, and **9 grouped calibration cases** = 3 synthetic batch-effect settings × 3 holdout groups. Computed output was JSON with finite metrics.
- Repeated identity, contaminated/missing/censored status policy, treatment–batch confounding, known-noise extremes, incomplete endpoint and nested-explant pseudo-replication receive explicit tests.
- Main negative finding: 90% nominal batch-out interval coverage fell from ~0.896 (zero batch effect) to ~0.063 (batch-effect standard deviation 0.6), because shared batch variation is not represented in the fitted covariance. These numbers are a toy stress result with repeated correlated validation splits, **not** a general confidence estimate.

## Required exact upstream reproduction (not executed here)

Run from checkout root, with exact BTO-003 source available at the dependency branch:

```sh
python -m pip install -r scientific-library/bayesian-optimisation/prototype/requirements.txt
python scientific-library/bayesian-optimisation/validation/validate_bto002.py
python -m unittest discover -s scientific-library/bayesian-optimisation/tests -v
python scientific-library/bayesian-optimisation/prototype/run_bto005.py
```

The repository runner writes `scientific-library/bayesian-optimisation/prototype/bto005-results.json`; compare actual generated output to the **explicitly preliminary shim-based** file `validation/bto005-preliminary-local-results.json` before pinning baselines. The existing BTO-003 continuous integration workflow targets BTO-003 branches / BTO-002 pull requests and does **not** automatically establish a passing BTO-005 branch check. No new workflow outside the isolated scientific-library research area has been added.

## Verification still required

1. Execute the exact BTO-002 validator and BTO-003 plus BTO-005 tests on the combined pinned BTO-005 branch with Python 3.11 and pinned dependencies.
2. Independently validate the entire fitted-GP optimization process, not only fixed-kernel algebra.
3. Add hierarchical batch/donor effects, credible variance estimation, leave-round-out partitions and repeated-treatment acquisition evaluation.
4. Review scientific independent-unit and estimand choices with a plant tissue-culture scientist and statistician.
5. Review security, architecture, source rights and operator approval before any AuMatiKaya implementation.

**Readiness:** Conditional for **disconnected synthetic numerical investigation** only. Blocked for scientifically valid plant tissue-culture inference or integration into application/laboratory workflow.
