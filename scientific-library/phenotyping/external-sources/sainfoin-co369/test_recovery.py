"""CO_369 recovery regression tests (Wave 2 Batch B)."""
import csv
import gzip
import hashlib
from io import StringIO
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
ORIGINAL_SHA = "50f5233ef1ee18a060409d2fcee3ff1eda45523ef8ac1f2a82e3fe43227f015c"
TD_SHA = "bc054085b54c2225a76aa5c2c664cb73e0eb2436113f6a4e156271bad0f0114a"


class RecoveryTests(unittest.TestCase):
    def test_original_defective_workbook_preserved_empty(self):
        wb = HERE.parents[2] / "resources/CO_369.xlsx"
        self.assertEqual(hashlib.sha256(wb.read_bytes()).hexdigest(), ORIGINAL_SHA)
        man = __import__("json").loads((HERE / "manifest.json").read_text(encoding="utf-8"))
        self.assertTrue(man["index"]["empty_worksheet"])

    def test_recovered_snapshot_counts_and_pin(self):
        import json
        man = json.loads((HERE / "recovered-v1.2/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(man["source"]["td_sha256"], TD_SHA)
        self.assertEqual(man["index"]["variables"], 141)
        self.assertEqual(man["index"]["definition_conflicts"], 0)
        raw = gzip.decompress((HERE / "recovered-v1.2/variables.tsv.gz").read_bytes())
        self.assertEqual(hashlib.sha256(raw).hexdigest(), man["index"]["decompressed_sha256"])
        rows = list(csv.DictReader(StringIO(raw.decode("utf-8")), delimiter="\t"))
        self.assertEqual(len(rows), 141)
        self.assertEqual(len({r["variable_id"] for r in rows}), 141)
        self.assertFalse(any(man["approvals"].values()))

    def test_script_pin_matches(self):
        from recover_co369 import TD_SHA256, COMMIT
        self.assertEqual(TD_SHA256, TD_SHA)
        self.assertEqual(len(COMMIT), 40)


if __name__ == "__main__":
    unittest.main()
