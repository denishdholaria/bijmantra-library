import copy
import sys
import unittest
from pathlib import Path

import numpy as np
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import Matern

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "prototype"))
from bto003 import InvalidExperiment
from bto005 import synthetic_records, curate, fit_replicates, predict


class IndependentNumericalReferences(unittest.TestCase):
    def test_analytic_duplicate_coordinate_posterior(self):
        # Fixed kernel, known heterogeneous noise: compare with linear algebra.
        X = np.array([[.1], [.1], [.7], [.7], [.9]])
        y = np.array([.22, .31, .62, .58, .81])
        variance = np.array([.04, .09, .01, .04, .02])
        target = np.array([[.1], [.4], [.9]])
        kernel = Matern(length_scale=.4, nu=2.5)
        noisy_covariance = kernel(X) + np.diag(variance)
        expected = kernel(target, X) @ np.linalg.solve(noisy_covariance, y)
        gp = GaussianProcessRegressor(kernel=kernel, alpha=variance,
                                      optimizer=None, normalize_y=False)
        gp.fit(X, y)
        np.testing.assert_allclose(gp.predict(target), expected, rtol=1e-9, atol=1e-9)
        self.assertTrue(np.all(np.linalg.eigvalsh(noisy_covariance) > 0))

    def test_extreme_noise_vector_remains_finite(self):
        domain, rows = synthetic_records(13)
        rows[0]["known_noise_variance"] = 1e-9
        rows[1]["known_noise_variance"] = 1000.
        curated = curate(domain, rows)
        gp, diag = fit_replicates(domain, curated)
        p = predict(gp, domain, curated["X"][:3],
                    new_observation_variance=curated["noise_variance"][:3])
        self.assertTrue(np.isfinite(p["future_observation_std"]).all())
        self.assertGreater(diag["normalized_alpha_range"][1],
                           diag["normalized_alpha_range"][0])

    def test_batch_treatment_confounding_rejected(self):
        domain, rows = synthetic_records(11)
        a = copy.deepcopy(rows)
        for record in a:
            record["batch_id"] = "batch-for-" + record["treatment_id"]
        with self.assertRaisesRegex(InvalidExperiment, "confounded"):
            curate(domain, a)

    def test_incomplete_endpoint_rejected(self):
        domain, rows = synthetic_records(11)
        a = copy.deepcopy(rows)
        a[0]["observations"] = a[0]["observations"][:1]
        with self.assertRaises(InvalidExperiment):
            curate(domain, a)

    def test_measurements_and_explants_not_independent(self):
        domain, rows = synthetic_records(11)
        curated = curate(domain, rows)
        self.assertEqual(curated["independent_units"], 24)
        self.assertEqual(curated["observations_total"], 48)
        self.assertEqual(curated["nested_explants"], 48)

    def test_nonfinite_noise_rejected(self):
        domain, rows = synthetic_records(11)
        a = copy.deepcopy(rows)
        a[0]["known_noise_variance"] = float("inf")
        with self.assertRaises(InvalidExperiment):
            curate(domain, a)

    def test_zero_known_noise_rejected(self):
        domain, rows = synthetic_records(11)
        a = copy.deepcopy(rows)
        a[0]["known_noise_variance"] = 0.
        with self.assertRaises(InvalidExperiment):
            curate(domain, a)


if __name__ == "__main__":
    unittest.main()
