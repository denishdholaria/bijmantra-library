"""Independent finite-sample synthetic references for BTO-006; no biological observations."""
import copy
import sys
import unittest
from pathlib import Path

import numpy as np
from scipy.stats import binom, poisson

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"prototype"))
from bto006 import (DesignError, synthetic_hierarchy, fit_hierarchical,
                    grouped_coverage, predict_new, count_baselines,
                    proportion_baselines, safe_design_intent, _gls, _covariance)


class HierarchicalNumericalReferences(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.truth=synthetic_hierarchy(33)

    def test_independently_randomised_vessels(self):
        self.assertEqual(len(self.rows),90)
        self.assertEqual(len({r['unit_id'] for r in self.rows}),90)
        self.assertEqual(len({r['assignment_id'] for r in self.rows}),90)
        self.assertEqual(len({r['treatment_id'] for r in self.rows}),10)

    def test_seed_reproducibility(self):
        self.assertEqual(self.rows,synthetic_hierarchy(33)[0])

    def test_reml_fixed_variance_against_independent_reference(self):
        X=np.array([[1,0],[1,1],[1,2],[1,3],[1,4]],float)
        y=np.array([.3,.9,2.0,2.7,3.4],float)
        C=np.array([[.4,.1,0,0,0],[.1,.4,0,0,0],[0,0,.4,.1,0],
                    [0,0,.1,.4,0],[0,0,0,0,.4]],float)
        got, beta, covariance=_gls(X,y,C)
        inverse=np.linalg.inv(C)
        info=np.linalg.inv(X.T@inverse@X)
        want=info@X.T@inverse@y
        np.testing.assert_allclose(beta,want,atol=1e-10)
        np.testing.assert_allclose(covariance,info,atol=1e-10)
        residual=y-X@want
        expected=.5*(np.linalg.slogdet(C)[1]+np.linalg.slogdet(X.T@inverse@X)[1]
                    +residual@inverse@residual+(len(y)-X.shape[1])*np.log(2*np.pi))
        self.assertAlmostEqual(got,expected,places=9)

    def test_covariance_positive_definite_and_correlated(self):
        b=np.array(['a','a','b','b']);d=np.array(['x','y','x','y'])
        C=_covariance(b,d,np.array([.2,.1,.05]))
        self.assertAlmostEqual(C[0,1],.2)
        self.assertAlmostEqual(C[0,2],.1)
        self.assertTrue(np.linalg.eigvalsh(C).min()>0)

    def test_variances_estimated_not_supplied(self):
        fit=fit_hierarchical(self.rows)
        self.assertEqual(len(fit.variance),3)
        self.assertTrue(np.all(np.isfinite(fit.variance)))
        self.assertTrue(np.all(fit.variance>0))
        self.assertEqual(fit.n_vessels,90)

    def test_prediction_distinguishes_latent_and_new_vessel(self):
        fit=fit_hierarchical(self.rows)
        pred=predict_new(fit,[[.2,.3],[.8,.7]])
        self.assertTrue(np.all(pred['future_std']>pred['latent_function_std']))
        self.assertTrue(np.all(pred['lower']<pred['upper']))
        self.assertEqual(pred['calibration'],'not established')

    def test_batch_holdout_no_fold_omitted(self):
        out=grouped_coverage(self.rows)
        self.assertEqual(len(out['folds']),6)
        self.assertEqual(out['successful_folds'],6)
        self.assertTrue(0<=out['coverage']<=1)
        self.assertEqual(sum(q['n'] for q in out['folds']),90)

    def test_donor_holdout_preserves_folds(self):
        out=grouped_coverage(self.rows,group='donor_id')
        self.assertEqual(len(out['folds']),5)
        self.assertEqual(sum(q['n'] for q in out['folds']),90)
        self.assertTrue(0<=out['coverage']<=1)

    def test_malformed_factor_has_explicit_error_class(self):
        rows=copy.deepcopy(self.rows)
        rows[0]['factors']=['not-a-number', .3]
        with self.assertRaisesRegex(DesignError,'FACTOR_DOMAIN'):
            fit_hierarchical(rows)

    def test_malformed_likelihood_observations_classified(self):
        with self.assertRaisesRegex(DesignError,'COUNT_OUTCOME'):
            count_baselines([0,1,'bad',3,4],[1]*5)
        with self.assertRaisesRegex(DesignError,'PROPORTION_SHAPE'):
            proportion_baselines([0,1,'bad',3,4],[6]*5)

    def test_exact_treatment_batch_confounding_rejected(self):
        rows=copy.deepcopy(self.rows)
        for r in rows:r['batch_id']='isolated-'+r['treatment_id']
        with self.assertRaisesRegex(DesignError,'CONFOUNDING'):
            fit_hierarchical(rows)

    def test_unit_pseudoreplication_rejected(self):
        rows=copy.deepcopy(self.rows)
        rows[1]['unit_id']=rows[0]['unit_id']
        with self.assertRaisesRegex(DesignError,'IDENTITY'):
            fit_hierarchical(rows)

    def test_nonnumeric_or_nan_excluded(self):
        for value in (float('nan'),float('inf')):
            rows=copy.deepcopy(self.rows)
            rows[0]['y']=value
            with self.assertRaisesRegex(DesignError,'OUTCOME'):
                fit_hierarchical(rows)

    def test_missing_endpoint_blocked(self):
        rows=copy.deepcopy(self.rows)
        rows[0]['endpoint_status']='contaminated'
        with self.assertRaisesRegex(DesignError,'MISSINGNESS'):
            fit_hierarchical(rows)

    def test_prediction_outside_domain_rejected(self):
        fit=fit_hierarchical(self.rows)
        with self.assertRaisesRegex(DesignError,'PREDICTION_REGION'):
            predict_new(fit,[[1.1,.1]])

    def test_unvalidated_acquisition_fail_closed(self):
        self.assertFalse(safe_design_intent()['authorised_for_laboratory'])
        with self.assertRaisesRegex(DesignError,'ACQUISITION_UNSUPPORTED'):
            safe_design_intent(model_calibrated=True)

    def test_count_likelihood_external_poisson_reference(self):
        y=[0,1,2,3,4,5];e=[1,1,1,2,2,3]
        out=count_baselines(y,e)
        rate=sum(y)/sum(e)
        self.assertAlmostEqual(out['poisson_log_likelihood'],sum(poisson.logpmf(k,rate*ex) for k,ex in zip(y,e)),places=9)
        self.assertTrue(np.isfinite(out['negative_binomial_log_likelihood']))

    def test_count_invalid_exposure_rejected(self):
        with self.assertRaisesRegex(DesignError,'COUNT_EXPOSURE'):
            count_baselines([0,1,2,3,4],[1,1,0,1,1])
        with self.assertRaisesRegex(DesignError,'COUNT_OUTCOME'):
            count_baselines([0,1,2.5,3,4],[1]*5)

    def test_proportion_binomial_reference(self):
        k=[0,1,2,3,4];n=[6,6,6,6,6]
        out=proportion_baselines(k,n)
        p=sum(k)/sum(n)
        self.assertAlmostEqual(out['binomial_log_likelihood'],sum(binom.logpmf(ki,ni,p) for ki,ni in zip(k,n)),places=9)
        self.assertEqual(out['eligible_denominator'],30)

    def test_invalid_numerator_denominator_rejected(self):
        with self.assertRaisesRegex(DesignError,'DENOMINATOR'):
            proportion_baselines([0,1,8,3,4],[6]*5)
        with self.assertRaisesRegex(DesignError,'DENOMINATOR'):
            proportion_baselines([0,-1,2,3,4],[6]*5)


if __name__=='__main__':unittest.main()
