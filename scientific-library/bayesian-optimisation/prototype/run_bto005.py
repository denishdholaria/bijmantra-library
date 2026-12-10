"""Reproducible, disconnected BTO-005 synthetic benchmark and calibration report.

From repository root:
  python scientific-library/bayesian-optimisation/prototype/run_bto005.py

Generated JSON is intentionally untracked scientific research evidence.
"""
import json
import platform
from importlib import metadata
from pathlib import Path

import numpy as np

from bto003 import VERSION as BTO003_VERSION
from bto005 import VERSION, synthetic_records, curate, calibration, paired_benchmark


def summary(rows):
    output = []
    for scenario in ("smooth", "rough"):
        for policy in ("random", "sobol", "lhs", "gp-ei"):
            vals = [r["best_true_objective"] for r in rows
                    if r["scenario"] == scenario and r["policy"] == policy]
            output.append({
                "scenario": scenario, "policy": policy, "n_seed_scenarios": len(vals),
                "mean_best_true": float(np.mean(vals)),
                "sd_across_seeds": float(np.std(vals, ddof=1)),
                "higher_is_better": True
            })
    return output


def main():
    seeds = (11, 23, 37, 41, 53)
    policy_runs = paired_benchmark(seeds=seeds, steps=5)
    validations = []
    for batch_effect in (0., .2, .6):
        domain, records = synthetic_records(11, batch_effect=batch_effect)
        dataset = curate(domain, records)
        for grouping in ("unit_id", "batch_id", "donor_id"):
            metrics = calibration(domain, dataset, grouping=grouping, seed=19, splits=8)
            validations.append({
                "synthetic_batch_effect_standard_deviation": batch_effect,
                "grouping": grouping,
                **{key: metrics[key] for key in (
                    "successful_folds", "failed_folds", "coverage_90", "rmse",
                    "mae", "mean_log_predictive_density") if key in metrics}
            })
    report = {
        "mission": "BTO-005", "status": "synthetic-research-only",
        "scientific_approval": False,
        "versions": {
            "bto003": BTO003_VERSION, "bto005": VERSION,
            "bto002_candidate_contract": "0.1.0",
            "python": platform.python_version(),
            "numpy": metadata.version("numpy"),
            "scipy": metadata.version("scipy"),
            "scikit_learn": metadata.version("scikit-learn")
        },
        "design": {
            "independent_unit": "one randomized vessel per response",
            "nested_explants_are_independent": False,
            "repeated_timepoints_are_independent": False,
            "noise_assumption": "known heterogeneous independent vessel noise",
            "batch_and_donor_effects": "generated but not modelled; calibration stress-test",
            "paired_noise": "common random numbers at each vessel-evaluation ordinal",
            "seed_scenarios": list(seeds), "initial_vessels": 8,
            "additional_vessels": 5, "new_candidates_per_step": 1
        },
        "limitations": [
            "Synthetic mathematical objectives only, no biological optimization.",
            "Batch/donor correlation is not modelled; undercoverage is expected.",
            "Repeated group shuffle folds are correlated; no inferential significance.",
            "Unknown laboratory noise, non-Gaussian outcomes, categorical factors, "
            "censoring and uncertain feasibility are unsupported.",
            "No Rust integration, approved scientific input digest or lab treatment authority."
        ],
        "policy_summary": summary(policy_runs),
        "calibration": validations,
        "policy_runs": policy_runs
    }
    output = Path(__file__).resolve().parent / "bto005-results.json"
    output.write_text(json.dumps(report, sort_keys=True, indent=2, allow_nan=False) + "\n",
                      encoding="utf-8")
    print("BTO-005: synthetic policy-runs =", len(policy_runs),
          "grouped calibration cases =", len(validations),
          "output =", output)
    print("WARNING: model uncertainty is not calibrated for biological outcomes")


if __name__ == "__main__":
    main()
