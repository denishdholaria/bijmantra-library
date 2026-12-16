#!/usr/bin/env python3
"""PACK-EXPAND-017 regression tests: sweetpotato boiled-root sensory completion.

Offline/deterministic. Proves:
- the 96 pre-existing records are byte-unchanged;
- the pack reaches 28 distinct trait slugs / 112 records with the same 1991
  full-manual source (no new source file);
- the 16 new records continue the ID/file sequences, resolve their variable
  chains, and cite descriptor 6.2.9.x with the exact manual SHA-256;
- the four sensory scales keep the source's ordinal/nominal structure and
  have no invented units;
- the boiling/panel protocol and the nominal-aggregation caveat are recorded;
- all packs remain at or above the 16-slug threshold and programme records
  are append-only at or above the 017 snapshot total.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-017"
BASE = PHENO / "crops/sweetpotato/0.1.0"
MARKER = "PACK-EXPAND-017"
SHA = "c03a5edf03c0bec726b82ce591af00c1f8daa761685b6c9adf23d4f8de3bd28f"
NEW_TRAITS = {
    "boiled-storage-root-consistency-1991",
    "boiled-storage-root-undesirable-colour-1991",
    "boiled-storage-root-flesh-texture-1991",
    "boiled-storage-root-flesh-sweetness-1991",
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand017Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 017 era
        # must still be exactly 112 records with the same 16 new records.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 112)
        self.assertEqual(self.baseline["before_records"], 96)
        self.assertEqual(self.baseline["after_records"], 112)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 24)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 28)
        self.assertGreaterEqual(len(self.manifest["source_files"]), 2)
        slugs = {r["local_code"].removesuffix("-trait") for r in self.records if r["kind"] == "trait"}
        self.assertGreaterEqual(len(slugs), 28)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 16)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(97, 113)))
        self.assertEqual({r["local_code"].rsplit("-", 1)[0] for r in new}, NEW_TRAITS)
        new_rels = [
            rel for rel in self.manifest["record_files"]
            if MARKER in load(BASE / rel)["provenance"]["created_by"]
        ]
        self.assertEqual(len(new_rels), 16)
        for n, rel in zip(range(97, 113), new_rels):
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
            self.assertRegex(loc, r"descriptor 6\.2\.9\.[1-4]", r["local_code"])
            self.assertEqual(r["scope"]["stage"], "boiled storage root", r["local_code"])
            self.assertNotIn("approval", json.dumps(r).lower(), r["local_code"])
            if r["kind"] == "variable":
                for field in ("trait_ref", "method_ref", "scale_ref"):
                    ref = r["details"][field]
                    self.assertIn((ref["id"], ref["version"]), by_key, r["local_code"])
                    self.assertEqual(ref["id"].split("-")[0], r["id"].split("-")[0], r["local_code"])

    def test_scale_semantics(self):
        expected = {
            "boiled-storage-root-consistency-1991": ("ordinal", list(range(1, 10))),
            "boiled-storage-root-undesirable-colour-1991": ("nominal", list(range(0, 10))),
            "boiled-storage-root-flesh-texture-1991": ("ordinal", [1, 3, 5, 7, 9]),
            "boiled-storage-root-flesh-sweetness-1991": ("ordinal", [1, 3, 5, 7]),
        }
        for code, (scale_type, allowed) in expected.items():
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], scale_type, code)
            self.assertEqual(details["value_domain"]["allowed_values"], allowed, code)
            self.assertNotIn("unit", details, code)

    def test_sensory_method_caveats(self):
        for code in NEW_TRAITS:
            method = next(load(p) for p in BASE.glob(f"records/*-{code}-method.json"))
            details = method["details"]
            text = json.dumps(details).lower()
            self.assertIn("boil", text, code)
            self.assertIn("at least three", text, code)
            self.assertIn("declare", text, code)
        colour = next(load(p) for p in BASE.glob("records/*-boiled-storage-root-undesirable-colour-1991-method.json"))
        colour_text = json.dumps(colour["details"]).lower()
        self.assertIn("nominal", colour_text)
        self.assertIn("modal", colour_text)
        self.assertIn("do not compute a mean", colour_text)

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
        self.assertGreaterEqual(total_records, 3202)

    def test_pack_report_and_locks(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 112)
        self.assertGreaterEqual(report["sources_checked"], 2)
        for domain in ("quality", "nutrient", "postharvest"):
            self.assertIn(domain, report["coverage_domains"])
        self.assertTrue(any("PACK-EXPAND-017" in note for note in report["unresolved"]))
        self.assertIn("PACK-EXPAND-017", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)


if __name__ == "__main__":
    unittest.main()
