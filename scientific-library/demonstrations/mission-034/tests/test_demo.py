#!/usr/bin/env python3
"""Mission 034 demo tests: positive workflow + fail-closed negative cases.
Run: python -m unittest discover -s scientific-library/demonstrations/mission-034/tests -v
Requires BTO prototype deps (numpy/scipy) from bayesian-optimisation/prototype/requirements.txt."""
import copy, json, sys, unittest
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import run_demo  # noqa: E402

FIXTURE = HERE.parent / "fixtures/synthetic-study.json"
BASE = json.loads(FIXTURE.read_text())

def fresh(): return copy.deepcopy(BASE)

class Positive(unittest.TestCase):
    def test_full_workflow(self):
        r = run_demo.run(FIXTURE)
        self.assertTrue(r["synthetic_only"]); self.assertFalse(r["scientific_approval"])
        self.assertEqual(r["audit"]["vessels_total"], 90)
        self.assertEqual(r["audit"]["vessels_included"] + len(r["audit"]["vessels_excluded"]), 90)
        self.assertGreaterEqual(r["model"]["n_vessels"], 24)
        self.assertEqual(len(r["model"]["beta"]), 6)
        self.assertEqual(r["grouped_validation_leave_one_batch_out"]["failed_folds"], 0)
        c = r["candidate_next_experiment_proposal"]["ucb_candidate"]
        self.assertTrue(all(0 <= x <= 1 for x in c["factors"]))
    def test_reproducible(self):
        a = json.dumps(run_demo.run(FIXTURE), sort_keys=True)
        b = json.dumps(run_demo.run(FIXTURE), sort_keys=True)
        self.assertEqual(a, b)

class Negative(unittest.TestCase):
    def expect(self, code, mutate):
        s = fresh(); mutate(s)
        with self.assertRaises(Exception) as cm:
            rows, _ = run_demo.validate_and_aggregate(s)
            run_demo.bto006.fit_hierarchical(rows)
        self.assertIn(code, str(cm.exception))
    def test_duplicate_unit(self):
        self.expect("IDENTITY", lambda s: s["vessels"].__setitem__(1, {**s["vessels"][1], "unit_id": s["vessels"][0]["unit_id"], "explants": [{**e, "vessel_ref": s["vessels"][0]["unit_id"]} for e in s["vessels"][1]["explants"]]}))
    def test_duplicate_assignment(self):
        def m(s): s["vessels"][1]["assignment_id"] = s["vessels"][0]["assignment_id"]
        self.expect("IDENTITY", m)
    def test_missing_donor(self):
        def m(s): s["vessels"][0]["donor_id"] = ""
        self.expect("GROUP_ID", m)
    def test_factor_domain(self):
        def m(s): s["vessels"][0]["factors"] = [1.5, 0.5]
        self.expect("FACTOR_DOMAIN", m)
    def test_missing_as_zero(self):
        def m(s):
            e = s["vessels"][0]["explants"][0]; e["endpoint_status"] = "missing"; e["value"] = 0
        self.expect("MISSINGNESS_AS_ZERO", m)
    def test_invalid_observation_ref(self):
        def m(s): s["vessels"][0]["explants"][0]["vessel_ref"] = "no-such-vessel"
        self.expect("OBSERVATION_REF", m)
    def test_explants_as_units(self):
        # flatten: explant ids promoted to vessel unit_ids sharing one assignment -> IDENTITY/EXPLANT_AS_UNIT fail-closed
        def m(s):
            flat = []
            for v in s["vessels"][:30]:
                for e in v["explants"]:
                    flat.append({"unit_id": e["explant_id"], "assignment_id": v["assignment_id"],
                                 "treatment_id": v["treatment_id"], "factors": v["factors"],
                                 "batch_id": v["batch_id"], "donor_id": v["donor_id"],
                                 "explants": [{**e, "vessel_ref": e["explant_id"]}]})
            s["vessels"] = flat
        self.expect("EXPLANT_AS_UNIT", m)
    def test_insufficient_units(self):
        def m(s): s["vessels"] = s["vessels"][:10]
        self.expect("INSUFFICIENT_UNITS", m)
    def test_batch_confounding(self):
        self.expect("CONFOUNDING", lambda s: [v.__setitem__("batch_id", f"batch-{v['treatment_id']}") for v in s["vessels"]])

if __name__ == "__main__":
    unittest.main(verbosity=2)
