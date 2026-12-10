"""Reproducible synthetic-only grouped-uncertainty benchmark, no treatments recommended."""
from __future__ import annotations
import hashlib
import json
import platform
from pathlib import Path
import numpy as np
from scipy.stats import norm
from importlib import metadata
from bto006 import synthetic_hierarchy, grouped_coverage


def naive_batch_holdout(rows, level=.90):
    """Misspecified independent-vessel ordinary least squares negative control."""
    folds=[]
    for held in sorted({r['batch_id'] for r in rows}):
        train=[r for r in rows if r['batch_id']!=held]
        test=[r for r in rows if r['batch_id']==held]
        def phi(records):
            z=np.array([r['factors'] for r in records])
            a,c=z[:,0],z[:,1]
            return np.column_stack([np.ones(len(a)),a,c,a*a,c*c,a*c])
        X,Y=phi(train),np.array([r['y'] for r in train])
        XT,YT=phi(test),np.array([r['y'] for r in test])
        beta=np.linalg.lstsq(X,Y,rcond=None)[0]
        resid=Y-X@beta
        variance=float(resid@resid/(len(Y)-X.shape[1]))
        std=np.sqrt(variance*(1+np.einsum('ij,jk,ik->i',XT,np.linalg.inv(X.T@X),XT)))
        mu=XT@beta
        width=norm.ppf((1+level)/2)*std
        folds.append({'group':held,'n':len(test),'coverage':float(np.mean(abs(YT-mu)<=width)),
                      'mean_log_predictive_density':float(np.mean(norm.logpdf(YT,loc=mu,scale=std)))})
    return {'coverage':sum(f['coverage']*f['n'] for f in folds)/sum(f['n'] for f in folds),
            'folds':folds}


def main():
    scenarios=[]
    for batch_sd in (0.0,.35,.60):
        for seed in (11,23,33,41):
            rows,truth=synthetic_hierarchy(seed,batch_sd=batch_sd)
            hierarchical=grouped_coverage(rows)
            naive=naive_batch_holdout(rows)
            donor=grouped_coverage(rows,group='donor_id')
            scenarios.append({'seed':seed,'true_variance_components':truth,
                              'batch_sd':batch_sd,'n_independent_vessels':len(rows),
                              'hierarchical':hierarchical,'donor_grouped':donor,'naive_independent':naive})
    by_strength=[]
    for sd in (0.,.35,.60):
        matched=[r for r in scenarios if r['batch_sd']==sd]
        by_strength.append({'batch_sd':sd,
            'hierarchical_mean_coverage':float(np.mean([r['hierarchical']['coverage'] for r in matched])),
            'naive_mean_coverage':float(np.mean([r['naive_independent']['coverage'] for r in matched])),
            'donor_group_mean_coverage':float(np.mean([r['donor_grouped']['coverage'] for r in matched])),
            'donor_failed_folds':sum(r['donor_grouped']['failed_folds'] for r in matched),
            'campaign_repetitions':len(matched),
            'all_folds_succeeded':all(r['hierarchical']['failed_folds']==0 for r in matched)})
    report={'mission':'BTO-006','synthetic_only':True,'calibration_approved':False,
            'scenario_summary':by_strength,'scenarios':scenarios,
            'method':'leave-one-batch-out; marginal new-batch/new-donor mixed-effects prediction; naive OLS negative control',
            'limitations':['4 random seeds are not independent field validation',
                           'donor groups recur across folds: new-donor marginal prediction is conservative',
                           'same fitted-model assumptions generate data except finite sample effects',
                           'no hierarchical GP or calibrated treatment acquisition',
                           'no count/proportion hierarchical prediction or laboratory efficacy'],
            'environment':{'python':platform.python_version(),
                           'versions':{p:metadata.version(p) for p in ('numpy','scipy','scikit-learn')},
                           'precision':'float64'}}
    canonical=json.dumps(report,sort_keys=True,separators=(',',':'),allow_nan=False)
    report['python_json_sha256']=hashlib.sha256(canonical.encode()).hexdigest()
    location=Path(__file__).parent/'bto006-results.json'
    location.write_text(json.dumps(report,indent=2,sort_keys=True,allow_nan=False)+'\n',encoding='utf-8')
    print(json.dumps({'summary':by_strength,'output':str(location),'sha256':report['python_json_sha256']},indent=2))


if __name__=='__main__':main()
