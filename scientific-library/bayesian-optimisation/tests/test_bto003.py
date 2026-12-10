import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"prototype"))
from bto003 import (Domain,InvalidExperiment,candidates,fit_gp,acquisition,
                    propose,benchmark,adapt_bto002,branin,load_validated_bto002)
import numpy as np

class BTO003Tests(unittest.TestCase):
    def setUp(self):
        self.d=Domain(("a","b"),(0.,0.),(1.,1.))
        self.X=candidates(self.d,"sobol",8,17)
        self.y=-(self.X[:,0]-.3)**2-(self.X[:,1]-.6)**2

    def test_branin_reference_minimum(self):
        self.assertAlmostEqual(float(branin([(-math.pi+5)/15,12.275/15])),.397887,places=4)

    def test_baseline_replay(self):
        for kind in ("random","sobol","lhs"):
            self.assertTrue(np.array_equal(candidates(self.d,kind,16,37), candidates(self.d,kind,16,37)))
            self.assertTrue(all(self.d.feasible(x) for x in candidates(self.d,kind,16,37)))

    def test_deterministic_constraints(self):
        d=Domain(("a","b"),(0.,0.),(1.,1.),max_sum=.3)
        pts=candidates(d,"sobol",12,5)
        self.assertTrue(all(d.feasible(p) for p in pts))
        self.assertFalse(d.feasible([.2,.2]))

    def test_gp_prediction(self):
        gp,diag=fit_gp(self.d,self.X,self.y,noise_var=.0001,seed=7)
        mean,std=gp.predict(self.d.normalize(self.X),return_std=True)
        self.assertTrue(np.isfinite(mean).all() and (std>0).all())
        self.assertTrue(math.isfinite(diag["log_marginal_likelihood"]))

    def test_acquisitions(self):
        gp,_=fit_gp(self.d,self.X,self.y,seed=7)
        z=self.d.normalize(self.X)
        for method in ("ei","ucb","nei"):
            s,mean,std=acquisition(gp,z,z[:3],name=method,seed=19,draws=32)
            self.assertTrue(np.isfinite(s).all())
            if method!="ucb":self.assertTrue((s>=0).all())

    def test_pending_excluded(self):
        pending=candidates(self.d,"sobol",3,313)
        result=propose(self.d,self.X,self.y,seed=13,pending=pending)
        x=np.array(list(result["factors"].values()))
        self.assertTrue(self.d.feasible(x))
        self.assertGreater(np.min(np.linalg.norm(self.X-x,axis=1)),1e-8)
        self.assertGreater(np.min(np.linalg.norm(pending-x,axis=1)),1e-8)

    def test_bad_data_rejected(self):
        cases=[(self.X,np.full(8,.7),.01), (self.X,self.y.copy(),0),
               (np.vstack([self.X[0],self.X[0],self.X[2:]]),self.y,.01),
               (self.X,self.y.copy(),float("nan")), (self.X[:2],self.y[:2],.01)]
        for X,y,var in cases:
            with self.assertRaises(InvalidExperiment):fit_gp(self.d,X,y,noise_var=var)

    def test_invalid_bounds_and_constraints(self):
        for lo,hi in [(1,0),(1,1),(0,float("nan"))]:
            with self.assertRaises(InvalidExperiment):Domain(("x",),(lo,),(hi,))
        with self.assertRaises(InvalidExperiment):Domain(("a","b"),(.3,.3),(1.,1.),max_sum=.2)

    def test_empty_and_unavailable_batch(self):
        with self.assertRaises(InvalidExperiment):candidates(self.d,"random",0,1)
        with self.assertRaises(InvalidExperiment):propose(self.d,self.X,self.y,budget=2)
        with self.assertRaises(InvalidExperiment):propose(self.d,self.X,self.y,method="qLogNEI")

    def test_unvalidated_adapter_fails_closed(self):
        with self.assertRaises(InvalidExperiment):adapt_bto002({}, {}, {})

    def test_adapter_preserves_missing_not_zero(self):
        b={"contract_version":"0.1.0","tenant_id":"t","campaign":{"independent_unit_kind":"vessel"},
           "objective":{"experimental_unit":"vessel","variable_ref":{"id":"var","revision":1},"target_day":28},
           "factors":[{"id":"a"},{"id":"b"}],"units":[{"id":"v1","kind":"vessel","block_id":"block"}],
           "assignments":[{"vessel_id":"v1","recipe_ref":{"id":"r"}}],
           "recipes":[{"id":"r","levels":[{"factor_id":"a","value":.5}]}],
           "observations":[{"id":"o1","unit_id":"v1","variable_ref":{"id":"var","revision":1},
                            "day_after_inoculation":28,"status":"observed","value":.3}]}
        s={"bundle_contract_version":"0.1.0","tenant_id":"t","id":"snap","revision":1,
           "hash_profile":"bto-python-json-v0.1","records_sha256":"digest",
           "record_refs":[{"observation_id":"o1","revision":1}]}
        adapted=adapt_bto002(b,{},s,validated=True)
        self.assertIsNone(adapted["rows"][0]["features"]["b"])
        self.assertFalse(adapted["ready_for_gp"])

    def test_valid_upstream_fixture_adapter(self):
        result=load_validated_bto002()
        self.assertEqual(len(result["rows"]),2)
        self.assertFalse(result["ready_for_gp"])
        self.assertEqual(result["unit"],"vessel")

    def test_benchmark_budget(self):
        rows=benchmark(seed=21,kind="constrained-bowl",steps=2,initial=6)
        self.assertEqual({r["evaluations"] for r in rows},{8})
        self.assertEqual(sum(r["constraint_violations"] for r in rows),0)

if __name__=="__main__":unittest.main()
