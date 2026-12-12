#!/usr/bin/env python3
"""PACK-HARDEN-001 regression tests: audit completeness + no forged approvals."""
from __future__ import annotations
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
W4 = PHENO / "reports/pack-hardening-wave4"
NEW27 = ["cowpea","lentil","mungbean","faba-bean","bambara-groundnut","common-bean","barley","oat",
         "sweetpotato","potato","yam","cassava","apple","blueberry","strawberry","banana","grape",
         "brachiaria","sainfoin","castor","sunflower","sugar-beet","sugar-kelp","quinoa","red-clover","coconut","woody-plant"]


def load(p): return json.loads(Path(p).read_text(encoding="utf-8"))


class PackHardeningTests(unittest.TestCase):
    def test_45_packs_and_432_records_accounted(self):
        inv = load(W4 / "PACK-INVENTORY.json")
        self.assertEqual(inv["packs"], 45)
        self.assertEqual(inv["new27_records"], 432)
        matrix = load(W4 / "RECORD-QUALITY-MATRIX.json")
        self.assertEqual(matrix["records_audited"], 432)
        self.assertEqual({r["pack"] for r in matrix["rows"]}, set(NEW27))
        self.assertFalse(any(r["issues"] for r in matrix["rows"]))

    def test_no_approvals_anywhere(self):
        for pack in NEW27:
            man = load(PHENO / "crops" / pack / "0.1.0/manifest.json")
            self.assertEqual(man["status"], "candidate", pack)
            for rel in man["record_files"]:
                r = load(PHENO / "crops" / pack / "0.1.0" / rel)
                self.assertEqual(r["status"], "candidate", rel)
                self.assertNotIn("review", r, rel)

    def test_crosswalk_audit_passes(self):
        cw = load(W4 / "CROSSWALK-AUDIT.json")
        self.assertEqual(cw["packs_audited"], 27)
        self.assertTrue(all(r["audit_result"] == "pass" for r in cw["rows"]))

    def test_source_urls_corrected(self):
        grape = load(PHENO / "crops/grape/0.1.0/sources/01-source.json")
        self.assertEqual(grape["url"], "https://hdl.handle.net/10568/72784")
        banana = load(PHENO / "crops/banana/0.1.0/sources/01-source.json")
        self.assertEqual(banana["url"], "https://hdl.handle.net/10568/73350")
        quinoa = load(PHENO / "crops/quinoa/0.1.0/sources/01-source.json")
        self.assertEqual(quinoa["url"], "https://hdl.handle.net/10568/69165")
        sv = load(W4 / "SOURCE-VERIFICATION.json")
        self.assertEqual(sv["resolving"], 28)

    def test_cassava_hi_not_implemented(self):
        # PACK-HARDEN-001 invariant, SUPERSEDED by PACK-HARDEN-002 Batch G/M:
        # component (4) was recovered from Fukuda et al. 2010 Annex III, so a
        # candidate derivation now exists alongside the untouched v1 records.
        # See reports/pack-hardening-002/CASSAVA-HARVEST-INDEX-INVESTIGATION.md
        # and test_pack_harden_002.BatchMTests.
        man = load(PHENO / "crops/cassava/0.1.0/manifest.json")
        self.assertTrue(any("derivation" in r for r in man["record_files"]))
        self.assertIn("records/09-harvest-index-2010-trait.json", man["record_files"])

    def test_dossiers_exist(self):
        for pack in NEW27:
            self.assertTrue((W4 / "dossiers" / f"{pack}.md").is_file(), pack)


if __name__ == "__main__":
    unittest.main()
