#!/usr/bin/env python3
"""PACK-EXPAND-019 regression tests: maize deferred 1991 descriptor completion.

Offline/deterministic. Proves:
- the 96 pre-existing records are byte-unchanged;
- the pack reaches 27 distinct trait slugs / 136 records with the same eight
  sources (no new source file);
- the 40 new records continue the ID/file sequences at suffixes 81-120,
  resolve their variable chains, and cite 1991 descriptors with the exact
  manual SHA-256;
- all ten scales are integer, continuous or ordinal/nominal with the source's
  units/states, and ordinal/nominal scales carry allowed_values rather than
  an invented continuous unit;
- method and caveat records preserve under-specified sample-size, landmark,
  moisture-basis and leaf-pairing rules;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 019 snapshot total.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-019"
BASE = PHENO / "crops/maize/0.1.0"
MARKER = "PACK-EXPAND-019"
SHA = "bc82372cef2eb9c5660ac72460a8d159e1b6da4608a3e564f38e309cd0004d8e"
SOURCE_ID = "7a500000-0000-4000-8000-000000000008"
ID_PREFIX = "7a400000-0000-4000-8000-"
NEW_TRAITS = {
    "foliage-1991",
    "leaves-above-ear-1991",
    "tillering-index-1991",
    "sheath-pubescence-1991",
    "tassel-type-1991",
    "kernel-row-arrangement-1991",
    "thousand-kernel-weight-1991",
    "total-leaves-per-plant-1991",
    "leaf-length-1991",
    "leaf-width-1991",
}
DESCRIPTORS = {
    "foliage-1991": "4.1.6",
    "leaves-above-ear-1991": "4.1.7",
    "tillering-index-1991": "4.1.8",
    "sheath-pubescence-1991": "4.1.12",
    "tassel-type-1991": "4.1.13",
    "kernel-row-arrangement-1991": "4.2.3",
    "thousand-kernel-weight-1991": "4.3.3",
    "total-leaves-per-plant-1991": "6.1.1",
    "leaf-length-1991": "6.1.2",
    "leaf-width-1991": "6.1.3",
}
PAGES = {
    "foliage-1991": "38",
    "leaves-above-ear-1991": "38",
    "tillering-index-1991": "38",
    "sheath-pubescence-1991": "39",
    "tassel-type-1991": "39",
    "kernel-row-arrangement-1991": "40",
    "thousand-kernel-weight-1991": "42",
    "total-leaves-per-plant-1991": "44",
    "leaf-length-1991": "44",
    "leaf-width-1991": "44",
}
# scale_type, unit (None for categorical states), allowed_values (None for quantitative)
EXPECTED_SCALES = {
    "foliage-1991": ("ordinal", None, [3, 5, 7]),
    "leaves-above-ear-1991": ("integer", "leaves per plant", None),
    "tillering-index-1991": ("continuous", "tillers per plant", None),
    "sheath-pubescence-1991": ("ordinal", None, [3, 5, 7]),
    "tassel-type-1991": ("nominal", None, [1, 2, 3]),
    "kernel-row-arrangement-1991": ("nominal", None, [1, 2, 3, 4]),
    "thousand-kernel-weight-1991": ("continuous", "g", None),
    "total-leaves-per-plant-1991": ("integer", "leaves per plant", None),
    "leaf-length-1991": ("continuous", "cm", None),
    "leaf-width-1991": ("continuous", "cm", None),
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand019Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 019-era
        # assertions stay pinned to suffix <= 120.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 136)
        self.assertEqual(self.baseline["before_records"], 96)
        self.assertEqual(self.baseline["after_records"], 136)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 17)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 27)
        self.assertEqual(self.baseline["before_trait_records"], 20)
        self.assertEqual(self.baseline["after_trait_records"], 30)
        self.assertGreaterEqual(len(self.manifest["source_files"]), 8)
        slugs = {r["local_code"].removesuffix("-trait") for r in self.records if r["kind"] == "trait"}
        self.assertGreaterEqual(len(slugs), 27)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(81, 121)))
        self.assertTrue(all(r["id"].startswith(ID_PREFIX) for r in new))
        self.assertTrue(all(r["namespace"] == "bm-maize-mission005" for r in new))
        self.assertEqual({r["local_code"].rsplit("-", 1)[0] for r in new}, NEW_TRAITS)
        new_rels = [
            rel for rel in self.manifest["record_files"]
            if MARKER in load(BASE / rel)["provenance"]["created_by"]
        ]
        self.assertEqual(len(new_rels), 40)
        for n, rel in zip(range(81, 121), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n:02d}-"), rel)

    def test_preexisting_records_byte_unchanged(self):
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(sha(BASE / rel), expected, f"{rel} changed")

    def test_source_metadata_unchanged(self):
        srcs = [load(BASE / rel) for rel in self.manifest["source_files"]]
        src = next(s for s in srcs if s["id"] == SOURCE_ID)
        self.assertEqual(src["sha256"], SHA)
        self.assertIn("1991", src["release"])
        self.assertEqual(src["licence_status"], "unverified")
        self.assertFalse(src["redistribution_allowed"])

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.records}
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"]:
                continue
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertEqual(r["evidence_class"], "verified-primary", r["local_code"])
            self.assertEqual(r["source_ids"], [SOURCE_ID], r["local_code"])
            self.assertNotIn("review", r, r["local_code"])
            self.assertNotIn("approval", json.dumps(r).lower(), r["local_code"])
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            code = r["local_code"].rsplit("-", 1)[0]
            self.assertIn(f"descriptor {DESCRIPTORS[code]}", loc, r["local_code"])
            self.assertIn(f"printed p.{PAGES[code]}.", loc, r["local_code"])
            self.assertEqual(r["scope"]["taxon"], "Zea mays L.", r["local_code"])
            if r["kind"] == "variable":
                for field in ("trait_ref", "method_ref", "scale_ref"):
                    ref = r["details"][field]
                    self.assertIn((ref["id"], ref["version"]), by_key, r["local_code"])
                    self.assertEqual(ref["id"].split("-")[0], r["id"].split("-")[0], r["local_code"])
                self.assertEqual(r["details"]["experimental_verification"], "none", r["local_code"])
            if r["kind"] == "trait":
                self.assertEqual(r["details"]["documentation_level"], "D2", r["local_code"])

    def test_scale_semantics_and_units(self):
        for code, (scale_type, unit, allowed) in EXPECTED_SCALES.items():
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], scale_type, code)
            if unit is not None:
                self.assertEqual(details["unit"], unit, code)
                self.assertEqual(details["value_domain"]["minimum"], 0, code)
                self.assertNotIn("allowed_values", details["value_domain"], code)
            else:
                self.assertNotIn("unit", details, code)
                self.assertEqual(details["value_domain"]["allowed_values"], allowed, code)
                if scale_type == "ordinal":
                    self.assertEqual(details["value_domain"]["allowed_values"], [3, 5, 7], code)

    def test_method_caveats_preserved(self):
        # Every method must disclose under-specified basis/landmark/scale caveats.
        for code in NEW_TRAITS:
            method = next(load(p) for p in BASE.glob(f"records/*-{code}-method.json"))
            self.assertTrue(method["details"].get("procedure"), code)
            self.assertTrue(method["details"].get("sampling_unit"), code)
            self.assertTrue(method["details"].get("assumptions"), code)
            self.assertTrue(any("declare" in a.lower() for a in method["details"]["assumptions"]), code)
        expected = {
            "foliage-1991": ["total leaf surface", "at least 20", "not linear"],
            "leaves-above-ear-1991": ["ear leaf", "counting rule", "6.1.1"],
            "tillering-index-1991": ["tiller", "more than 20", "tillers per plant"],
            "sheath-pubescence-1991": ["leaf sheath", "number of plants", "density ranks"],
            "tassel-type-1991": ["Fig. 1", "milk stage", "nominal"],
            "kernel-row-arrangement-1991": ["Fig. 2", "uppermost ear", "4.2.4"],
            "thousand-kernel-weight-1991": ["10% moisture", "1000 kernels", "12.5%"],
            "total-leaves-per-plant-1991": ["total number of leaves", "at least 20", "4.1.7"],
            "leaf-length-1991": ["ligule to apex", "subtending", "at least 20"],
            "leaf-width-1991": ["same leaf", "mid-way", "6.1.2"],
        }
        for code, needles in expected.items():
            text = json.dumps(
                next(load(p) for p in BASE.glob(f"records/*-{code}-method.json"))["details"]
            ).lower()
            for needle in needles:
                self.assertIn(needle.lower(), text, f"{code}: missing {needle!r}")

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
        self.assertGreaterEqual(total_records, 3278)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 136)
        self.assertEqual(report["sources_checked"], 8)
        self.assertTrue(any("PACK-EXPAND-019" in note for note in report["unresolved"]))
        self.assertTrue(any("sources_checked corrected from 7 to 8" in note for note in report["unresolved"]))
        self.assertIn("PACK-EXPAND-019", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        self.assertIn("PACK-EXPAND-019", (BASE / "README.md").read_text(encoding="utf-8"))
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-019 candidate additions", crosswalk)


if __name__ == "__main__":
    unittest.main()
