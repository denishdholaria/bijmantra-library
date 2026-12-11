"""Wave 2 Batch E drift-matrix structural checks (offline; matrix committed)."""
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
MATRIX = HERE.parents[2] / "reports/multi-crop-ontology-quality-wave2/drift/DRIFT-MATRIX.json"


class DriftMatrixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = json.loads(MATRIX.read_text(encoding="utf-8"))
        cls.rows = {r["code"]: r for r in cls.m["rows"]}

    def test_38_rows(self):
        self.assertEqual(len(self.rows), 38)

    def test_severity_vocabulary_and_counts(self):
        sev = {r.get("severity") for r in self.rows.values()}
        self.assertTrue(sev <= {"none", "minor", "moderate", "major", "unassessed"})
        self.assertEqual(sum(1 for r in self.rows.values() if r["status"] == "compared"), 31)

    def test_known_cases(self):
        self.assertEqual(self.rows["CO_321"]["severity"], "major")
        self.assertEqual(self.rows["CO_358"]["severity"], "none")
        self.assertEqual(self.rows["CO_369"]["status"], "workbook_empty")
        self.assertEqual(self.rows["CO_333"]["status"], "no_upstream_repo")

    def test_compared_rows_have_diffs(self):
        for r in self.rows.values():
            if r["status"] == "compared":
                self.assertIn("set_diffs", r)
                self.assertTrue(r["td_sha256"])


if __name__ == "__main__":
    unittest.main()
