"""Wave 2 J/K tests: ranking preserves candidate set; scoring is evidence-only."""
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
W2 = PHENO / "reports/multi-crop-ontology-quality-wave2"


class RankingQualityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.queue = json.loads((W2 / "RANKED-REVIEW-QUEUE.json").read_text(encoding="utf-8"))
        cls.quality = json.loads((W2 / "QUALITY-MATRIX.json").read_text(encoding="utf-8"))

    def test_candidate_set_preserved(self):
        self.assertEqual(self.queue["candidates_ranked"], 48)
        self.assertTrue(self.queue["candidate_set_preserved"])
        pairs = {(r["crop_package"], r["pack_trait"], r["co_trait"].split()[0]) for r in self.queue["queue"]}
        self.assertEqual(len(pairs), 48)
        # original files still carry the same 48 (packs x counts)
        total = 0
        for slug in ["rice-co320", "sorghum-co324", "pearl-millet-co327", "groundnut-co337",
                     "soybean-co336", "chickpea-co338", "pigeonpea-co341", "brassica-co348"]:
            doc = json.loads((PHENO / "external-sources" / slug / "candidate-reconciliation.json").read_text(encoding="utf-8"))
            total += len(doc["candidates"])
        self.assertEqual(total, 48)

    def test_ranking_orders_strong_matches_first(self):
        scores = [r["score"] for r in self.queue["queue"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
        top = self.queue["queue"][0]
        self.assertGreaterEqual(top["score"], 8.0)
        # generic-token weak matches (pearl millet emergence) must not top the queue
        self.assertNotEqual(top["crop_package"], "pearl-millet-co327")

    def test_incompatible_candidates_cannot_rise_to_priority_one(self):
        from scientific_exclusions import EXCLUDED_PAIRS
        observed = set()
        for r in self.queue["queue"]:
            key = (r["crop_package"], r["pack_trait"], r["co_trait"].split()[0])
            if key in EXCLUDED_PAIRS:
                self.assertEqual(r["verdict_proposal"], "explicitly_incompatible", key)
                self.assertTrue(r["features"]["hard_scientific_veto"], key)
                self.assertEqual(r["priority_tier"], "P3", key)
                observed.add(key)
            if r["verdict_proposal"] == "taxonomic_mismatch":
                self.assertEqual(r["priority_tier"], "P3", key)
        self.assertEqual(observed, set(EXCLUDED_PAIRS))

    def test_quality_scores_evidence_only(self):
        rows = self.quality["rows_lowest_first"]
        self.assertEqual(len(rows), 38)
        self.assertEqual(rows[0]["code"], "CO_369")  # empty workbook scores lowest
        for r in rows:
            self.assertFalse(r["score_is_approval"])
            self.assertTrue(0.0 <= r["overall_evidence_score"] <= 1.0)
            for v in r["dimensions"].values():
                self.assertTrue(v is None or 0.0 <= v <= 1.0)


if __name__ == "__main__":
    unittest.main()
