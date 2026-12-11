"""CO358-003 regression: upstream source metadata, classification drift, human gates."""
import unittest

from audit_upstream_release import analyze


class UpstreamSnapshotReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = analyze()

    def test_identifier_sets_complete_and_immutable(self):
        a = self.audit
        self.assertEqual(a["comparison_rows"], 561)
        self.assertTrue(a["id_set_matches"])
        self.assertEqual(a["source_context_standard_claims"], 55)

    def test_upstream_dates_are_preserved(self):
        a = self.audit
        self.assertEqual(sum(a["upstream_dates"].values()), 561)
        self.assertEqual(a["upstream_dates"]["30/08/2021"], 279)
        self.assertEqual(a["upstream_dates"]["20-May-19"], 281)
        self.assertEqual(a["upstream_dates"]["20/05/2019"], 1)

    def test_priority_queue_and_approval_separation(self):
        a = self.audit
        self.assertEqual(a["priority_review_count"], {"P0": 7, "P1": 9, "P2": 39})
        self.assertEqual(a["status"], "candidate_evidence_not_approved")
        self.assertTrue(a["no_exact_semantic_mappings_approved"])

    def test_source_status_cardinality(self):
        a = self.audit
        self.assertEqual(a["status_distribution"]["Obsolete"], 282)
        self.assertEqual(a["status_distribution"][""], 224)
        self.assertEqual(sum(n for k, n in a["status_distribution"].items()
                             if k.startswith("Standard for ")), 55)

    def test_six_known_source_differences_remain_explicit(self):
        a = self.audit
        self.assertEqual(a["differences_by_field"], {"scale_id": 1, "trait_class": 5})
        self.assertEqual(len(a["differences"]), 6)
        scale = [d for d in a["differences"] if d["field"] == "scale_id"]
        self.assertEqual(scale, [{
            "variable_id": "CO_358:0001345", "field": "scale_id",
            "workbook_value": "CO_358:0001066",
            "upstream_value": "CO_358:0000054",
        }])
        self.assertEqual(
            {d["variable_id"] for d in a["differences"] if d["field"] == "trait_class"},
            {"CO_358:0000079", "CO_358:0000082", "CO_358:0000132",
             "CO_358:0000416", "CO_358:0000430"},
        )

    def test_classification_mismatches_are_reported(self):
        a = self.audit
        self.assertNotEqual(a["local_trait_class_counts"], a["upstream_trait_class_counts"])
        self.assertGreater(a["differences_by_field"].get("trait_class", 0), 0)
        self.assertTrue(all(set(d) == {"variable_id", "field", "workbook_value", "upstream_value"}
                            for d in a["differences"]))


if __name__ == "__main__":
    unittest.main()
