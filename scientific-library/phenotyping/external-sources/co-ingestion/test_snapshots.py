"""Wave 3 follow-up: additive upstream snapshot integrity (CO_321/327/337)."""
import gzip
import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
SNAPSHOTS = {
    "wheat-co321/snapshot-v2023-08-16": ("CO_321", 825, "dfb7a63310cc24e87e4db48d46b9bd58fe4a704ae6de683d917b4eee1d118b07"),
    "pearl-millet-co327/snapshot-v1.0": ("CO_327", 52, "0512609ee53c5788932b2baf1286501213cb1bd8f9e2ff613b3bffffee17ddd9"),
    "groundnut-co337/snapshot-groundnut": ("CO_337", 168, "d41061b9a9d241ae88074bff051350f926c218ca79db6fac012b670a3da68ad2"),
}


class SnapshotTests(unittest.TestCase):
    def test_snapshots_match_pins_and_drift_counts(self):
        drift = {r["code"]: r for r in json.loads(
            (PHENO / "reports/multi-crop-ontology-quality-wave2/drift/DRIFT-MATRIX.json").read_text(encoding="utf-8"))["rows"]}
        for rel, (code, variables, td_sha) in SNAPSHOTS.items():
            man = json.loads((PHENO / "external-sources" / rel / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(man["source"]["td_sha256"], td_sha, rel)
            self.assertTrue(man["source"]["tag_equals_head_td_verified"], rel)
            self.assertEqual(man["index"]["variables"], variables, rel)
            self.assertEqual(man["index"]["variables"],
                             drift[code]["set_diffs"]["variable"]["upstream_total"], rel)
            raw = gzip.decompress((PHENO / "external-sources" / rel / "variables.tsv.gz").read_bytes())
            self.assertEqual(hashlib.sha256(raw).hexdigest(), man["index"]["decompressed_sha256"], rel)
            self.assertFalse(any(man["approvals"].values()), rel)


if __name__ == "__main__":
    unittest.main()
