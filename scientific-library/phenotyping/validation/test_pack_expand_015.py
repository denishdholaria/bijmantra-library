#!/usr/bin/env python3
"""PACK-EXPAND-015 regression tests: three legume completions.

Offline/deterministic. Proves:
- pre-existing records are byte-unchanged (hashes captured in
  EXPANSION-BASELINE.json before the expansion);
- each pack reaches 16 distinct trait slugs / 64 records with one new
  IBPGR-manual source;
- new records continue the ID and file sequences, resolve their variable
  chains, and cite the exact manual SHA-256 + descriptor locator;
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
REPORT = PHENO / "reports/pack-expansion-015"
CROPS = PHENO / "crops"
MARKER = "PACK-EXPAND-015"

EXPECTED = {
    "cowpea": {"files": 64, "slugs": 16, "first_id": 57, "sources": 3,
               "sha": "652f8e7154b3b67af895c560cc8281aabba63e0bebb0bf64a18a221ff589f5a8"},
    "common-bean": {"files": 64, "slugs": 16, "first_id": 49, "sources": 2,
                    "sha": "3eb78298f72ba764ef18eb6a01d6d72a84949cae542e6505d0eaf772e0a72781"},
    "faba-bean": {"files": 64, "slugs": 16, "first_id": 61, "sources": 2,
                  "sha": "93f706c410eee3b99689be87bf6c522b30c5b0848059ed2ffdeb9494146fc958"},
}
NEW_TRAITS = {
    "cowpea": {"seed-shape-1983", "pod-width-1983"},
    "common-bean": {
        "terminal-leaflet-length-1982", "nodes-to-first-inflorescence-1982",
        "flower-buds-per-inflorescence-1982", "pod-cross-section-1982",
    },
    "faba-bean": {"leaflet-size-1985"},
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand015Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")

    def pack(self, crop):
        return CROPS / crop / "0.1.0"

    def test_counts_slugs_and_id_continuity(self):
        for crop, spec in EXPECTED.items():
            folder = self.pack(crop)
            base = self.baseline["crops"][crop]
            man = load(folder / "manifest.json")
            self.assertEqual(len(man["record_files"]), spec["files"], crop)
            self.assertEqual(base["after_records"], spec["files"], crop)
            recs = [load(folder / rel) for rel in man["record_files"]]
            slugs = {r["local_code"].removesuffix("-trait") for r in recs if r["kind"] == "trait"}
            self.assertEqual(len(slugs), spec["slugs"], crop)
            self.assertEqual(len(man["source_files"]), spec["sources"], crop)
            new = [r for r in recs if MARKER in r["provenance"]["created_by"]]
            self.assertEqual(len(new), 4 * len(NEW_TRAITS[crop]), crop)
            suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
            self.assertEqual(suffixes, list(range(spec["first_id"], spec["first_id"] + len(new))), crop)
            self.assertTrue({r["local_code"].rsplit("-", 1)[0] for r in new} == NEW_TRAITS[crop], crop)

    def test_preexisting_records_byte_unchanged(self):
        for crop in EXPECTED:
            folder = self.pack(crop)
            for rel, expected in self.baseline["crops"][crop]["before_hashes"].items():
                self.assertEqual(sha(folder / rel), expected, f"{crop}/{rel} changed")

    def test_new_records_sound(self):
        for crop, spec in EXPECTED.items():
            folder = self.pack(crop)
            man = load(folder / "manifest.json")
            recs = [load(folder / rel) for rel in man["record_files"]]
            by_key = {(r["id"], r["version"]): r for r in recs}
            source = load(folder / man["source_files"][-1])
            self.assertEqual(source["licence_status"], "unverified", crop)
            self.assertFalse(source["redistribution_allowed"], crop)
            self.assertIn(spec["sha"], source.get("evidence_locator", ""), crop)
            for r in recs:
                if MARKER not in r["provenance"]["created_by"]:
                    continue
                self.assertEqual(r["status"], "candidate", r["local_code"])
                self.assertEqual(r["source_ids"], [source["id"]], r["local_code"])
                self.assertIn(spec["sha"], r["provenance"]["evidence_locator"], r["local_code"])
                self.assertIn("descriptor", r["provenance"]["evidence_locator"], r["local_code"])
                self.assertNotIn("approval", json.dumps(r).lower(), r["local_code"])
                if r["kind"] == "variable":
                    for field in ("trait_ref", "method_ref", "scale_ref"):
                        ref = r["details"][field]
                        self.assertIn((ref["id"], ref["version"]), by_key, r["local_code"])
                        self.assertEqual(ref["id"].split("-")[0], r["id"].split("-")[0], r["local_code"])

    def test_pack_reports_and_locks(self):
        for crop, spec in EXPECTED.items():
            folder = self.pack(crop)
            man = load(folder / "manifest.json")
            report = load(folder / "report.json")
            self.assertEqual(report["records_candidate"], spec["files"], crop)
            self.assertEqual(report["sources_checked"], len(man["source_files"]), crop)
            self.assertIn("PACK-EXPAND-015", report["validation"]["notes"], crop)
            locks = load(folder / "record-locks.sha256.json")["files"]
            self.assertEqual(set(locks), set(man["record_files"]), crop)
            for rel in man["record_files"]:
                self.assertEqual(locks[rel], sha(folder / rel), f"{crop}/{rel}")

    def test_new_scale_semantics(self):
        expected = {
            ("cowpea", "seed-shape-1983-scale"): ("nominal", [1, 2, 3, 4, 5], None),
            ("common-bean", "terminal-leaflet-length-1982-scale"): ("continuous", None, None),
            ("common-bean", "nodes-to-first-inflorescence-1982-scale"): ("continuous", None, "nodes"),
            ("common-bean", "flower-buds-per-inflorescence-1982-scale"): ("continuous", None, "flower buds per inflorescence"),
            ("common-bean", "pod-cross-section-1982-scale"): ("nominal", [1, 2, 3, 4, 5], None),
            ("faba-bean", "leaflet-size-1985-scale"): ("ordinal", [3, 5, 7], None),
        }
        for (crop, code), (scale_type, allowed, unit) in expected.items():
            folder = self.pack(crop)
            doc = next(load(p) for p in folder.glob(f"records/*-{code}.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], scale_type, code)
            if allowed is not None:
                self.assertEqual(details["value_domain"]["allowed_values"], allowed, code)
            if unit is not None:
                self.assertEqual(details["unit"], unit, code)
        # IBPGR 1982 4.1.1 prints no measurement unit; the record must not invent one.
        folder = self.pack("common-bean")
        doc = next(load(p) for p in folder.glob("records/*-terminal-leaflet-length-1982-scale.json"))
        self.assertNotIn("unit", doc["details"])
        self.assertIn("no unit", doc["details"]["value_domain"]["description"])


    def test_coverage_audit_015_matches_live(self):
        # The audit is a PACK-EXPAND-015 snapshot. PACK-EXPAND-016 later
        # completed sweetpotato quality, PACK-EXPAND-018 banana evaluation,
        # PACK-EXPAND-019 maize deferred descriptors, PACK-EXPAND-020 grape
        # evaluation descriptors, PACK-EXPAND-021 quinoa evaluation/stress
        # descriptors, PACK-EXPAND-022 bambara-groundnut vegetative
        # evaluation descriptors, PACK-EXPAND-023 sesame evaluation and
        # seed-quality descriptors and PACK-EXPAND-024 apple characterization
        # descriptors, 027 strawberry stolon/leaf descriptors and
        # PACK-EXPAND-029 remaining oat primary-grain descriptors, so those
        # packs may only grow; every other pack must still match the snapshot.
        post_015_growth = {"sweetpotato", "banana", "maize", "grape", "quinoa", "bambara-groundnut", "sesame", "apple", "strawberry", "oat"}
        audit = load(REPORT / "COVERAGE-AUDIT-015.json")
        self.assertEqual(audit["mission"], "PACK-EXPAND-015")
        self.assertEqual(audit["pack_count"], 45)
        live = {d.name for d in CROPS.iterdir() if (d / "0.1.0/manifest.json").exists()}
        self.assertEqual(set(audit["packs"]), live)
        self.assertEqual(audit["packs_below_16_slugs"], [])
        for pack, info in audit["packs"].items():
            folder = self.pack(pack)
            man = load(folder / "manifest.json")
            recs = [load(folder / rel) for rel in man["record_files"]]
            slugs = {r["local_code"].removesuffix("-trait") for r in recs if r["kind"] == "trait"}
            traits = [r for r in recs if r["kind"] == "trait"]
            if pack in post_015_growth:
                self.assertGreaterEqual(len(slugs), info["distinct_trait_slugs"], pack)
                self.assertGreaterEqual(len(traits), info["trait_records"], pack)
                self.assertGreaterEqual(len(recs), info["total_records"], pack)
            else:
                self.assertEqual(len(slugs), info["distinct_trait_slugs"], pack)
                self.assertEqual(len(traits), info["trait_records"], pack)
                self.assertEqual(len(recs), info["total_records"], pack)


if __name__ == "__main__":
    unittest.main()
