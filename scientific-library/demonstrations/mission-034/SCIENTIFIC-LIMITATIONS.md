# Mission 034 — Scientific Limitations (explicit)

1. **Synthetic only.** Dimensionless factors/response; no biological efficacy, no laboratory treatment recommendation.
2. **Not composed:** BTO-003 GP acquisition assumes iid observations; crossed batch/donor dependence violates that. The demo therefore uses a disclosed grid-UCB adapter over BTO-006 `predict_new` — **not** validated GP/EI acquisition. A future hierarchical-GP composition needs its own design + tests (BTO-006 docs say the same).
3. **Model-form risk:** BTO-006 reference uses a quadratic fixed-effect surface; generating function matches that family by construction — real surfaces need flexibly modelled validation.
4. **Variance-component estimation:** batch SD estimated 0.1525 vs generating 0.35 in this finite sample (donor/residual close). Finite-sample variance-component uncertainty is real; grouped coverage (0.876 @ nominal 0.90, leave-one-batch-out) is a diagnostic, not calibration proof.
5. **Boundary proposal:** UCB candidate sits at factor corner [1.0, 0.0] — extrapolation/boundary-seeking warning, not an optimum claim.
6. **No nested-model:** explants aggregated to vessel means (policy ≥2 observed); within-vessel variance modelled only via jitter generation, not fitted. Longitudinal/repeated-measures designs unsupported.
7. **Identifiability guards reused, not relaxed:** BTO-006 `_design` enforces ≥24 vessels, ≥7 treatments, ≥3 batches/donors, treatment×batch crossing, full-rank design.
8. **Approvals absent:** tissue-culture scientist, independent statistician, safety review, terminology/rights review, owner authorization — all still required before any real use.
