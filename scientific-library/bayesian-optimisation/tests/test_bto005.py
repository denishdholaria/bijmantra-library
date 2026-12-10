import copy
import unittest
import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "prototype"))
from bto003 import InvalidExperiment
from bto005 import synthetic_records, curate, fit_replicates, predict, calibration, propose_action, paired_benchmark


class TestReplicateAware(unittest.TestCase):
    def setUp(self):
        self.domain, self.rows = synthetic_records(11)
        self.dataset = curate(self.domain, self.rows)

    def test_distinct_units_duplicate_factors(self):
        self.assertEqual(len(self.rows), 24)
        self.assertEqual(self.dataset["independent_units"], 24)
        self.assertEqual(self.dataset["nested_explants"], 48)
        self.assertEqual(self.dataset["observations_total"], 48)
        self.assertEqual(len(np.unique(self.dataset["X"], axis=0)), 8)
        self.assertEqual(set(self.dataset["replicate_counts"].values()), {3})

    def test_seed_replay(self):
        _, second = synthetic_records(11)
        self.assertEqual(self.rows, second)

    def test_valid_replicates_model(self):
        gp, diag = fit_replicates(self.domain, self.dataset)
        self.assertEqual(diag["n_independent_vessels"], 24)
        self.assertEqual(diag["n_unique_treatments"], 8)
        res = predict(gp, self.domain, self.dataset["X"][:3],
                      new_observation_variance=self.dataset["noise_variance"][:3])
        self.assertTrue(np.all(res["future_observation_std"] >= res["latent_std"]))

    def test_distinct_noise(self):
        self.assertGreater(np.ptp(self.dataset["noise_variance"]), 0)

    def test_fail_duplicate_vessel(self):
        a = copy.deepcopy(self.rows)
        a[1]["unit_id"] = a[0]["unit_id"]
        with self.assertRaises(InvalidExperiment): curate(self.domain, a)

    def test_fail_duplicate_assignment(self):
        a = copy.deepcopy(self.rows)
        a[1]["assignment_id"] = a[0]["assignment_id"]
        with self.assertRaises(InvalidExperiment): curate(self.domain, a)

    def test_fail_duplicate_nested_explant(self):
        a = copy.deepcopy(self.rows)
        a[1]["explants"][0] = a[0]["explants"][0]
        with self.assertRaises(InvalidExperiment): curate(self.domain, a)

    def test_fail_repeat_time(self):
        a = copy.deepcopy(self.rows)
        a[1]["observations"][1]["day"] = 14
        with self.assertRaises(InvalidExperiment): curate(self.domain, a)

    def test_batch_randomization_not_falsely_independent(self):
        a = copy.deepcopy(self.rows)
        a[0]["randomization_unit"] = "batch"
        with self.assertRaises(InvalidExperiment): curate(self.domain, a)

    def test_fail_undeclared_block(self):
        a = copy.deepcopy(self.rows)
        a[0]["block_id"] = None
        with self.assertRaises(InvalidExperiment): curate(self.domain, a)

    def test_contamination_and_missing(self):
        d, r = synthetic_records(11, contaminated=True)
        c = curate(d, r)
        self.assertEqual(c["independent_units"], 22)
        self.assertEqual(c["total_vessels"], 24)
        self.assertEqual({x["reason"] for x in c["excluded"]}, {"contaminated", "missing"})

    def test_nonfinite_rejected(self):
        a = copy.deepcopy(self.rows)
        a[0]["observations"][1]["value"] = float("nan")
        with self.assertRaises(InvalidExperiment): curate(self.domain, a)

    def test_missing_factor_not_imputed(self):
        a = copy.deepcopy(self.rows)
        a[0]["factors"] = [None, .3]
        with self.assertRaises((InvalidExperiment, TypeError, ValueError)): curate(self.domain, a)

    def test_underestimated_noise_rejected(self):
        a = copy.deepcopy(self.rows)
        a[0]["known_noise_variance"] = 0
        with self.assertRaises(InvalidExperiment): curate(self.domain, a)

    def test_calibration_vessel_and_batch(self):
        for group in ("unit_id", "batch_id", "donor_id"):
            r = calibration(self.domain, self.dataset, grouping=group, splits=4)
            self.assertGreater(r["successful_folds"], 0, group)
            self.assertTrue(0 <= r["coverage_90"] <= 1)

    def test_unavailable_round_holdout(self):
        with self.assertRaises(InvalidExperiment): calibration(self.domain, self.dataset, grouping="round_id")

    def test_strong_batch_effect_misspecification_report(self):
        d, r = synthetic_records(33, batch_effect=.6)
        c = curate(d, r)
        cv = calibration(d, c, grouping="batch_id", splits=4)
        self.assertEqual(cv["calibration"].split(";")[0], "synthetic empirical check only")

    def test_proposal_identity_and_replicate(self):
        x = propose_action(self.domain, self.dataset, action="explore", new_unit_id="fresh-25")
        self.assertFalse(x["scientific_approval"])
        y = propose_action(self.domain, self.dataset, action="replicate_existing", new_unit_id="fresh-26")
        self.assertEqual(y["prediction"], None)
        z = propose_action(self.domain, self.dataset, action="control", control_id="toy-treatment-0",
                           new_unit_id="fresh-27")
        self.assertEqual(z["action"], "control")
        with self.assertRaises(InvalidExperiment):
            propose_action(self.domain, self.dataset, action="replicate_existing",
                           new_unit_id=self.rows[0]["unit_id"])

    def test_benchmark_budgets(self):
        r = paired_benchmark(seeds=(11,23), steps=2)
        self.assertEqual(len(r), 16)
        self.assertEqual({x["independent_vessel_budget"] for x in r}, {10})
        self.assertEqual({x["n_observations"] for x in r}, {10})


if __name__ == "__main__":
    unittest.main()
