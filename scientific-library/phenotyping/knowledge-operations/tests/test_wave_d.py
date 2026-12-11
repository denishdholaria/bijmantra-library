#!/usr/bin/env python3
"""Mission 044 tests: four-question demonstration + dashboard separation."""
import sys, unittest
sys.path.insert(0, str(__file__).rsplit("/tests/", 1)[0])
sys.path.insert(0, str(__file__).rsplit("/tests/", 1)[0] + "/demonstrations")
import index as idx  # noqa: E402
import run_questions as rq  # noqa: E402

class Test044(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = idx.build_index(); cls.answers = rq.answer_questions(cls.index); cls.dash = rq.dashboard(cls.index)
    def test_four_questions(self):
        self.assertEqual(len(self.answers), 4)
        self.assertTrue(all(a["question"] for a in self.answers))
    def test_q1_verdicts(self):
        vs = [c["verdict"] for c in self.answers[0]["comparisons"]]
        self.assertEqual(vs, ["different_endpoint", "different_endpoint"])
    def test_q2_versions_preserved(self):
        codes = {v["local_code"] for v in self.answers[1]["blast_variables"]}
        self.assertTrue(any(c.startswith("neck-blast-lesion-class-2012") for c in codes))
        self.assertEqual(self.answers[1]["comparison_2012_vs_2013"]["verdict"], "incompatible_scale")
    def test_q3_verdicts(self):
        vs = [c["verdict"] for c in self.answers[2]["comparisons"]]
        self.assertEqual(vs, ["incompatible_scale", "incompatible_scale", "different_endpoint"])
    def test_q4_rights_unverified(self):
        for crop, rows in self.answers[3]["rights"].items():
            self.assertTrue(rows and all(r["rights_state"] == "unverified" for r in rows))
    def test_dashboard_separated(self):
        d = self.dash
        self.assertIsNone(d["integrated_score"])
        self.assertEqual(d["reviewer_status"]["reviewed_equivalent_count"], 0)
        self.assertEqual(d["technical_integrity"]["records_indexed"], self.index["counts"]["records"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
