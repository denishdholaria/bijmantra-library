# BTO-003 — Proposed versioned integration boundary (NOT adopted)

**Contract status:** proposed `bto003-research-0.1.0`. Immutable research inputs/outputs; no endpoint, worker, table, database or deployment implemented.

## Request proposal
```json
{
  "interface_version": "bto003-research-0.1.0",
  "mode": "synthetic-research-only",
  "snapshot": {"id": "bto-snapshot-demo", "revision": 1, "bundle_contract_version": "0.1.0", "hash_profile": "bto-python-json-v0.1", "records_sha256": "from-snapshot"},
  "objective": {"direction": "maximise", "variable_ref": {"id": "bto-var-regeneration", "revision": 1}, "time": 28, "transform": "identity"},
  "domain": {"factor_ids": ["numeric-synthetic-x0", "numeric-synthetic-x1"], "lower": [0,0], "upper": [1,1], "deterministic_rule": "none"},
  "independent_unit_kind": "vessel",
  "completed": [], "pending": [],
  "algorithm": {"surrogate": "gaussian-process-matern-5/2", "acquisition": "ei", "known_observation_noise_variance": 0.0004},
  "resource_budget": {"new_experiments": 1, "candidate_pool": 128},
  "reproducibility": {"seed": 11, "numeric_precision": "float64"}
}
```
Example is a proposed shape, NOT a request accepted by a deployed application or a laboratory treatment.

## Response proposal
```json
{
  "interface_version": "bto003-research-0.1.0",
  "status": "synthetic-candidate-only",
  "model_fit": {"state": "pass-or-diagnostic", "kernel": "versioned", "warnings": []},
  "proposed_candidates": [{"factors": {"numeric-synthetic-x0": 0.3, "numeric-synthetic-x1": 0.4}, "predicted_latent_mean": null, "predicted_latent_std": null, "acquisition": null, "deterministic_feasible": true}],
  "stochastic_feasibility": "unassessed",
  "provenance": {"snapshot_digest": "from-snapshot", "python_profile_provisional": true, "seed": 11},
  "warnings": ["Unapproved synthetic research only"]
}
```
Illustrative constants are placeholders, NOT numerical model output.

## Boundary and review
The current Python functions only implement a **subset** of this proposed envelope and are not a version-checked parser/dispatcher. Future Rust ownership remains pending the scientific-analysis Architecture Decision Record (ADR); F1 owns experimental allocation, H1 observations, G1 approved scientific terms, and science reviewers approve prospective studies. Tenant/study authorization and access-controlled snapshot export must be implemented outside the mathematical algorithm. Never use a model-suggested treatment directly without an approved human review chain, prospective feasibility checks, and controlled operator execution.