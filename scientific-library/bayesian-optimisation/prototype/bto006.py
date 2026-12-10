"""BTO-006: bounded synthetic hierarchical statistical references, NOT laboratory advice.

The continuous model uses restricted maximum likelihood for independent vessels,
with crossed preparation-batch and donor random intercepts. Predictive uncertainty
is marginal for *new* batches and donors; it is not a calibrated biological claim.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import math

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize, minimize_scalar
from scipy.special import betaln, gammaln
from scipy.stats import norm

VERSION = "bto006-research-0.1.0"


class DesignError(ValueError):
    """Scientifically unidentifiable or unsupported design; code in first token."""


def synthetic_hierarchy(seed=33, *, batch_sd=.35, donor_sd=.20, noise_sd=.08,
                        n_treatments=10, n_repeats=9):
    """All values dimensionless; one independently assigned vessel per row."""
    if min(batch_sd, donor_sd, noise_sd) < 0 or noise_sd == 0 or n_repeats < 6:
        raise DesignError("INVALID_GENERATOR: invalid variance or replication")
    rng = np.random.default_rng(seed)
    x = rng.uniform(.08, .92, size=(n_treatments, 2))
    batch = rng.normal(0, batch_sd, 6)
    donor = rng.normal(0, donor_sd, 5)
    rows = []
    for t in range(n_treatments):
        for r in range(n_repeats):
            b, d = (t+r) % 6, (2*t+r) % 5
            a, c = x[t]
            latent = 1 + .6*a - .5*c + .4*a*c - .3*a*a
            rows.append(dict(unit_id=f"u{t}-{r}", assignment_id=f"a{t}-{r}",
                treatment_id=f"t{t}", factors=[float(a),float(c)],
                batch_id=f"batch{b}", donor_id=f"donor{d}",
                endpoint_status="observed", y=float(latent+batch[b]+donor[d]+rng.normal(0,noise_sd))))
    return rows, {"batch_variance":batch_sd**2, "donor_variance":donor_sd**2,
                  "residual_variance":noise_sd**2, "seed":seed,
                  "independent_units":len(rows)}


def _design(rows):
    if len(rows) < 24:
        raise DesignError("INSUFFICIENT_UNITS: fewer than 24 independent vessels")
    ids, assignments = set(), set()
    by_treatment = defaultdict(set)
    batch_treatments = defaultdict(set)
    x, y, batch, donor = [], [], [], []
    for r in rows:
        unit, assn = r.get("unit_id"), r.get("assignment_id")
        if not unit or not assn or unit in ids or assn in assignments:
            raise DesignError("IDENTITY: missing or duplicate independent vessel/assignment")
        ids.add(unit); assignments.add(assn)
        if r.get("endpoint_status") != "observed":
            raise DesignError("MISSINGNESS: non-observed endpoint requires exclusion policy")
        if any(not r.get(k) for k in ("batch_id","donor_id","treatment_id")):
            raise DesignError("GROUP_ID: batch, donor, treatment identifiers required")
        try:
            z = np.asarray(r.get("factors"), dtype=float)
        except (TypeError, ValueError) as exc:
            raise DesignError("FACTOR_DOMAIN: invalid numeric factor encoding") from exc
        value = r.get("y")
        if z.shape != (2,) or not np.isfinite(z).all() or np.any(z<0) or np.any(z>1):
            raise DesignError("FACTOR_DOMAIN: bounded two-dimensional synthetic domain only")
        if isinstance(value, bool) or not isinstance(value, (int,float)) or not math.isfinite(value):
            raise DesignError("OUTCOME: invalid continuous response")
        x.append([1., z[0], z[1], z[0]*z[0], z[1]*z[1], z[0]*z[1]])
        y.append(value); batch.append(r["batch_id"]); donor.append(r["donor_id"])
        by_treatment[r["treatment_id"]].add(r["batch_id"])
        batch_treatments[r["batch_id"]].add(r["treatment_id"])
    if len(set(batch))<3 or len(set(donor))<3:
        raise DesignError("GROUP_COUNT: require at least 3 batches and 3 donors")
    if len(by_treatment)<7 or any(len(s)<2 for s in by_treatment.values()):
        raise DesignError("CONFOUNDING: each treatment must cross at least two batches")
    if any(len(s)<2 for s in batch_treatments.values()):
        raise DesignError("CONFOUNDING: each batch must contain multiple treatments")
    X=np.asarray(x, float)
    if np.linalg.matrix_rank(X) < X.shape[1] or np.linalg.cond(X)>1e8:
        raise DesignError("RANK: treatment response surface not identifiable")
    return X, np.asarray(y,float), np.asarray(batch), np.asarray(donor)


def _covariance(batch, donor, v):
    # Correctly correlated independent vessels; no nested explant duplication.
    return (v[0]*(batch[:,None]==batch[None,:]).astype(float)
          + v[1]*(donor[:,None]==donor[None,:]).astype(float)
          + v[2]*np.eye(len(batch)))


def _gls(X, y, C, *, reml=True):
    cf=cho_factor(C, lower=True, check_finite=True)
    cx=cho_solve(cf,X); cy=cho_solve(cf,y)
    information=X.T@cx
    if np.linalg.cond(information)>1e12:
        raise DesignError("NUMERICAL_RANK: unstable fixed effects")
    ci=cho_factor(information,lower=True)
    beta=cho_solve(ci,X.T@cy)
    covbeta=cho_solve(ci,np.eye(X.shape[1]))
    residual=y-X@beta
    quadratic=float(residual@cho_solve(cf,residual))
    logdetC=2*float(np.log(np.diag(cf[0])).sum())
    logdetI=2*float(np.log(np.diag(ci[0])).sum())
    nll=.5*(logdetC+(logdetI if reml else 0)+quadratic+(len(y)-X.shape[1])*math.log(2*math.pi))
    return float(nll), beta, covbeta


@dataclass
class HierarchicalFit:
    beta: np.ndarray
    covariance_beta: np.ndarray
    variance: np.ndarray  # batch, donor, residual, in original outcome units
    convergence: bool
    message: str
    n_vessels: int
    n_batches: int
    n_donors: int


def fit_hierarchical(rows):
    """Crossed random-intercept Gaussian REML fit; no variance identifiability guarantee.

    No fixed random effects are predicted for known groups. Only predictions of
    new batches AND new donors have marginal uncertainty described by predict_new.
    """
    X,y,b,d=_design(rows)
    v0=max(float(np.var(y)),1e-6)
    def objective(logv):
        try:
            return _gls(X,y,_covariance(b,d,np.exp(logv)))[0]
        except (np.linalg.LinAlgError,DesignError,ValueError,FloatingPointError):
            return 1e100
    initial=np.log([v0*.2,v0*.2,v0*.6])
    opt=minimize(objective, initial,method="L-BFGS-B",bounds=[(-16,3)]*3,
                 options={"maxiter":160,"ftol":1e-10})
    if not opt.success or not math.isfinite(opt.fun):
        raise DesignError("OPTIMISATION: variance likelihood did not converge")
    variance=np.exp(opt.x)
    _, beta, covbeta=_gls(X,y,_covariance(b,d,variance))
    return HierarchicalFit(beta,covbeta,variance,True,str(opt.message),len(y),len(set(b)),len(set(d)))


def predict_new(fit, factors, *, level=.90):
    """Marginal future independent vessel in NEW batch and NEW donor.

    The intervals are model-based, NOT empirically calibrated; latent treatment
    function uncertainty excludes batch/donor/residual terms.
    """
    z=np.asarray(factors,float)
    if z.ndim!=2 or z.shape[1]!=2 or not np.isfinite(z).all() or np.any(z<0) or np.any(z>1):
        raise DesignError("PREDICTION_REGION: unsupported factor values")
    if not (0<level<1):raise DesignError("COVERAGE_LEVEL: invalid nominal level")
    a,c=z[:,0],z[:,1]
    X=np.column_stack([np.ones(len(a)),a,c,a*a,c*c,a*c])
    mu=X@fit.beta
    latent_var=np.einsum("ij,jk,ik->i",X,fit.covariance_beta,X)
    total=latent_var+float(fit.variance.sum())
    if np.any(total<=0) or not np.isfinite(total).all():
        raise DesignError("NUMERICAL_VARIANCE: invalid predictive uncertainty")
    std=np.sqrt(total)
    width=norm.ppf((1+level)/2)*std
    return {"mean":mu, "future_std":std, "latent_function_std":np.sqrt(np.maximum(latent_var,0)),
            "lower":mu-width,"upper":mu+width,
            "estimand":"new independent vessel, new preparation batch, new donor",
            "calibration":"not established"}


def grouped_coverage(rows, *, group="batch_id", level=.90):
    """Leave-one-group-out diagnostic: one prediction per held-out vessel, no leakage."""
    if group not in {"batch_id","donor_id"}:
        raise DesignError("HOLDOUT: only independent batch/donor grouping supported")
    ids=sorted({r[group] for r in rows})
    if len(ids)<4: raise DesignError("HOLDOUT: at least four groups required")
    results=[]
    for held in ids:
        train=[r for r in rows if r[group]!=held]
        test=[r for r in rows if r[group]==held]
        try:
            fit=fit_hierarchical(train)
            p=predict_new(fit,[r["factors"] for r in test],level=level)
            truth=np.array([r["y"] for r in test])
            coverage=float(np.mean((truth>=p["lower"]) & (truth<=p["upper"])))
            logscore=float(np.mean(norm.logpdf(truth,loc=p["mean"],scale=p["future_std"])))
            rmse=float(np.sqrt(np.mean((truth-p["mean"])**2)))
            results.append({"held_out_group":held,"n":len(test),"coverage":coverage,
                            "mean_log_predictive_density":logscore,"rmse":rmse,
                            "variance_estimates":fit.variance.tolist()})
        except DesignError as exc:
            results.append({"held_out_group":held,"n":len(test),"failure":str(exc)})
    good=[q for q in results if "coverage" in q]
    return {"group":group,"folds":results,"successful_folds":len(good),
            "failed_folds":len(results)-len(good),
            "coverage":sum(q["coverage"]*q["n"] for q in good)/sum(q["n"] for q in good) if good else None,
            "calibration":"synthetic cross-validation only; grouped folds share training data"}


def count_baselines(counts, exposures):
    """Intercept-only marginal Poisson and negative-binomial diagnostics.

    Not a hierarchical count model. Independent-vessel count outcomes only.
    Excess zeros flagged, never silently absorbed as missing or contamination.
    """
    try:
        y=np.asarray(counts,dtype=float)
    except (TypeError,ValueError) as exc:
        raise DesignError("COUNT_OUTCOME: numeric integer counts required") from exc
    try:
        e=np.asarray(exposures,dtype=float)
    except (TypeError,ValueError) as exc:
        raise DesignError("COUNT_EXPOSURE: positive numeric exposure required") from exc
    if y.ndim!=1 or len(y)<5 or e.shape!=y.shape or not np.isfinite(e).all() or np.any(e<=0):
        raise DesignError("COUNT_EXPOSURE: invalid positive exposure")
    if np.any(y<0) or np.any(y!=np.floor(y)) or not np.isfinite(y).all():
        raise DesignError("COUNT_OUTCOME: finite nonnegative integer counts required")
    rate=float(y.sum()/e.sum())
    if rate<=0:raise DesignError("COUNT_DEGENERATE: no positive count to estimate rate")
    mean=rate*e
    poisson=float(np.sum(y*np.log(mean)-mean-gammaln(y+1)))
    def negative_binomial(logk):
        k=math.exp(logk)
        return float(np.sum(gammaln(y+k)-gammaln(k)-gammaln(y+1)
                   +k*np.log(k/(k+mean))+y*np.log(mean/(k+mean))))
    opt=minimize_scalar(lambda z:-negative_binomial(z),bounds=(-7,12),method="bounded")
    return {"poisson_log_likelihood":poisson,"negative_binomial_log_likelihood":-float(opt.fun),
            "estimated_count_rate":rate,"estimated_dispersion":math.exp(opt.x),
            "observed_zero_fraction":float(np.mean(y==0)),"poisson_expected_zero_fraction":float(np.mean(np.exp(-mean))),
            "status":"intercept-only diagnostics; clustering, zero inflation and treatment effects not modelled"}


def proportion_baselines(numerators, denominators):
    """Intercept-only binomial and beta-binomial diagnostics; denominators preserved."""
    try:
        k=np.asarray(numerators,dtype=float)
        n=np.asarray(denominators,dtype=float)
    except (TypeError,ValueError) as exc:
        raise DesignError("PROPORTION_SHAPE: numeric counts and denominators required") from exc
    if k.ndim!=1 or len(k)<5 or n.shape!=k.shape or not np.isfinite(k).all() or not np.isfinite(n).all():
        raise DesignError("PROPORTION_SHAPE: invalid data")
    if np.any(n<=0) or np.any(k<0) or np.any(k>n) or np.any(k!=np.floor(k)) or np.any(n!=np.floor(n)):
        raise DesignError("DENOMINATOR: integer 0 <= numerator <= eligible denominator required")
    p=float(k.sum()/n.sum())
    if not (0<p<1):raise DesignError("PROPORTION_DEGENERATE: boundary rate unsupported")
    log_choose=gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
    binomial=float(np.sum(log_choose+k*np.log(p)+(n-k)*np.log1p(-p)))
    def bb(logphi):
        phi=math.exp(logphi)
        return float(np.sum(log_choose+betaln(k+p*phi,n-k+(1-p)*phi)-betaln(p*phi,(1-p)*phi)))
    opt=minimize_scalar(lambda z:-bb(z),bounds=(-6,12),method="bounded")
    return {"binomial_log_likelihood":binomial,"beta_binomial_log_likelihood":-float(opt.fun),
            "observed_successes":int(k.sum()),"eligible_denominator":int(n.sum()),
            "p":p,"estimated_concentration":math.exp(opt.x),
            "status":"intercept-only diagnostics; no hierarchical, contaminated or censored outcomes inferred"}


def safe_design_intent(*, model_calibrated=False, seed=11):
    """No uncalibrated expected-improvement optimisation. Safe numerical fallback only."""
    if model_calibrated:
        raise DesignError("ACQUISITION_UNSUPPORTED: hierarchical expected improvement not validated")
    return {"intent":"space-filling-reference","seed":seed,"authorised_for_laboratory":False,
            "reason":"hierarchical acquisition remains unvalidated; no treatment dose supplied"}
