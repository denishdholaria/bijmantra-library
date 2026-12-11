"""Offline structural + reconciliation checks for the unapproved CO_321 index (Mission 047)."""
from collections import Counter
import csv
import gzip
import hashlib
import json
from io import StringIO
from pathlib import Path
import unittest

from import_co321 import EXPECTED_ROWS, INDEX_SHA256, FIELDS, INDEX_FILE, ID_RE

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]


class CommittedIndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raw = gzip.decompress((HERE / INDEX_FILE).read_bytes())
        cls.digest = hashlib.sha256(raw).hexdigest()
        cls.rows = list(csv.DictReader(StringIO(raw.decode("utf-8")), delimiter="\t"))
        cls.recon = json.loads((HERE / "candidate-reconciliation.json").read_text(encoding="utf-8"))
        cls.manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))

    def test_digest_and_shape(self):
        self.assertEqual(self.digest, INDEX_SHA256)
        self.assertEqual(self.digest, self.manifest["index"]["decompressed_sha256"])
        self.assertEqual(len(self.rows), EXPECTED_ROWS)
        self.assertEqual(tuple(self.rows[0]), FIELDS)

    def test_ids_and_uniqueness(self):
        ids = set()
        for source_row, row in enumerate(self.rows, 2):
            self.assertEqual(int(row["source_row"]), source_row)
            for f in ("variable_id", "trait_id", "method_id", "scale_id"):
                self.assertRegex(row[f], ID_RE)
            self.assertNotIn(row["variable_id"], ids)
            ids.add(row["variable_id"])

    def test_status_counts_not_approval(self):
        counts = Counter(r["status_bucket"] for r in self.rows)
        self.assertEqual(dict(counts), {"obsolete": 54, "unspecified": 465})
        self.assertNotIn("approved", counts)
        for r in self.rows:
            if r["status_bucket"] == "unspecified":
                self.assertFalse(r["variable_status"])

    def test_cardinalities(self):
        self.assertEqual(len({r["trait_id"] for r in self.rows}), 354)
        self.assertEqual(len({r["method_id"] for r in self.rows}), 365)
        self.assertEqual(len({r["scale_id"] for r in self.rows}), 139)

    def test_reconciliation_refs_real_and_never_exact(self):
        var_ids = {r["variable_id"] for r in self.rows}
        pack = PHENO / "crops/wheat/0.1.0/records"
        pack_codes = set()
        for p in pack.glob("*.json"):
            d = json.loads(p.read_text(encoding="utf-8"))
            pack_codes.add((d["local_code"], d["version"]))
        self.assertEqual(self.recon["reviewed_equivalent_count"], 0)
        for c in self.recon["candidates"]:
            self.assertIn(c["co_variable"], var_ids, c["co_variable"])
            self.assertNotEqual(c["co_variable"], "CO_321:0001233")  # obsolete Julian-date var excluded
            self.assertIn((c["pack_record"]["local_code"], c["pack_record"]["version"]), pack_codes)
            self.assertNotIn(c["verdict"], ("reviewed_equivalent", "exact"))
            self.assertTrue(c["conditions_conflicts"])
        anthesis = [c for c in self.recon["candidates"]
                    if c["pack_record"]["local_code"] == "anthesis-gs61-variable"
                    and c["co_variable"] in ("CO_321:0001048", "CO_321:0001047")]
        self.assertTrue(anthesis and all(c["verdict"] == "label_similarity_only" for c in anthesis))
        self.assertFalse(self.manifest["approvals"]["scientific"])


if __name__ == "__main__":
    unittest.main()
