#!/usr/bin/env python3
"""Mission 034 executable synthetic workflow demonstration.

Reuses BTO-006 (prototype/bto006.py) unchanged: synthetic_hierarchy was used
only to generate the committed fixture; analysis uses fit_hierarchical,
predict_new and grouped_coverage from that module. The grid/UCB proposal is a
small transparent adapter over predict_new (NOT BTO-003 GP acquisition —
see SCIENTIFIC-LIMITATIONS.md). All data synthetic; no treatment advice.
Run: python scientific-library/demonstrations/mission-034/run_demo.py
"""
from __future__ import annotations
import hashlib, json, math, platform, sys
from importlib import metadata
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "scientific-library/bayesian-optimisation/prototype"))
import numpy as np  # noqa: E402
import bto006  # noqa: E402

class DemoError(ValueError):
    """Fail-closed scientific-integrity error; code is first token."""

def _err(code, msg): raise DemoError(f"{code}: {msg}")

def validate_and_aggregate(study):
    """Validate study structure; aggregate explants->vessels.

    Returns (vessel_rows_for_bto006, audit). Raises DemoError/DesignError.
    """
    vessels = study.get("vessels")
    if not isinstance(vessels, list) or not vessels: _err("EMPTY_STUDY", "no vessels")
    if study.get("response_definition_class") if False else False: pass
    units, assigns, explant_ids = set(), set(), set()
    rows, excluded_vessels, excluded_explants, corrections = [], [], [], []
    min_obs = int(study.get("policy", {}).get("min_observed_explants_per_vessel", 2))
    for v in vessels:
        unit, assn = v.get("unit_id"), v.get("assignment_id")
        if not unit or not assn: _err("IDENTITY", "missing unit_id/assignment_id")
        if unit in units: _err("IDENTITY", f"duplicate experimental-unit identity {unit}")
        if assn in assigns: _err("IDENTITY", f"duplicate assignment identity {assn}")
        if unit in explant_ids or any(e.get("explant_id") in units for e in v.get("explants", [])):
            _err("EXPLANT_AS_UNIT", "nested explant identity used as independent unit")
        units.add(unit); assigns.add(assn)
        if not v.get("batch_id") or not v.get("donor_id") or not v.get("treatment_id"):
            _err("GROUP_ID", f"{unit}: missing batch/donor/treatment provenance")
        z = v.get("factors")
        if not (isinstance(z, list) and len(z) == 2 and all(isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and 0 <= x <= 1 for x in z)):
            _err("FACTOR_DOMAIN", f"{unit}: factors must be two finite numbers in [0,1]")
        explants = v.get("explants")
        if not isinstance(explants, list) or not explants: _err("NESTING", f"{unit}: no nested explants")
        observed = []
        for e in explants:
            eid = e.get("explant_id")
            if not eid or eid in explant_ids: _err("IDENTITY", f"duplicate/missing explant identity {eid}")
            explant_ids.add(eid)
            if eid in units: _err("EXPLANT_AS_UNIT", f"explant {eid} collides with vessel identity")
            if e.get("vessel_ref") != unit:
                _err("OBSERVATION_REF", f"{eid}: vessel_ref {e.get('vessel_ref')} != {unit}")
            status, val = e.get("endpoint_status"), e.get("value")
            for c in e.get("corrections", []):
                corrections.append({"explant_id": eid, "superseded_value": c.get("superseded_value"), "reason": c.get("reason")})
            if status == "observed":
                if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val):
                    _err("OUTCOME", f"{eid}: observed explant without finite value")
                observed.append(float(val))
            elif status in ("missing", "contaminated"):
                if val == 0 or val is not None:
                    _err("MISSINGNESS_AS_ZERO", f"{eid}: {status} explant must carry value null, never 0")
                excluded_explants.append({"explant_id": eid, "vessel": unit, "status": status})
            else:
                _err("OUTCOME", f"{eid}: unknown endpoint_status {status!r}")
        if len(observed) < min_obs:
            excluded_vessels.append({"unit_id": unit, "reason": f"only {len(observed)} observed explants (<{min_obs})"})
            continue
        rows.append({"unit_id": unit, "assignment_id": assn, "treatment_id": v["treatment_id"],
                     "factors": [float(z[0]), float(z[1])], "batch_id": v["batch_id"],
                     "donor_id": v["donor_id"], "endpoint_status": "observed",
                     "y": float(np.mean(observed)), "n_explants_observed": len(observed),
                     "explant_ids": [e["explant_id"] for e in explants]})
    if len(rows) < 24:
        _err("INSUFFICIENT_UNITS", f"only {len(rows)} independent vessels after exclusions (<24; BTO-006 minimum)")
    audit = {"vessels_total": len(vessels), "vessels_included": len(rows),
             "vessels_excluded": excluded_vessels, "explants_excluded": excluded_explants,
             "corrections_applied": corrections, "explants_total": len(explant_ids),
             "independent_unit": "vessel"}
    return rows, audit

def propose_next(fit, *, beta_ucb=1.2815515655446004, grid_n=41):
    """Transparent demo adapter: UCB over bto006.predict_new on a fixed grid.
    beta=1.2816 ~= one-sided 90% normal quantile. Deterministic; no GP/EI claim."""
    g = np.linspace(0.0, 1.0, grid_n)
    pts = np.array([[a, b] for a in g for b in g])
    p = bto006.predict_new(fit, pts.tolist(), level=0.90)
    score = p["mean"] + beta_ucb * p["latent_function_std"]
    i = int(np.argmax(score)); j = int(np.argmax(p["mean"]))
    return {"adapter": "grid UCB over bto006.predict_new (demo adapter, not BTO-003 GP acquisition)",
            "beta_ucb": beta_ucb, "grid_n_per_axis": grid_n, "grid_points": int(len(pts)),
            "ucb_candidate": {"factors": pts[i].tolist(), "predicted_mean": float(p["mean"][i]),
                              "latent_function_std": float(p["latent_function_std"][i]),
                              "future_std_new_batch_new_donor": float(p["future_std"][i]),
                              "interval90": [float(p["lower"][i]), float(p["upper"][i])]},
            "mean_optimum_candidate": {"factors": pts[j].tolist(), "predicted_mean": float(p["mean"][j]),
                                       "latent_function_std": float(p["latent_function_std"][j])},
            "warning": "Mathematical candidate only; NOT an approved laboratory treatment."}

def run(study_path=None):
    study_path = Path(study_path) if study_path else HERE / "fixtures/synthetic-study.json"
    raw = study_path.read_bytes()
    study = json.loads(raw)
    rows, audit = validate_and_aggregate(study)
    fit = bto006.fit_hierarchical(rows)  # BTO-006 _design enforces confounding/rank/etc.
    grouped = bto006.grouped_coverage(rows, group="batch_id")
    proposal = propose_next(fit)
    results = {
      "mission": "034", "synthetic_only": True, "scientific_approval": False,
      "fixture_sha256": hashlib.sha256(raw).hexdigest(),
      "generator": study.get("generator"),
      "research_question": study.get("research_question"),
      "audit": audit,
      "model": {"module": "bto006", "version": bto006.VERSION,
                "beta": fit.beta.tolist(), "variance_components_batch_donor_residual": fit.variance.tolist(),
                "variance_sd": [float(math.sqrt(x)) for x in fit.variance],
                "converged": bool(fit.convergence), "n_vessels": fit.n_vessels,
                "n_batches": fit.n_batches, "n_donors": fit.n_donors,
                "estimand": "new batch + new donor marginal prediction (predict_new); calibration not established"},
      "grouped_validation_leave_one_batch_out": grouped,
      "candidate_next_experiment_proposal": proposal,
      "limitations": ["synthetic data only; no biological efficacy claim",
                      "quadratic fixed-effect surface assumed by BTO-006 reference model",
                      "predict_new intervals model-based, calibration not established",
                      "BTO-003 GP acquisition NOT composed (iid assumption conflicts with crossed batch/donor dependence); UCB adapter disclosed above",
                      "proposal is a mathematical candidate, not an approved treatment"],
      "environment": {"python": platform.python_version(),
                      "versions": {p: metadata.version(p) for p in ("numpy", "scipy")}},
    }
    return results

def write_outputs(results, outdir):
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "results.json").write_text(json.dumps(results, indent=1, sort_keys=True) + "\n")
    return outdir / "results.json"

def main():
    results = run()
    p = write_outputs(results, HERE / "reports")
    a, m, g = results["audit"], results["model"], results["grouped_validation_leave_one_batch_out"]
    print(f"vessels included={a['vessels_included']}/{a['vessels_total']} excluded={len(a['vessels_excluded'])} "
          f"explants excluded={len(a['explants_excluded'])} corrections={len(a['corrections_applied'])}")
    print(f"variance_sd(batch,donor,resid)={[round(x,4) for x in m['variance_sd']]} grouped_coverage={g['coverage']} folds_ok={g['successful_folds']}/{g['successful_folds']+g['failed_folds']}")
    c = results["candidate_next_experiment_proposal"]["ucb_candidate"]
    print(f"UCB candidate factors={c['factors']} mean={c['predicted_mean']:.6f} latent_sd={c['latent_function_std']:.6f}")
    print(f"wrote {p}")

if __name__ == "__main__":
    main()
