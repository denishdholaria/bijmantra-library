# BTO-005 — Paired synthetic optimisation benchmark

**Evidence status:** Exploratory local experiment, **not** independent validation of the exact GitHub dependency. The local execution used a BTO-003 compatibility shim with matching imported domain/sampling/acquisition signatures. Source code for the BTO-005 model and tests is now on the isolated research branch. Run the repository command at the end to regenerate with exact BTO-003 code and its pinned packages.

## Design

- Scenarios: a dimensionless two-factor smooth quadratic maximum and a two-factor rough oscillatory response deliberately liable to model misspecification.
- Policies: seeded random, scrambled Sobol, Latin hypercube, and GP plug-in Expected Improvement (EI); the BTO-003 noisy acquisition is not treated as validated for replicated/correlated observations.
- Five seeds (11, 23, 37, 41, 53). Each policy shares the same initial 8 independently evaluated toy points and has 5 further single-vessel evaluations, for **13 independent vessels**. Outcomes use a common exogenous Gaussian noise stream by seed and evaluation ordinal (standard deviation 0.06), not separate per-policy continuing noise streams.
- Evaluation: best true mathematical function value observed (higher better), not best noisy value, and no claim about biological regeneration or formulation.
- Candidate pools may differ by method; there is no guarantee the numerical acquisition maximizer is globally optimal.

## Preliminary results from local compatibility-shim execution

| Policy | Smooth mean ± standard deviation | Rough mean ± standard deviation |
| --- | ---: | ---: |
| Random | 0.97442 ± 0.00743 | 0.77965 ± 0.15147 |
| Sobol | 0.98392 ± 0.01107 | 0.80782 ± 0.12234 |
| Latin hypercube | 0.97303 ± 0.00508 | 0.78210 ± 0.09963 |
| GP–EI | 0.99578 ± 0.00481 | 0.81547 ± 0.09742 |

**Heterogeneous outcome across seeds:** In the smooth scenario GP–EI did **worse** than Sobol for seed 41 (0.9873 versus 0.9924). In the rough scenario it did **worse** for seeds 37 (0.7030 versus 0.8569) and 41 (0.7572 versus 0.8569), and tied at seed 53 (0.9553). These adverse cases must not be erased by the overall mean. Five paired seeds do not justify significance claims.

## Limitation of the paired design

Common random numbers are aligned to the policy-independent **evaluation ordinal**, not to an identical latent biological vessel at every possible treatment. All methods have identical vessel budgets, same true function, and same initial design and noise draws, but select different later coordinates. This is a defensible variance-reduction *synthetic coupling* in the additive independent-noise model; it is **not** proof of equal realized biological batch conditions or a statistically meaningful paired trial. Dedicated donor/batch random-effects optimisation benchmarks have not been completed.

## Replicate-aware gap

The independent-vessel fitting suite supports genuine treatment repeats with known heterogeneous diagonal noise. The optimisation benchmark above tests **distinct-coordinate single-visit decisions** and does **not** benchmark the full value-of-replication acquisition tradeoff. It is deliberately limited, rather than hiding its absence.

## Verification and commands

Existing BTO-003 pinned dependencies: `scientific-library/bayesian-optimisation/prototype/requirements.txt`. In a checkout at BTO-005 head, from repository root:

```sh
python -m pip install -r scientific-library/bayesian-optimisation/prototype/requirements.txt
python scientific-library/bayesian-optimisation/validation/validate_bto002.py
python -m unittest discover -s scientific-library/bayesian-optimisation/tests -v
python scientific-library/bayesian-optimisation/prototype/run_bto005.py
```

The last command generates `bto005-results.json` under `prototype/`, including raw scenario-by-policy runs, calibration, version pins and limitations. **Exact BTO-003 integration commands above have not been executed by this mission via GitHub Actions.** Local 26-test results used a compatibility shim and must not be reported as upstream full integration success.

## Next benchmark requirements

Add more independently simulated campaign seeds and distinct biological variance regimes, paired policy sampling with genuine replicate decisions, explicit separate costs of new treatments versus confirmation/control, batch/donor-conditioned noise, leave-round-out validation, and confidence intervals from independent campaign-level experiments. Retain bad, tied and non-convergent cases.
