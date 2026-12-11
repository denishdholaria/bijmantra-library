"""CO358-002 tests: structural review, status safeguards and source correspondence."""
from __future__ import annotations
import unittest

from validate_reconciliation import validate, review_index


class ReconciliationTests(unittest.TestCase):
    def test_complete_review_validates_with_local_pack(self):
        summary = validate(require_local_pack=True)
        self.assertEqual(summary["local_traits_reviewed"], 19)
        self.assertEqual(summary["local_variables_reviewed"], 9)
        self.assertFalse(summary["semantic_equivalence_approved"])

    def test_original_status_distribution_is_unchanged(self):
        review, rows = review_index()
        self.assertEqual(len(rows), 561)
        self.assertEqual(sum(v["status_bucket"] == "source_claimed_standard" for v in rows.values()), 55)
        self.assertFalse(any(review["approvals"].values()))

    def test_seed_prep_and_lint_protocol_are_not_equivalent(self):
        review, _ = review_index()
        by_code = {r["local_code"]: r for rows in
                   (review["local_traits"], review["local_variables"]) for r in rows}
        for code in ("hundred-delinted-seed-mass", "india-hundred-seed-mass-variable",
                     "upov-lint-content-variable"):
            self.assertEqual(by_code[code]["relation"], "not_equivalent")
            self.assertEqual(by_code[code]["review_state"], "unreviewed")

    def test_no_variable_was_mistaken_for_approved_mapping(self):
        review, _ = review_index()
        self.assertTrue(all(r["relation"] != "existing_identifier_reference"
                            for r in review["local_variables"]))
        self.assertTrue(all(r["relation"] != "exact"
                            for r in review["local_traits"] + review["local_variables"]))


if __name__ == "__main__":
    unittest.main()
