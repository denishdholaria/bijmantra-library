"""BTO-005: synthetic replicate-aware Gaussian-process research; never lab advice.

This module does not alter BTO-002/003 contracts or any production service.
"""
from __future__ import annotations

import math
from collections import Counter
import numpy as np
from scipy.stats import norm
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import ConstantKernel, Matern
from sklearn.model_selection import GroupShuffleSplit
from bto003 import Domain, InvalidExperiment, acquisition, candidates

VERSION = "bto005-research-0.1.0"


def synthetic_records(seed=11, *, batch_effect=0.0, donor_effect=0.0,
                      heterogeneous=True, contaminated=False):
    """Balanced toy design; treatments/coordinates are not medium ingredients."""
    rng = np.random.default_rng(seed)
    domain = Domain(("toy_x0", "toy_x1"), (0., 0.), (1., 1.))
    xs = candidates(domain, "sobol", 8, seed)
    batch_shifts = rng.normal(0, batch_effect, size=4)
    donor_shifts = rng.normal(0, donor_effect, size=3)
    rows = []
    for i, x in enumerate(xs):
        for r in range(3):
            uid = f"v{i:02d}-r{r}"
            batch = f"batch-{(i + r) % 4}"
            donor = f"donor-{(i + 2*r) % 3}"
            variance = 0.0025 * (1 + 3*x[0]) if heterogeneous else 0.0025
            latent = 1 - (x[0] - .27)**2 - 1.8*(x[1] - .63)**2
            y = latent + batch_shifts[(i+r)%4] + donor_shifts[(i+2*r)%3] + rng.normal(0, math.sqrt(variance))
            status = "observed"
            if contaminated and i == 1 and r == 1: status = "contaminated"
            if contaminated and i == 3 and r == 0: status = "missing"
            rows.append({"unit_id":uid, "assignment_id":f"assignment-{uid}",
                         "treatment_id":f"toy-treatment-{i}","factors":list(map(float,x)),
                         "batch_id":batch,"donor_id":donor,"block_id":f"block-{r}",
                         "round_id":"round-1","randomization_unit":"vessel",
                         "explants":[f"{uid}-e0",f"{uid}-e1"],
                         "observations":[{"day":14,"status":"observed","value":float(y-.25)},
                                         {"day":28,"status":status,"value":float(y) if status=="observed" else None}],
                         "known_noise_variance":float(variance)})
    return domain, rows


def curate(domain, rows, *, day=28):
    """One declared terminal response per independently assigned vessel.

    Nested explants and repeated timepoints never become extra training rows.
    Censored/missing records stay in exclusion accounting; no zero imputation.
    """
    if not isinstance(day, int) or day < 0 or not rows:
        raise InvalidExperiment("missing rows or invalid prespecified endpoint day")
    units, assignments, explants = set(), set(), set()
    xs, ys, variances, meta, excluded = [], [], [], [], []
    for row in rows:
        uid, assignment = row.get("unit_id"), row.get("assignment_id")
        if not uid or not assignment or uid in units or assignment in assignments:
            raise InvalidExperiment("duplicate or absent unit/assignment identity")
        units.add(uid); assignments.add(assignment)
        if row.get("randomization_unit") != "vessel":
            raise InvalidExperiment("vessel randomization not established")
        for k in ("treatment_id","batch_id","donor_id","block_id","round_id"):
            if not row.get(k): raise InvalidExperiment("missing provenance: " + k)
        nested = row.get("explants")
        if not isinstance(nested,list) or not nested or len(set(nested)) != len(nested) or explants.intersection(nested):
            raise InvalidExperiment("invalid or duplicated nested explant identity")
        explants.update(nested)
        x = np.asarray(row.get("factors"), dtype=float)
        if not domain.feasible(x): raise InvalidExperiment("invalid or missing factor")
        obs = row.get("observations",[])
        if len({o.get("day") for o in obs}) != len(obs):
            raise InvalidExperiment("duplicate observation timepoint")
        target = [o for o in obs if o.get("day") == day]
        if len(target) != 1: raise InvalidExperiment("missing prespecified endpoint observation")
        o = target[0]; status = o.get("status")
        if status not in {"observed","contaminated","missing","censored"}:
            raise InvalidExperiment("unsupported observation status")
        if status != "observed":
            if o.get("value") is not None: raise InvalidExperiment("excluded outcome must not be a numeric zero")
            excluded.append({"unit_id":uid,"reason":status}); continue
        y, v = o.get("value"), row.get("known_noise_variance")
        if not isinstance(y,(int,float)) or not math.isfinite(y):
            raise InvalidExperiment("nonfinite endpoint response")
        if not isinstance(v,(int,float)) or not math.isfinite(v) or v <= 0:
            raise InvalidExperiment("noise variance must be declared positive")
        xs.append(x); ys.append(float(y)); variances.append(float(v))
        meta.append({k:row[k] for k in ("unit_id","treatment_id","batch_id","donor_id","block_id","round_id")})
    if len(xs) < max(6,domain.dimension+3):
        raise InvalidExperiment("insufficient independent vessels")
    if np.unique(np.round(domain.normalize(np.asarray(xs)),10),axis=0).shape[0] < max(4,domain.dimension+2):
        raise InvalidExperiment("insufficient independent treatment coordinates")
    treatment_batches = {}
    for m in meta:
        treatment_batches.setdefault(m["treatment_id"], set()).add(m["batch_id"])
    if any(len(batches) < 2 for batches in treatment_batches.values()):
        raise InvalidExperiment("treatment and preparation batch confounded in restricted vessel pilot")
    return {"X":np.asarray(xs), "y":np.asarray(ys),"noise_variance":np.asarray(variances),
            "meta":meta,"excluded":excluded,"total_vessels":len(units),
            "independent_units":len(xs),"nested_explants":len(explants),
            "observations_total":sum(len(r["observations"]) for r in rows),
            "replicate_counts":dict(Counter(m["treatment_id"] for m in meta))}


def fit_replicates(domain, curated, *, train_indices=None, seed=11):
    """Conditional continuous GP. Known independent observation variances only.

    Batch/donor correlation is NOT fitted, so use batch holdout to diagnose it.
    """
    indices = np.arange(len(curated["y"])) if train_indices is None else np.asarray(train_indices,dtype=int)
    X,y,v = (curated[k][indices] for k in ("X","y","noise_variance"))
    domain.matrix(X)
    if len(X)<max(6, domain.dimension+3) or len(np.unique(np.round(domain.normalize(X),10),axis=0))<4:
        raise InvalidExperiment("held-out training fold underidentified")
    if not np.isfinite(y).all() or np.ptp(y)<1e-10 or not np.isfinite(v).all() or np.any(v<=0):
        raise InvalidExperiment("nonfinite, constant, or unidentifiable noise")
    variance = float(np.var(y))
    kernel=ConstantKernel(1.0,(1e-3,1e3))*Matern(length_scale=np.ones(domain.dimension),nu=2.5,
                                                   length_scale_bounds=(1e-2,1e2))
    import warnings
    with warnings.catch_warnings(record=True) as seen:
        warnings.simplefilter("always")
        gp=GaussianProcessRegressor(kernel=kernel,alpha=v/variance,normalize_y=True,
                                    n_restarts_optimizer=0,random_state=seed)
        try: gp.fit(domain.normalize(X),y)
        except (np.linalg.LinAlgError,ValueError) as exc:
            raise InvalidExperiment("Gaussian-process fit failed: "+str(exc)) from exc
    if not math.isfinite(float(gp.log_marginal_likelihood_value_)):
        raise InvalidExperiment("nonfinite model likelihood")
    return gp,{"n_independent_vessels":len(X),"n_unique_treatments":int(np.unique(np.round(X,10),axis=0).shape[0]),
               "noise_assumption":"known independent heterogeneous vessel-level variance",
               "normalized_alpha_range":[float(min(v/variance)),float(max(v/variance))],
               "kernel":str(gp.kernel_),"warnings":[str(w.message) for w in seen],
               "uncertainty":"latent conditional and uncalibrated"}


def predict(gp, domain, X, *, new_observation_variance=None):
    mu,std=gp.predict(domain.normalize(domain.matrix(X)),return_std=True)
    if np.any(~np.isfinite(mu)) or np.any(~np.isfinite(std)):
        raise InvalidExperiment("nonfinite posterior")
    out={"latent_mean":mu,"latent_std":std}
    if new_observation_variance is not None:
        v=np.asarray(new_observation_variance,float)
        if v.shape != mu.shape or np.any(~np.isfinite(v)) or np.any(v<=0):
            raise InvalidExperiment("invalid new observation noise")
        out["future_observation_std"]=np.sqrt(std**2+v)
    return out


def calibration(domain, curated, *, grouping="batch_id", seed=11, splits=8):
    """Group-held-out predictive diagnostics; no extrapolation to biological calibration."""
    if grouping not in ("unit_id","batch_id","round_id","donor_id","block_id"):
        raise InvalidExperiment("unsupported validation partition")
    groups=np.array([r[grouping] for r in curated["meta"]])
    if len(set(groups))<2: raise InvalidExperiment("too few independent holdout groups")
    splitter=GroupShuffleSplit(n_splits=splits,test_size=.25,random_state=seed)
    ys,preds,sigmas=[],[],[]; failures=[]
    for train,test in splitter.split(curated["X"],groups=groups):
        if set(groups[train]) & set(groups[test]):
            raise InvalidExperiment("cluster leakage")
        try:
            gp,_=fit_replicates(domain,curated,train_indices=train,seed=seed)
            p=predict(gp,domain,curated["X"][test],new_observation_variance=curated["noise_variance"][test])
        except InvalidExperiment as exc:
            failures.append(str(exc)); continue
        ys.extend(curated["y"][test]);preds.extend(p["latent_mean"]);sigmas.extend(p["future_observation_std"])
    if not ys: return {"grouping":grouping,"successful_folds":0,"failed_folds":len(failures),"failures":failures,"calibration":"not established"}
    y,mu,sigma=map(np.asarray,(ys,preds,sigmas))
    return {"grouping":grouping,"successful_folds":splits-len(failures),"failed_folds":len(failures),
            "failures":failures,"predictions":len(y),"coverage_90":float(np.mean(abs(y-mu)<=norm.ppf(.95)*sigma)),
            "rmse":float(np.sqrt(np.mean((y-mu)**2))),"mae":float(np.mean(abs(y-mu))),
            "mean_log_predictive_density":float(np.mean(norm.logpdf(y,loc=mu,scale=sigma))),
            "calibration":"synthetic empirical check only; repeated splits are not independent"}


def propose_action(domain, curated, *, action="explore", seed=11, control_id=None, new_unit_id=None,
                   existing_assignment_ids=()):
    """Action intent distinguishes legitimate replication from duplicated jobs.

    Replicate/confirm/control are transparent DESIGN heuristics, not noisy EI.
    """
    if not new_unit_id or new_unit_id in {m["unit_id"] for m in curated["meta"]} or new_unit_id in existing_assignment_ids:
        raise InvalidExperiment("new independent unit/assignment identity is required")
    X=curated["X"]
    if action=="explore":
        gp,diag=fit_replicates(domain,curated,seed=seed)
        unique=np.unique(X,axis=0)
        pool=candidates(domain,"sobol",64,seed+41,avoid=unique)
        scores,mu,std=acquisition(gp,domain.normalize(X),domain.normalize(pool),name="ei",seed=seed)
        j=int(np.argmax(scores)); chosen=pool[j]
        reason="single-candidate plug-in EI; not correlated-noise or biological feasibility validated"
        posterior={"predicted_latent_mean":float(mu[j]),"predicted_latent_std":float(std[j]),"score":float(scores[j])}
    elif action in ("replicate_existing","confirm_best","control"):
        by_treatment={}
        for x,y,m in zip(curated["X"],curated["y"],curated["meta"]):
            by_treatment.setdefault(m["treatment_id"],[]).append((x,y))
        if action=="control":
            if control_id not in by_treatment: raise InvalidExperiment("unregistered control")
            key=control_id
        else:
            key=min(by_treatment,key=lambda k:(len(by_treatment[k]),k)) if action=="replicate_existing" else max(by_treatment,key=lambda k:np.mean([a[1] for a in by_treatment[k]]))
        chosen=by_treatment[key][0][0]
        posterior=None; reason="prespecified replication heuristic; not an acquisition-optimal policy"
    else: raise InvalidExperiment("unsupported action")
    return {"version":VERSION,"status":"synthetic-design-proposal-only","action":action,
            "new_unit_id":new_unit_id,"factors":dict(zip(domain.names,map(float,chosen))),
            "prediction":posterior,"reason":reason,"scientific_approval":False}


def paired_benchmark(*, seeds=(11,23,37,41), steps=4):
    """Matched evaluation budgets and common random measurement noise by ordinal.

    Noise is shared across policy evaluation index, not unpaired policy streams.
    """
    result=[]
    for scenario in ("smooth","rough"):
        d=Domain(("toy_x0","toy_x1"),(0.,0.),(1.,1.))
        def truth(x):
            x=np.asarray(x);base=1-(x[0]-.27)**2-1.8*(x[1]-.63)**2
            return float(base if scenario=="smooth" else .4*base+.6*np.sin(18*x[0])*np.sin(17*x[1]))
        for seed in seeds:
            initial=candidates(d,"sobol",8,seed)
            noise=np.random.default_rng(seed+145).normal(0,.06,size=8+steps)
            for policy in ("random","sobol","lhs","gp-ei"):
                X=list(initial);y=[truth(x)+noise[i] for i,x in enumerate(initial)]
                true=[truth(x) for x in initial]
                for step in range(steps):
                    if policy=="gp-ei":
                        cr={"X":np.array(X),"y":np.array(y),"noise_variance":np.full(len(X),.06**2)}
                        gp,_=fit_replicates(d,cr,seed=seed+step)
                        pool=candidates(d,"sobol",96,seed+step+900,avoid=np.array(X))
                        score,_,_=acquisition(gp,d.normalize(np.array(X)),d.normalize(pool),name="ei")
                        x=pool[int(np.argmax(score))]
                    else: x=candidates(d,policy,1,seed+step+900,avoid=np.array(X))[0]
                    X.append(x);y.append(truth(x)+noise[8+step]);true.append(truth(x))
                result.append({"scenario":scenario,"seed":seed,"policy":policy,
                               "independent_vessel_budget":len(X),"best_true_objective":max(true),
                               "common_noise_coupling":"same seed and vessel-evaluation ordinal",
                               "n_observations":len(y)})
    return result
