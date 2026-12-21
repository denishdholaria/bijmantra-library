#!/usr/bin/env python3
"""PACK-EXPAND-016 regression tests: sweetpotato quality completion.

Offline/deterministic. Proves:
- pre-existing records are byte-unchanged (hashes captured in
  EXPANSION-BASELINE.json before the expansion);
- the pack reaches 24 distinct trait slugs / 96 records with one new
  1991 full-manual source;
- new records continue the ID and file sequences, resolve their variable
  chains, and cite the exact manual SHA-256 plus descriptors 6.2.1-6.2.8;
- scale types, units and state lists match the 1991 quality section;
- all 45 packs remain at or above the 16-slug threshold and programme
  records are append-only at or above the 016 snapshot total;
- all sources remain unverified/non-redistributable and no record carries
  an approval or review verdict.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-016"
BASE = PHENO / "crops/sweetpotato/0.1.0"
MARKER = "PACK-EXPAND-016"
SHA = "c03a5edf03c0bec726b82ce591af00c1f8daa761685b6c9adf23d4f8de3bd28f"
NEW_TRAITS = {
    "storage-root-dry-matter-content-1991",
    "storage-root-nitrogen-content-1991",
    "storage-root-crude-fibre-1991",
    "storage-root-starch-content-1991",
    "storage-root-total-alcohol-soluble-sugar-1991",
    "storage-root-carotene-content-1991",
    "storage-root-keeping-quality-1991",
    "storage-root-sprouting-ability-1991",
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand016Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 016 era
        # must still be exactly 96 records with the same 32 new records.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 96)
        self.assertEqual(self.baseline["before_records"], 64)
        self.assertEqual(self.baseline["after_records"], 96)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 16)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 24)
        self.assertGreaterEqual(len(self.manifest["source_files"]), 2)
        slugs = {r["local_code"].removesuffix("-trait") for r in self.records if r["kind"] == "trait"}
        self.assertGreaterEqual(len(slugs), 24)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 32)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(65, 97)))
        self.assertEqual({r["local_code"].rsplit("-", 1)[0] for r in new}, NEW_TRAITS)
        new_rels = [
            rel for rel in self.manifest["record_files"]
            if MARKER in load(BASE / rel)["provenance"]["created_by"]
        ]
        self.assertEqual(len(new_rels), 32)
        for n, rel in zip(range(65, 97), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n:02d}-"), rel)

    def test_preexisting_records_byte_unchanged(self):
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(sha(BASE / rel), expected, f"{rel} changed")

    def test_source_metadata(self):
        source = load(BASE / "sources/02-source.json")
        self.assertEqual(source["id"], "c3310000-0000-4000-8000-000000000002")
        self.assertEqual(source["sha256"], SHA)
        self.assertIn(SHA, source["evidence_locator"])
        self.assertEqual(source["licence_status"], "unverified")
        self.assertFalse(source["redistribution_allowed"])
        self.assertIn("1991", source["release"])

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.records}
        source = load(BASE / "sources/02-source.json")
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"]:
                continue
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertEqual(r["source_ids"], [source["id"]], r["local_code"])
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            self.assertRegex(loc, r"descriptor 6\.2\.[1-8]", r["local_code"])
            self.assertNotIn("approval", json.dumps(r).lower(), r["local_code"])
            if r["kind"] == "variable":
                for field in ("trait_ref", "method_ref", "scale_ref"):
                    ref = r["details"][field]
                    self.assertIn((ref["id"], ref["version"]), by_key, r["local_code"])
                    self.assertEqual(ref["id"].split("-")[0], r["id"].split("-")[0], r["local_code"])

    def test_scale_semantics(self):
        expected = {
            "storage-root-dry-matter-content-1991": ("continuous", "%", 0, 100, None),
            "storage-root-nitrogen-content-1991": ("continuous", "% N", 0, 100, None),
            "storage-root-crude-fibre-1991": ("continuous", "% fresh weight", 0, 100, None),
            "storage-root-starch-content-1991": ("continuous", "% dry weight", 0, 100, None),
            "storage-root-total-alcohol-soluble-sugar-1991": ("continuous", "%", 0, 100, None),
            "storage-root-carotene-content-1991": ("continuous", "mg/100 g fresh weight", 0, None, None),
            "storage-root-keeping-quality-1991": ("ordinal", None, None, None, [3, 5, 7]),
            "storage-root-sprouting-ability-1991": ("continuous", "sprouts per root", 0, None, None),
        }
        for code, (scale_type, unit, low, high, allowed) in expected.items():
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], scale_type, code)
            self.assertEqual(details.get("unit"), unit, code)
            self.assertEqual(details["value_domain"].get("minimum"), low, code)
            self.assertEqual(details["value_domain"].get("maximum"), high, code)
            self.assertEqual(details["value_domain"].get("allowed_values"), allowed, code)

    def test_programme_threshold_and_totals(self):
        packs = sorted(
            d for d in (PHENO / "crops").iterdir()
            if (d / "0.1.0/manifest.json").exists()
        )
        self.assertGreaterEqual(len(packs), 45)
        total_records = 0
        for pack in packs:
            manifest = load(pack / "0.1.0/manifest.json")
            total_records += len(manifest["record_files"])
            slugs = set()
            for rel in manifest["record_files"]:
                rec = load(pack / "0.1.0" / rel)
                if rec["kind"] == "trait":
                    slugs.add(rec["local_code"].removesuffix("-trait"))
            self.assertGreaterEqual(len(slugs), 16, pack.name)
        # Append-only: later missions may only grow the programme total.
        self.assertGreaterEqual(total_records, 3186)

    def test_pack_report_and_locks(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 96)
        self.assertGreaterEqual(report["sources_checked"], 2)
        for domain in ("quality", "nutrient", "postharvest"):
            self.assertIn(domain, report["coverage_domains"])
        self.assertTrue(any("PACK-EXPAND-016" in note for note in report["unresolved"]))
        self.assertIn("PACK-EXPAND-016", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)


if __name__ == "__main__":
    unittest.main()
