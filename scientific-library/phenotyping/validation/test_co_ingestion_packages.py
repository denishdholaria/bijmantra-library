#!/usr/bin/env python3
"""CI integrity checks for all generic CO ingestion packages (multi-crop mission)."""
from __future__ import annotations

import gzip
import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
COING = PHENO / "external-sources/co-ingestion"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


class CoIngestionPackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.matrix = load(COING / "COVERAGE-MATRIX.json")
        cls.registry = {e["code"]: e for e in load(
            PHENO / "external-sources/crop-ontology-workbooks/WORKBOOK-REGISTRY.json")["entries"]}

    def test_matrix_complete(self):
        self.assertEqual(self.matrix["counts"]["packaged"] +
                         self.matrix["counts"]["empty_defective"], 38)
        self.assertEqual(self.matrix["counts"]["pending"], 0)

    def test_each_package_manifest_matches_workbook_and_registry(self):
        for row in self.matrix["rows"]:
            code = row["code"]
            pkg = PHENO / row["package_dir"].removeprefix("scientific-library/phenotyping/")
            man = load(pkg / "manifest.json")
            wb = PHENO.parent / "resources" / f"{code}.xlsx"
            self.assertEqual(hashlib.sha256(wb.read_bytes()).hexdigest(),
                             man["source"]["original_sha256"], code)
            self.assertEqual(man["source"]["original_sha256"], self.registry[code]["sha256"], code)
            raw = gzip.decompress((pkg / "variables.tsv.gz").read_bytes())
            self.assertEqual(hashlib.sha256(raw).hexdigest(),
                             man["index"]["decompressed_sha256"], code)
            self.assertFalse(any(man["approvals"].values()), code)
            if not row["empty_worksheet"]:
                self.assertEqual(man["index"]["variables"], self.registry[code]["variables"], code)
                self.assertEqual(man["index"].get("definition_conflicts", 0), 0, code)

    def test_cross_taxon_candidates_cannot_be_mapped_directly(self):
        # CO_348 Brassica napus is not the local Brassica juncea pack.
        # Similar trait labels alone cannot establish same-species semantics.
        brassica = load(
            PHENO / "external-sources/brassica-co348/candidate-reconciliation.json"
        )
        self.assertEqual(brassica["co_code"], "CO_348")
        self.assertEqual(brassica["pack"], "indian-mustard")
        self.assertEqual(brassica["taxon_compatibility"], "cross_taxon_review_required")
        self.assertFalse(brassica["exact_mapping_eligible"])
        self.assertEqual(brassica["reviewed_equivalent_count"], 0)
        self.assertEqual(len(brassica["candidates"]), 2)
        for candidate in brassica["candidates"]:
            self.assertEqual(candidate["candidate_scope"], "cross_taxon_review_only")
            self.assertFalse(candidate["exact_mapping_eligible"])
            self.assertEqual(candidate["verdict"], "label_similarity_only")

    def test_reconciliation_never_exact(self):
        for row in self.matrix["rows"]:
            pkg = PHENO / row["package_dir"].removeprefix("scientific-library/phenotyping/")
            f = pkg / "candidate-reconciliation.json"
            if not f.is_file():
                continue
            d = load(f)
            self.assertEqual(d.get("reviewed_equivalent_count", 0), 0, row["code"])
            for c in d.get("candidates", []):
                self.assertNotIn(c.get("verdict"), ("reviewed_equivalent", "exact"), row["code"])


if __name__ == "__main__":
    unittest.main()
