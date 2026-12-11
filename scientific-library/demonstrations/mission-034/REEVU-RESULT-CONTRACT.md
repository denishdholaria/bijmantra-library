# Mission 034 — Proposed REEVU Result Contract

Machine-readable proposal REEVU could eventually consume. One generated example: `reports/reevu-result-example.json` (from the actual run; grounded in `results.json`).

Required fields (all present in example):
`research_question`, `definitions{response_definition_class, external_identifier, approved_operational_term}`, `design_summary{independent_units, vessels_total, batches, donors, independent_unit}`, `input_snapshot{fixture_sha256}`, `model{module, version, beta, variance_sd}`, `analysis{grouped_coverage…, successful_folds}`, `uncertainty{estimand, calibration}`, `candidate_next_experiment{…}` (only when valid), `limitations[]`, `provenance{generator, environment}`, `required_human_approval[]`, `scientific_approval:false`.

Rules: narrative must cite computed values only; no invented citations; uncertainty must carry its estimand + calibration state; candidate proposals must carry the not-a-treatment warning; `scientific_approval:false` until a real governed review exists. This contract is a proposal — REEVU app not modified.
