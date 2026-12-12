"""Wave 3 follow-up tooling tests: review board + refresh check (offline parts)."""
import csv
from collections import Counter
import io
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
W3 = PHENO / "reports/multi-crop-ontology-quality-wave3"


class ReviewToolingTests(unittest.TestCase):
    def test_review_queue_csv_empty_decisions(self):
        text = (W3 / "review-queue.csv").read_text(encoding="utf-8")
        rows = list(csv.DictReader(io.StringIO(text)))
        self.assertEqual(len(rows), 48)
        for r in rows:
            self.assertEqual(r["decision"], "")
            self.assertEqual(r["reviewer_identity"], "")
            self.assertEqual(r["review_date"], "")
        ranks = [int(r["priority_rank"]) for r in rows]
        self.assertEqual(ranks, list(range(1, 49)))

    def test_refresh_check_clean(self):
        report = json.loads((W3 / "REFRESH-CHECK.json").read_text(encoding="utf-8"))
        self.assertTrue(report["offline_ok"])
        self.assertEqual(report["problems"], [])
        self.assertEqual(report["checked_packages"], 38)

    def test_board_ready_first(self):
        board = (W3 / "REVIEW-BOARD.md").read_text(encoding="utf-8")
        self.assertIn("ready_for_reviewer", board)
        self.assertIn("decisions pending", board.lower())


if __name__ == "__main__":
    unittest.main()
