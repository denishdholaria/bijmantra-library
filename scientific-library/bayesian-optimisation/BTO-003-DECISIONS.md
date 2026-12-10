# BTO-003 — Decisions, provenance and BTO-004 gate

| ID | Question | Current evidence | Decision |
| --- | --- | --- | --- |
| BTO3-D01 | Pure Rust vs Ax/BoTorch vs scikit-learn | A local scikit-learn pilot was executable and numerically testable. No complete Ax/BoTorch/Rust comparison was executed. | Research-only scikit-learn prototype, production choice OPEN |
| BTO3-D02 | Independent unit and treatment encoding | BTO-002 example is two independently assigned vessels; omitted factors cannot be treated as zero. | Fail closed, review OPEN |
| BTO3-D03 | Likelihood and calibration | Normal/Gaussian response on continuous mathematical functions only. | Count/proportion/censoring extensions OPEN |
| BTO3-D04 | Constrained and batch proposals | Deterministic synthetic feasibility only; no stochastic model or qLogNEI/qLogNEHVI. | OPEN |
| BTO3-D05 | Replay and canonical digest | Fixed Python versions/seeds; upstream snapshot uses provisional JSON SHA-256. | Cross-language canonicalization OPEN |
| BTO3-D06 | Rust API, tenant/study security, REEVU | No runtime implementation or approvals. | BLOCKED pending architecture/security review |

## Evidence and user-supplied data prohibition
No real human/laboratory records were accessed. Prototypes are numerical only. Data adapters are bound to the checked-out BTO-002 validator and frozen synthetic fixture. No untrusted serialized models or caller-supplied code are executed. A source digest cannot substitute for authenticated study read permissions, observation correction provenance or independent scientific review.

## BTO-004 readiness assessment: **BLOCKED**
Mathematical research demonstrates a narrow feasibility proof, but does not establish production design or science readiness. Prior to AuMatiKaya scientific computation integration, independently approve: BTO-002 contract and independent unit/encoding; statistical study design/variance and contamination handling; stochastic constraint and batch acquisition policy; numerical calibration and posterior checks; an actual analysis-run owner (proposed ADR currently undecided); tenant/study authorization; resource quota/timeouts; runtime isolation and reproducibility; and scientist review of proposed experiment rounds. Retain separate, reviewed repository changes; do not merge BTO-003 as scientific approval.