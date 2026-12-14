"""CO358-004: deterministic, offline P0 research-gate regression."""
import csv
import json
from pathlib import Path
import unittest

from audit_upstream_release import analyze

HERE = Path(__file__).resolve().parent
EXPECTED = {
    "CO_358:0001078": ("upov-lint-content-variable", "not_equivalent"),
    "CO_358:0001156": ("usda-fibre-strength-variable", "candidate_related"),
    "CO_358:0001162": ("usda-uhml-variable", "candidate_related"),
    "CO_358:0001230": ("india-2p5-span-variable", "candidate_related"),
    "CO_358:0001242": ("india-micronaire-variable", "candidate_related"),
    "CO_358:0001333": ("india-hundred-seed-mass-variable", "not_equivalent"),
}


class CottonP0EvidenceGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (HERE / "standard-claims-review.tsv").open(encoding="utf-8", newline="") as f:
            cls.queue = list(csv.DictReader(f, delimiter="\t"))
        cls.reconciliation = json.loads((HERE / "candidate-reconciliation.json").read_text(encoding="utf-8"))
        cls.audit = analyze()

    def test_seven_p0_claims_are_unreviewed_and_no_exact_mapping(self):
        p0 = {r["variable_id"]: r for r in self.queue if r["review_priority"] == "P0"}
        self.assertEqual(set(p0), set(EXPECTED) | {"CO_358:0001345"})
        self.assertTrue(all(r["review_state"] == "unreviewed" for r in p0.values()))
        self.assertTrue(all(r["source_claimed_status"].startswith("Standard for ") for r in p0.values()))
        self.assertFalse(any(self.reconciliation["approvals"].values()))
        self.assertTrue(self.audit["no_exact_semantic_mappings_approved"])

    def test_six_local_variable_comparisons_preserve_nonidentity(self):
        by_code = {r["local_code"]: r for r in self.reconciliation["local_variables"]}
        queue = {r["variable_id"]: r for r in self.queue}
        for source_id, (local_code, relation) in EXPECTED.items():
            with self.subTest(source_id=source_id):
                self.assertEqual(queue[source_id]["review_reason"], "local_variable_comparison")
                self.assertIn("variable:" + local_code, queue[source_id]["local_candidate_refs"])
                self.assertEqual(by_code[local_code]["source_variable_example"], source_id)
                self.assertEqual(by_code[local_code]["relation"], relation)
                self.assertEqual(by_code[local_code]["review_state"], "unreviewed")

    def test_fibre_mature_ratio_conflict_is_distinct_and_unresolved(self):
        row = next(r for r in self.queue if r["variable_id"] == "CO_358:0001345")
        self.assertEqual(row["review_reason"], "source_scale_conflict")
        self.assertEqual(row["local_candidate_refs"], "-")
        self.assertEqual(row["scale_id"], "CO_358:0000054")
        diff = [d for d in self.audit["differences"] if d["variable_id"] == row["variable_id"]]
        self.assertEqual(diff, [{
            "variable_id": "CO_358:0001345", "field": "scale_id",
            "workbook_value": "CO_358:0001066",
            "upstream_value": "CO_358:0000054",
        }])


if __name__ == "__main__":
    unittest.main()
