#!/usr/bin/env python3
"""PACK-EXPAND-001 regression tests: pulses expansion integrity.

Offline/deterministic: v1 records (ids 1-16 per pack, per Wave-4 matrix) are
unchanged in identity; new records continue ID sequence without duplicates;
refs resolve; locators carry descriptor tokens + source SHAs; no approvals.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
W4 = PHENO / "reports/pack-hardening-wave4"
R2 = PHENO / "reports/pack-expansion-001"
# Counts as produced by PACK-EXPAND-001. Later append-only missions may grow a
# pack (PACK-EXPAND-015 completed cowpea/faba-bean/common-bean to 64); this test
# therefore asserts the 001 output is present and counts only ever increase.
EXPECTED = {"cowpea": (10, 56), "lentil": (12, 64), "mungbean": (12, 64),
            "faba-bean": (11, 60), "bambara-groundnut": (12, 64), "common-bean": (8, 48)}
MARKER = "PACK-EXPAND-001"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


class Expand001Tests(unittest.TestCase):
    def test_counts_and_id_continuity(self):
        baseline = load(R2 / "EXPANSION-BASELINE.json")
        self.assertEqual(set(baseline["crops"]), set(EXPECTED))
        for pack, (n_new, n_records) in EXPECTED.items():
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            self.assertGreaterEqual(len(man["record_files"]), n_records, pack)
            recs = [load(base / rel) for rel in man["record_files"]]
            suffixes = sorted(int(r["id"].split("-")[-1]) for r in recs)
            self.assertEqual(suffixes, list(range(1, len(recs) + 1)), pack)
            traits = [r for r in recs if r["kind"] == "trait"]
            self.assertGreaterEqual(len(traits), 4 + n_new, pack)
            self.assertEqual(baseline["crops"][pack]["after_traits"], 4 + n_new, pack)
            marked = [r for r in recs if MARKER in r["provenance"]["created_by"]]
            self.assertEqual(len(marked), 4 * n_new, pack)
            rep = load(base / "report.json")
            self.assertEqual(rep["records_candidate"], len(man["record_files"]), pack)
            # locks cover every record file with correct sha256
            locks = load(base / "record-locks.sha256.json")["files"]
            for rel in man["record_files"]:
                expect = hashlib.sha256((base / rel).read_bytes()).hexdigest()
                self.assertEqual(locks[rel], expect, rel)

    def test_v1_identity_preserved_no_duplicates(self):
        w4 = load(W4 / "RECORD-QUALITY-MATRIX.json")["rows"]
        for pack in EXPECTED:
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            recs = [load(base / rel) for rel in man["record_files"]]
            v1_ids = {(x["record_id"], x["version"]) for x in w4 if x["pack"] == pack}
            live_v1 = {(r["id"], r["version"]) for r in recs if int(r["id"].split("-")[-1]) <= 16}
            self.assertEqual(live_v1, v1_ids, pack)
            codes = [r["local_code"] for r in recs]
            self.assertEqual(len(codes), len(set(codes)), pack)
            w4_codes = {x["local_code"] for x in w4 if x["pack"] == pack}
            new_codes = {r["local_code"] for r in recs if int(r["id"].split("-")[-1]) > 16}
            self.assertTrue(new_codes.isdisjoint(w4_codes), pack)

    def test_new_records_sound(self):
        for pack in EXPECTED:
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            recs = [load(base / rel) for rel in man["record_files"]]
            by_key = {(r["id"], r["version"]): r for r in recs}
            srcs = {load(base / rel)["id"]: load(base / rel) for rel in man["source_files"]}
            for r in recs:
                if int(r["id"].split("-")[-1]) <= 16:
                    continue
                self.assertEqual(r["status"], "candidate", r["local_code"])
                self.assertNotIn("review", r, r["local_code"])
                self.assertEqual(len(r["source_ids"]), 1, r["local_code"])
                src = srcs[r["source_ids"][0]]
                self.assertEqual(src["licence_status"], "unverified", r["local_code"])
                self.assertFalse(src["redistribution_allowed"], r["local_code"])
                loc = r["provenance"]["evidence_locator"]
                self.assertIn("sha256", loc, r["local_code"])
                if r["kind"] == "variable":
                    for f in ("trait_ref", "method_ref", "scale_ref"):
                        self.assertIn((r["details"][f]["id"], r["details"][f]["version"]), by_key, r["local_code"])
                if r["kind"] == "scale":
                    d = r["details"]
                    if d["scale_type"] in ("ordinal", "nominal"):
                        self.assertTrue((d.get("value_domain") or {}).get("allowed_values"), r["local_code"])
                    if d["scale_type"] in ("integer", "continuous") and MARKER in r["provenance"]["created_by"]:
                        self.assertTrue(d.get("unit"), r["local_code"])


if __name__ == "__main__":
    unittest.main()
