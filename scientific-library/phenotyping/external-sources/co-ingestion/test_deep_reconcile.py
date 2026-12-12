"""Wave 2 deep-reconciliation integrity tests (48 candidates preserved, none approved)."""
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
VOCAB = {"same_external_identifier", "candidate_equivalent_pending_review", "broader_concept",
         "narrower_concept", "related_concept", "measurement_context_mismatch", "scale_mismatch",
         "taxonomic_mismatch", "explicitly_incompatible", "insufficient_evidence"}
EXPECTED = {"rice-co320": 15, "sorghum-co324": 9, "pearl-millet-co327": 7, "groundnut-co337": 5,
            "pigeonpea-co341": 4, "soybean-co336": 4, "chickpea-co338": 2, "brassica-co348": 2}


class DeepReconcileTests(unittest.TestCase):
    def test_all_48_preserved_with_deep_review(self):
        total = 0
        for slug, expected in EXPECTED.items():
            doc = json.loads((PHENO / "external-sources" / slug / "candidate-reconciliation.json").read_text(encoding="utf-8"))
            self.assertEqual(len(doc["candidates"]), expected, slug)
            total += expected
            for c in doc["candidates"]:
                self.assertTrue(c["matched_tokens"], slug)  # original fields preserved
                dr = c["deep_review"]
                self.assertIn(dr["verdict_proposal"], VOCAB, slug)
                self.assertIn("co_evidence", dr)
                self.assertIn("pack_evidence", dr)
                self.assertTrue(dr["reviewer_questions"])
        self.assertEqual(total, 48)

    def test_known_scientific_false_positives_blocked(self):
        from scientific_exclusions import EXCLUDED_PAIRS
        self.assertEqual(len(EXCLUDED_PAIRS), 17)
        for (slug, local_code, source_id), reason in EXCLUDED_PAIRS.items():
            doc = json.loads((PHENO / "external-sources" / slug / "candidate-reconciliation.json").read_text(encoding="utf-8"))
            matches = [c for c in doc["candidates"]
                       if c["pack_trait"]["local_code"] == local_code and c["co_trait"]["trait_id"] == source_id]
            self.assertEqual(len(matches), 1, (slug, local_code, source_id))
            self.assertEqual(matches[0]["deep_review"]["verdict_proposal"], "explicitly_incompatible")
            self.assertIn(reason, matches[0]["deep_review"]["reasons"])
            self.assertEqual(matches[0]["deep_review"]["review_state"], "rejected_lexical_match_candidate")

    def test_brassica_safeguard_intact(self):
        doc = json.loads((PHENO / "external-sources/brassica-co348/candidate-reconciliation.json").read_text(encoding="utf-8"))
        self.assertFalse(doc["exact_mapping_eligible"])
        for c in doc["candidates"]:
            self.assertEqual(c["candidate_scope"], "cross_taxon_review_only")
            self.assertFalse(c["exact_mapping_eligible"])
            self.assertEqual(c["deep_review"]["verdict_proposal"], "taxonomic_mismatch")

    def test_no_approvals(self):
        summary = json.loads((PHENO / "reports/multi-crop-ontology-quality-wave2/DEEP-RECONCILIATION-SUMMARY.json").read_text(encoding="utf-8"))
        self.assertEqual(summary["reviewed_equivalent_count"], 0)
        self.assertEqual(summary["total_candidates"], 48)


if __name__ == "__main__":
    unittest.main()
