#!/usr/bin/env python3
"""PACK-EXPAND-018 regression tests: banana evaluation descriptor completion.

Offline/deterministic. Proves:
- the 64 pre-existing records are byte-unchanged;
- the pack reaches 25 distinct trait slugs / 100 records with the same two
  sources (no new source file);
- the 36 new records continue the ID/file sequences at suffixes 65-100,
  resolve their variable chains, and cite 1996 section 7 descriptors with
  the exact manual SHA-256;
- all nine scales are quantitative with the source's units (days, cm, mm, g,
  counts/leaves) and no invented ordinal states;
- section 7 context and under-specified methods are recorded as caveats;
- all packs remain at or above 16 slugs and programme records are
  append-only at or above the 018 snapshot total.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-018"
BASE = PHENO / "crops/banana/0.1.0"
MARKER = "PACK-EXPAND-018"
SHA = "ddf54efc27a3945a7e2900b60c0b32e581c56837b080aadeac7bce2e25cb1f1c"
SOURCE_ID = "c3250000-0000-4000-8000-000000000002"
NEW_TRAITS = {
    "planting-to-shooting-1996",
    "ratoon-crop-cycle-1996",
    "pseudostem-girth-1996",
    "following-ratoon-height-1996",
    "number-of-fruits-1996",
    "fruit-diameter-1996",
    "fruit-weight-1996",
    "living-leaves-at-flowering-1996",
    "living-leaves-at-harvest-1996",
}
EXPECTED_SCALES = {
    "planting-to-shooting-1996": ("integer", "days"),
    "ratoon-crop-cycle-1996": ("integer", "days"),
    "pseudostem-girth-1996": ("continuous", "cm"),
    "following-ratoon-height-1996": ("continuous", "cm"),
    "number-of-fruits-1996": ("integer", "fruits per bunch"),
    "fruit-diameter-1996": ("continuous", "mm"),
    "fruit-weight-1996": ("continuous", "g"),
    "living-leaves-at-flowering-1996": ("integer", "leaves"),
    "living-leaves-at-harvest-1996": ("integer", "leaves"),
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand018Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 018-era
        # assertions stay pinned to suffix <= 100.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 100)
        self.assertEqual(self.baseline["before_records"], 64)
        self.assertEqual(self.baseline["after_records"], 100)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 16)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 25)
        self.assertGreaterEqual(len(self.manifest["source_files"]), 2)
        slugs = {r["local_code"].removesuffix("-trait") for r in self.records if r["kind"] == "trait"}
        self.assertGreaterEqual(len(slugs), 25)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 36)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(65, 101)))
        self.assertEqual({r["local_code"].rsplit("-", 1)[0] for r in new}, NEW_TRAITS)
        new_rels = [
            rel for rel in self.manifest["record_files"]
            if MARKER in load(BASE / rel)["provenance"]["created_by"]
        ]
        self.assertEqual(len(new_rels), 36)
        for n, rel in zip(range(65, 101), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n:02d}-"), rel)

    def test_preexisting_records_byte_unchanged(self):
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(sha(BASE / rel), expected, f"{rel} changed")

    def test_source_metadata_unchanged(self):
        srcs = [load(BASE / rel) for rel in self.manifest["source_files"]]
        src = next(s for s in srcs if s["id"] == SOURCE_ID)
        self.assertEqual(src["sha256"], SHA)
        self.assertIn("1996", src["release"])
        self.assertEqual(src["licence_status"], "unverified")
        self.assertFalse(src["redistribution_allowed"])

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.records}
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"]:
                continue
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertEqual(r["source_ids"], [SOURCE_ID], r["local_code"])
            self.assertNotIn("review", r, r["local_code"])
            self.assertNotIn("approval", json.dumps(r).lower(), r["local_code"])
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            self.assertRegex(loc, r"descriptor 7\.(3|5|7|8|11|13|14|15|16),", r["local_code"])
            self.assertRegex(loc, r"printed p\.(49|50)\.", r["local_code"])
            self.assertEqual(r["scope"]["taxon"], "Musa spp.", r["local_code"])
            if r["kind"] == "variable":
                for field in ("trait_ref", "method_ref", "scale_ref"):
                    ref = r["details"][field]
                    self.assertIn((ref["id"], ref["version"]), by_key, r["local_code"])
                    self.assertEqual(ref["id"].split("-")[0], r["id"].split("-")[0], r["local_code"])
                self.assertEqual(r["details"]["experimental_verification"], "none", r["local_code"])

    def test_scale_semantics(self):
        for code, (scale_type, unit) in EXPECTED_SCALES.items():
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], scale_type, code)
            self.assertEqual(details["unit"], unit, code)
            self.assertEqual(details["value_domain"]["minimum"], 0, code)
            self.assertNotIn("allowed_values", details["value_domain"], code)

    def test_section7_method_caveats(self):
        for code in NEW_TRAITS:
            method = next(load(p) for p in BASE.glob(f"records/*-{code}-method.json"))
            text = json.dumps(method["details"]).lower()
            self.assertIn("cycle under evaluation", text, code)
            self.assertIn("number of plants evaluated", text, code)
            self.assertIn("mean and standard deviation", text, code)
        expected_caveats = {
            "planting-to-shooting-1996": ["first bract"],
            "ratoon-crop-cycle-1996": ["two successive harvests", "do not pool"],
            "pseudostem-girth-1996": ["1 m", "circumference or diameter"],
            "following-ratoon-height-1996": ["last leaf axil"],
            "number-of-fruits-1996": ["bunch-level"],
            "fruit-diameter-1996": ["central external fruit of the middle hand", "measurement axis"],
            "fruit-weight-1996": ["collective weight", "number of fruits"],
            "living-leaves-at-flowering-1996": ["living (functional)", "green-area threshold", "flowering"],
            "living-leaves-at-harvest-1996": ["living (functional)", "green-area threshold", "harvest"],
        }
        for code, needles in expected_caveats.items():
            method = next(load(p) for p in BASE.glob(f"records/*-{code}-method.json"))
            text = json.dumps(method["details"]).lower()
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
        self.assertGreaterEqual(total_records, 3238)

    def test_pack_report_and_locks(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 100)
        self.assertGreaterEqual(report["sources_checked"], 2)
        self.assertTrue(any("PACK-EXPAND-018" in note for note in report["unresolved"]))
        self.assertIn("PACK-EXPAND-018", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)


if __name__ == "__main__":
    unittest.main()
