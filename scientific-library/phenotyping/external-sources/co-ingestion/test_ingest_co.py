"""Framework regression tests: generic importer vs CO358 benchmark + packaged crops."""
import gzip
import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
RES = PHENO.parent / "resources"
import ingest_co


class FrameworkRegressionTests(unittest.TestCase):
    def test_reproduces_committed_indexes_byte_for_byte(self):
        for code, pkg in [("CO_358", "cotton-co358"), ("CO_321", "wheat-co321"), ("CO_322", "maize-co322")]:
            compressed, info = ingest_co.audit(RES / f"{code}.xlsx")
            committed = (PHENO / "external-sources" / pkg / "variables.tsv.gz").read_bytes()
            # Decompressed-content equality (gzip header OS byte is Python-version dependent).
            self.assertEqual(gzip.decompress(compressed), gzip.decompress(committed), code)
            self.assertEqual(info["definition_conflicts"], 0, code)

    def test_id_pattern_overrides(self):
        # Wave 2 Batch C: CO_340 8-digit block & CO_331:20000 are verbatim upstream (authoritative).
        _, info340 = ingest_co.audit(RES / "CO_340.xlsx")
        self.assertEqual(info340["id_pattern_anomaly_count"], 0)
        self.assertEqual(info340["canonical7_nonconforming_count"], 95)
        _, info331 = ingest_co.audit(RES / "CO_331.xlsx")
        self.assertEqual(info331["id_pattern_anomaly_count"], 0)
        self.assertEqual(info331["canonical7_nonconforming_count"], 1)

    def test_empty_workbook_handled(self):
        compressed, info = ingest_co.audit(RES / "CO_369.xlsx")
        self.assertTrue(info["empty_worksheet"])
        self.assertEqual(info["variables"], 0)
        raw = gzip.decompress(compressed).decode("utf-8")
        self.assertEqual(raw.strip().splitlines(), ["\t".join(ingest_co.FIELDS)])

    def test_all_packages_match_matrix_and_registry(self):
        matrix = json.loads((HERE / "COVERAGE-MATRIX.json").read_text(encoding="utf-8"))
        registry = {e["code"]: e for e in json.loads(
            (PHENO / "external-sources/crop-ontology-workbooks/WORKBOOK-REGISTRY.json").read_text(encoding="utf-8"))["entries"]}
        for row in matrix["rows"]:
            if row["readiness"] != "packaged":
                continue
            pkg = PHENO / row["package_dir"].removeprefix("scientific-library/phenotyping/")
            man = json.loads((pkg / "manifest.json").read_text(encoding="utf-8"))
            self.assertFalse(any(man["approvals"].values()), row["code"])
            # source workbook still matches its pin
            wb = RES / f"{row['code']}.xlsx"
            self.assertEqual(hashlib.sha256(wb.read_bytes()).hexdigest(),
                             man["source"]["original_sha256"], row["code"])
            # index digest matches manifest and registry counts
            raw = gzip.decompress((pkg / "variables.tsv.gz").read_bytes())
            self.assertEqual(hashlib.sha256(raw).hexdigest(), man["index"]["decompressed_sha256"], row["code"])
            reg = registry[row["code"]]
            if not reg.get("empty_worksheet"):
                self.assertEqual(man["index"]["variables"], reg["variables"], row["code"])
                self.assertEqual(man["index"]["status"], reg["status_buckets"], row["code"])


if __name__ == "__main__":
    unittest.main()
