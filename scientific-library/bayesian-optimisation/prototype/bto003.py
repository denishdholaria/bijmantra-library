"""BTO-003 isolated numerical research prototype. SYNTHETIC DATA ONLY.

No real laboratory recommendations, database writes, code execution or model deserialization.
"""
from __future__ import annotations

import hashlib
import json
import math
import platform
import warnings
from dataclasses import dataclass
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path

import numpy as np
from scipy.stats import norm, qmc
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import ConstantKernel, Matern
from sklearn.exceptions import ConvergenceWarning

VERSION = "bto003-research-0.1.0"

class InvalidExperiment(ValueError):
    """An input or a candidate violates an explicit research contract."""

@dataclass(frozen=True)
class Domain:
    """Fully numeric deterministic experimental domain, not a laboratory protocol."""
    names: tuple[str, ...]
    lower: tuple[float, ...]
    upper: tuple[float, ...]
    max_sum: float | None = None  # Research-only synthetic constraint, all coordinates.

    def __post_init__(self):
        if not self.names or len(set(self.names)) != len(self.names):
            raise InvalidExperiment("factor names must be unique and nonempty")
        if not (len(self.names) == len(self.lower) == len(self.upper)):
            raise InvalidExperiment("factor/domain dimension mismatch")
        for lo, hi in zip(self.lower, self.upper):
            if not (math.isfinite(lo) and math.isfinite(hi) and lo < hi):
                raise InvalidExperiment("nonfinite, reversed or degenerate factor bounds")
        if self.max_sum is not None and not math.isfinite(self.max_sum):
            raise InvalidExperiment("invalid sum constraint")
        if self.max_sum is not None and sum(self.lower) > self.max_sum:
            raise InvalidExperiment("infeasible deterministic sum constraint")

    @property
    def dimension(self):
        return len(self.names)

    def feasible(self, x):
        a = np.asarray(x, dtype=float)
        return bool(a.shape == (self.dimension,) and np.isfinite(a).all()
                    and (a >= self.lower).all() and (a <= self.upper).all()
                    and (self.max_sum is None or float(sum(a)) <= self.max_sum + 1e-12))

    def matrix(self, xs):
        a = np.asarray(xs, dtype=float)
        if a.ndim != 2 or a.shape[1] != self.dimension or not all(self.feasible(x) for x in a):
            raise InvalidExperiment("training point violates deterministic domain")
        return a

    def normalize(self, x):
        return (np.asarray(x, dtype=float) - np.asarray(self.lower)) / (np.asarray(self.upper) - np.asarray(self.lower))

    def denormalize(self, x):
        return np.asarray(self.lower) + np.asarray(x) * (np.asarray(self.upper) - np.asarray(self.lower))


def candidates(domain: Domain, method: str, n: int, seed: int, *, avoid=(), max_draws=4096):
    """Reproducible and feasible candidate points; never silently pad shortfall."""
    if not isinstance(seed, int) or seed < 0 or not isinstance(n, int) or n <= 0:
        raise InvalidExperiment("seed must be nonnegative and candidate count positive")
    rng = np.random.default_rng(seed)
    if method not in {"random", "sobol", "lhs"}:
        raise InvalidExperiment("unsupported sampling method")
    avoid_a = np.asarray(avoid, dtype=float).reshape(-1, domain.dimension)
    points = []
    if method == "sobol":
        sampler = qmc.Sobol(d=domain.dimension, scramble=True, seed=seed)
    elif method == "lhs":
        sampler = qmc.LatinHypercube(d=domain.dimension, seed=seed)
    tried = 0
    while len(points) < n and tried < max_draws:
        need = min(max(16, 2*(n-len(points))), max_draws-tried)
        if method == "random":
            unit = rng.random((need, domain.dimension))
        elif method == "sobol":
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", UserWarning)
                unit = sampler.random(need)
        else:
            unit = sampler.random(need)
        tried += need
        for x in domain.denormalize(unit):
            if not domain.feasible(x):
                continue
            if len(avoid_a) and np.min(np.linalg.norm(domain.normalize(avoid_a)-domain.normalize(x), axis=1)) < 1e-8:
                continue
            if points and np.min(np.linalg.norm(domain.normalize(np.array(points))-domain.normalize(x), axis=1)) < 1e-8:
                continue
            points.append(x)
            if len(points) == n:
                break
    if len(points) != n:
        raise InvalidExperiment(f"feasible sampling exhausted: {len(points)}/{n}; no fallback")
    return np.array(points)


def validate_training(domain, X, y, noise_var):
    X = domain.matrix(X)
    y = np.asarray(y, dtype=float)
    if len(X) < max(4, domain.dimension + 2) or y.shape != (len(X),):
        raise InvalidExperiment("insufficient independent vessel observations")
    if not np.isfinite(y).all() or not math.isfinite(noise_var) or noise_var <= 0:
        raise InvalidExperiment("nonfinite outcomes or invalid observation noise")
    if np.ptp(y) < 1e-12:
        raise InvalidExperiment("constant observed objective; model fit not identified")
    if np.unique(np.round(domain.normalize(X), 10), axis=0).shape[0] != len(X):
        raise InvalidExperiment("duplicate independent treatment settings require explicit replicate/noise model")
    return X, y


def fit_gp(domain, X, y, *, noise_var=0.01, seed=0):
    """Matern-5/2 surrogate with known homoscedastic observation noise.

    Output predictive sigma is latent function uncertainty; not a validated
    biological confidence interval or a predictive interval for new measurements.
    """
    X, y = validate_training(domain, X, y, noise_var)
    Z = domain.normalize(X)
    kernel = ConstantKernel(1.0, (1e-3, 1e3)) * Matern(length_scale=np.ones(domain.dimension),
                length_scale_bounds=(1e-2, 1e2), nu=2.5)
    # sklearn normalizes y; alpha must be in normalized output units.
    normalized_noise_var = noise_var / float(np.var(y))
    gp = GaussianProcessRegressor(kernel=kernel, alpha=normalized_noise_var, normalize_y=True,
                                 n_restarts_optimizer=1, random_state=seed)
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always", ConvergenceWarning)
        gp.fit(Z, y)
    diagnostics = {"kernel": str(gp.kernel_), "log_marginal_likelihood": float(gp.log_marginal_likelihood_value_),
                   "warnings": [str(w.message) for w in ws], "n_independent_units": len(X),
                   "noise_variance": noise_var, "normalized_noise_variance": normalized_noise_var, "calibration": "not established"}
    if not math.isfinite(diagnostics["log_marginal_likelihood"]):
        raise InvalidExperiment("nonfinite GP fit likelihood")
    return gp, diagnostics


def acquisition(gp, train_z, pool_z, *, name="ei", beta=2.0, seed=0, draws=256):
    mu, sigma = gp.predict(pool_z, return_std=True)
    if not (np.isfinite(mu).all() and np.isfinite(sigma).all()):
        raise InvalidExperiment("surrogate produced nonfinite predictions")
    if name == "ucb":
        score = mu + math.sqrt(beta) * sigma
    elif name == "ei":
        # Plug-in EI with latent posterior-mean incumbent, not true noisy EI.
        incumbent = float(max(gp.predict(train_z)))
        improvement = mu - incumbent
        score = improvement * norm.cdf(improvement / np.maximum(sigma, 1e-12)) + sigma * norm.pdf(improvement / np.maximum(sigma, 1e-12))
    elif name == "nei":
        # Monte Carlo q=1 noisy EI via *joint* posterior, not independent samples.
        joint = np.concatenate([train_z, pool_z], axis=0)
        means, cov = gp.predict(joint, return_cov=True)
        cov = (cov + cov.T) / 2
        try:
            chol = np.linalg.cholesky(cov + 1e-10*np.eye(len(joint)))
        except np.linalg.LinAlgError as exc:
            raise InvalidExperiment("posterior covariance is numerically singular") from exc
        sample = means[:, None] + chol @ np.random.default_rng(seed).standard_normal((len(joint), draws))
        incumbent = np.max(sample[:len(train_z)], axis=0)
        score = np.maximum(sample[len(train_z):] - incumbent, 0.0).mean(axis=1)
    else:
        raise InvalidExperiment("unsupported acquisition; batch qLogNEI not implemented")
    return np.asarray(score, float), mu, sigma


def propose(domain, X, y, *, noise_var=0.01, method="ei", seed=0, pending=(), pool_size=128, budget=1):
    if budget != 1:
        raise InvalidExperiment("batch optimisation not validated; qLogNEI unavailable")
    X, y = validate_training(domain, X, y, noise_var)
    if method not in {"ei", "ucb", "nei"}:
        raise InvalidExperiment("unsupported acquisition")
    gp, diagnostics = fit_gp(domain, X, y, noise_var=noise_var, seed=seed)
    waiting = domain.matrix(pending) if len(pending) else np.empty((0, domain.dimension))
    pool = candidates(domain, "sobol", pool_size, seed+17, avoid=np.vstack((X, waiting)))
    score, mean, sigma = acquisition(gp, domain.normalize(X), domain.normalize(pool), name=method, seed=seed+71)
    i = int(np.argmax(score))
    choice = pool[i]
    if not domain.feasible(choice):
        raise InvalidExperiment("post-selection constraint violation")
    return {"version": VERSION, "status": "synthetic-candidate-only", "method": method,
            "factors": dict(zip(domain.names, map(float, choice))),
            "predicted_latent_mean": float(mean[i]), "predicted_latent_std": float(sigma[i]),
            "acquisition": float(score[i]), "deterministic_feasible": True,
            "stochastic_feasibility": "unassessed", "model_diagnostics": diagnostics,
            "rejected_or_pending_candidates": len(waiting),
            "warnings": ["Research-only; not a laboratory prescription",
                         "Gaussian outcome likelihood unverified for tissue-culture proportions/counts"]}


def branin(x):
    x1 = np.asarray(x)[..., 0] * 15 - 5
    x2 = np.asarray(x)[..., 1] * 15
    return (x2 - 5.1/(4*math.pi**2)*x1**2 + 5/math.pi*x1 - 6)**2 + 10*(1-1/(8*math.pi))*np.cos(x1)+10


def synthetic_objective(x, kind):
    if kind == "branin":
        return -branin(x)
    if kind == "constrained-bowl":
        x = np.asarray(x)
        return 1.0 - ((x[...,0]-0.3)**2 + 1.5*(x[...,1]-0.35)**2)
    raise InvalidExperiment("unknown synthetic benchmark")


def benchmark(seed=11, kind="branin", steps=5, initial=6, *, policies=("random", "sobol", "lhs", "ei", "ucb")):
    """Common initial design and evaluation budget for each policy."""
    domain = Domain(("x0", "x1"), (0.,0.), (1.,1.), max_sum=1.0 if kind == "constrained-bowl" else None)
    start = candidates(domain, "sobol", initial, seed)
    rng = np.random.default_rng(seed+103)
    y0 = np.array([synthetic_objective(x,kind)+rng.normal(0,.02) for x in start])
    reports = []
    for pol in policies:
        X = start.copy(); y = y0.copy(); truth = np.asarray(synthetic_objective(X, kind))
        for k in range(steps):
            if pol in {"random", "sobol", "lhs"}:
                x = candidates(domain, pol, 1, seed+1000+ k, avoid=X)[0]
            else:
                x = np.fromiter(propose(domain, X, y, noise_var=.02**2, method=pol,
                                  seed=seed+1000+k, pool_size=64)["factors"].values(),float)
            if not domain.feasible(x):
                raise InvalidExperiment("benchmark produced infeasible candidate")
            t = float(synthetic_objective(x,kind))
            X = np.vstack((X,x)); truth = np.append(truth,t)
            y = np.append(y,t+rng.normal(0,.02))
        reports.append({"policy":pol,"seed":seed,"benchmark":kind, "evaluations":int(len(X)),
                        "best_true_objective":float(max(truth)), "best_observed_objective":float(max(y)),
                        "constraint_violations":int(sum(not domain.feasible(x) for x in X))})
    return reports


def adapt_bto002(bundle, vocabulary, snapshot, *, validated=False):
    """Map BTO-002 pinned snapshot to vessel-level rows, without inventing absent factors.

    Caller MUST run unchanged BTO-002 validate_all(bundle,vocabulary,snapshot)
    before setting validated=True. This gate fails closed.
    """
    if not validated:
        raise InvalidExperiment("BTO-002 original schemas and semantic validator must run first")
    if bundle["contract_version"] != snapshot["bundle_contract_version"] or bundle["tenant_id"] != snapshot["tenant_id"]:
        raise InvalidExperiment("contract/tenant pin mismatch")
    if bundle["campaign"]["independent_unit_kind"] != "vessel" or bundle["objective"]["experimental_unit"] != "vessel":
        raise InvalidExperiment("only vessel-randomised pilot supported")
    objective = bundle["objective"]
    variable = objective["variable_ref"]
    observations = {o["id"]:o for o in bundle["observations"]}
    vessels = {u["id"]:u for u in bundle["units"] if u["kind"]=="vessel"}
    assignment = {a["vessel_id"]:a for a in bundle["assignments"]}
    recipes = {r["id"]:r for r in bundle["recipes"]}
    factor_ids = tuple(f["id"] for f in bundle["factors"])
    rows, omissions = [], []
    used = set()
    for ref in snapshot["record_refs"]:
        o = observations[ref["observation_id"]]
        if o["variable_ref"] != variable or o["day_after_inoculation"] != objective["target_day"]:
            omissions.append({"id":o["id"],"reason":"non-objective variable/time"});continue
        vid=o["unit_id"]
        if vid not in vessels or vid not in assignment:
            raise InvalidExperiment("unresolved independently randomized vessel")
        if vid in used:
            raise InvalidExperiment("multiple readings of same vessel cannot become training replicates")
        used.add(vid)
        if o["status"] != "observed":
            omissions.append({"id":o["id"],"reason":o["status"]});continue
        recipe = recipes[assignment[vid]["recipe_ref"]["id"]]
        values = {level["factor_id"]:level["value"] for level in recipe["levels"]}
        rows.append({"vessel_id":vid,"block_id":vessels[vid]["block_id"],"recipe_id":recipe["id"],
                     "features":{fid:values.get(fid,None) for fid in factor_ids},
                     "objective_value":o["value"],"observation_ref":ref})
    return {"snapshot_id":snapshot["id"],"snapshot_revision":snapshot["revision"],
            "source_digest_profile":snapshot["hash_profile"],"source_records_sha256":snapshot["records_sha256"],
            "unit":"vessel","rows":rows,"omissions":omissions,
            "feature_semantics":"None is absent treatment, NOT numeric zero; GP requires reviewed encoding",
            "ready_for_gp":len(rows)>=max(4,len(factor_ids)+2) and all(all(v is not None for v in r["features"].values()) for r in rows)}


def load_validated_bto002():
    """Validate only the colocated upstream contract; no caller-supplied executable path."""
    import sys
    base = Path(__file__).resolve().parents[1]
    if not (base/"validation/validate_bto002.py").is_file():
        raise InvalidExperiment("BTO-002 validator not available")
    sys.path.insert(0, str(base/"validation"))
    import validate_bto002
    b,v,s=(json.loads((base/"fixtures"/f"valid-{k}.json").read_text(encoding="utf-8")) for k in ("bundle","vocabulary","snapshot"))
    validate_bto002.validate_all(b,v,s)
    return adapt_bto002(b,v,s,validated=True)


def manifest(seed, domain, results):
    """Metadata manifest; digest is NOT a cross-language canonical profile."""
    payload=json.dumps(results,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    return {"run_version":VERSION,"synthetic_only":True,"seed":seed,"domain":list(domain.names),
            "sha256_python_json_profile":hashlib.sha256(payload).hexdigest(),
            "generated_at":datetime.now(timezone.utc).isoformat(),"python":platform.python_version(),
            "versions":{p:metadata.version(p) for p in ("numpy","scipy","scikit-learn")},
            "numeric_precision":"float64", "evaluation_results":results,
            "nondeterminism":"platform/library/BLAS and optimizer may affect exact floats"}
