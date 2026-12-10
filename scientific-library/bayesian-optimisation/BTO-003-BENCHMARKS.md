# BTO-003 — Synthetic benchmarks and executed pilot evidence

Run from repository root after installing the separate pinned requirements:
```sh
python scientific-library/bayesian-optimisation/validation/validate_bto002.py
python -m unittest discover -s scientific-library/bayesian-optimisation/tests -v
cd scientific-library/bayesian-optimisation/prototype
python run_benchmarks.py
```
The script emits `bto003-results.json` locally (not a lab record). All 30 policy-runs use two functions × three independent seeds (11,23,37) × five methods, 6 common initial design points + 5 additional evaluations per method, Gaussian noise standard deviation 0.02. Each method uses an identical 11-evaluation budget and same feasible domain. The Branin objective is **negative Branin** to convert minimisation to maximisation; known Branin minimum ≈0.397887. The constrained-bowl objective is a fully artificial smooth surface on 0≤x,y≤1, x+y≤1. Numerical coordinate names are not medium components.

## Local execution, 2026-12-10
Local environment Python, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0; 12 local numerical tests passed (the repository CI test additionally checks original BTO-002 fixture adapter). Preliminary aggregate of *best true synthetic objective* (larger is better), mean over three seeds:

| Policy | Branin | Constrained bowl |
| --- | ---: | ---: |
| Random | -11.41886 | 0.98507 |
| Sobol | -11.29340 | 0.98376 |
| Latin hypercube | -6.34495 | 0.98347 |
| Plug-in EI | -1.16435 | 0.98659 |
| UCB | -2.12859 | 0.99291 |

Constraint violations: zero in all 30 recorded policy-runs. These tiny benchmarks are exploratory and not statistical evidence that one method is generally superior. Results may differ by hardware, floating-point libraries or fitted hyperparameters.

**Known comparative flaw needing correction before independent statistical publication:** after the shared initial points, noisy evaluations are sampled from a per-policy continuing pseudorandom stream. Noise distributions and variance are identical, but noise realisations are not paired by candidate evaluation across policies. No inference about significant policy differences, calibration, simple/cumulative regret distributions or wall-clock runtime is justified. Additional larger-seed and adversarial studies remain open.

Other mathematical benchmarks (Hartmann, count/proportion likelihood, synthetic batch effects and multiobjective fronts) are not implemented in this prototype.
**Noise scaling correction:** The fitting routine expresses the supplied physical response-noise variance on the normalised output scale before passing it to the Gaussian-process regressor. The values above are from the re-executed corrected code.
