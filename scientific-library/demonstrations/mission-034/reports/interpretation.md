# Mission 034 — Researcher Interpretation (synthetic demonstration)

> All data are synthetic and dimensionless. Nothing here is a laboratory recommendation.

1. **Experimental question.** Can a two-factor response surface be estimated from independently assigned culture vessels while accounting for preparation-batch and donor variation? (Demonstration objective only.)
2. **What was measured.** Per vessel, the mean of observed nested explant scores (dimensionless synthetic response, day 14). Explants are nested measurements, not replicates.
3. **Independent replicate.** The vessel (one randomized assignment). 89 of 90 vessels entered analysis; explant count never inflated n.
4. **Included.** 89 vessels with >=2 observed explants; 270 explants total, 1 correction applied (superseded value retained in audit).
5. **Excluded and why.** Vessel u1-1 (0 observed explants); explants: u0-0-e2(missing), u1-1-e0(missing), u1-1-e1(missing), u1-1-e2(missing), u2-2-e1(contaminated). Missing/contaminated values were never converted to zero.
6. **Model estimate.** BTO-006 crossed random-intercept REML (quadratic surface): beta=[1.1188, 0.5338, -0.1644, -0.1589, -0.2381, 0.2012]; SDs batch=0.1525, donor=0.1963, residual=0.0698 (generating truth: batch 0.35, donor 0.20, noise 0.08 — batch component underestimated in this finite sample; a real analysis would investigate, not hide, this).
7. **Uncertainty.** predict_new gives marginal intervals for a NEW batch+donor vessel; grouped leave-one-batch-out coverage = 0.876 at nominal 0.90 (6 folds ok). Intervals are model-based, calibration not established.
8. **Proposed next experiment (computational).** UCB grid adapter over predict_new: factors [1.0, 0.0], predicted mean 1.4937, latent SD 0.1150. It sits on the domain boundary — a warning sign for extrapolation-sensitive surfaces, not a discovered optimum treatment.
9. **What cannot be concluded.** Any biological efficacy, any real factor effect in named units, calibration for laboratory use, or that BTO-003 GP acquisition would agree (not composed — see limitations).
10. **Human approvals still required.** Tissue-culture scientist + independent statistician design review, safety review, rights/scientific review of any real definitions, and owner authorization — none asserted here.
