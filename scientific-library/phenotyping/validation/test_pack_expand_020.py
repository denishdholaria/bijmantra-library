#!/usr/bin/env python3
"""PACK-EXPAND-020 regression tests: grape evaluation descriptor completion.

Offline/deterministic. Proves:
- the 64 pre-existing records are byte-unchanged;
- the pack reaches 26 distinct trait slugs / 104 records with the same single
  source (no new source file);
- the 40 new records continue the ID/file sequences at suffixes 65-104,
  resolve their variable chains, and cite 1997 evaluation descriptors with the
  exact manual SHA-256 and printed pages;
- all ten scales are ordinal with the source's states and no invented unit;
- method and caveat records preserve under-specified thresholds, class gaps,
  3000 rpm centrifugation, maximum-sugar maturity and sampling rules;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 020 snapshot total.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-020"
BASE = PHENO / "crops/grape/0.1.0"
MARKER = "PACK-EXPAND-020"
SHA = "9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a"
SOURCE_ID = "c3560000-0000-4000-8000-000000000001"
ID_PREFIX = "c3560001-0000-4000-8000-"
NEW_TRAITS = {
    "bunch-length-1997",
    "berry-skin-thickness-1997",
    "berry-pedicel-length-1997",
    "berry-hilum-visibility-1997",
    "berry-must-yield-1997",
    "berry-full-maturity-stage-1997",
    "axillary-shoot-growth-1997",
    "shoot-internode-length-1997",
    "berry-set-percentage-1997",
    "single-bunch-weight-1997",
}
DESCRIPTORS = {
    "bunch-length-1997": "7.1.5",
    "berry-skin-thickness-1997": "7.1.6",
    "berry-pedicel-length-1997": "7.1.7",
    "berry-hilum-visibility-1997": "7.1.8",
    "berry-must-yield-1997": "7.1.9",
    "berry-full-maturity-stage-1997": "7.1.10",
    "axillary-shoot-growth-1997": "7.1.11",
    "shoot-internode-length-1997": "7.1.12",
    "berry-set-percentage-1997": "7.1.13",
    "single-bunch-weight-1997": "7.1.14",
}
PAGES = {
    "bunch-length-1997": "39",
    "berry-skin-thickness-1997": "40",
    "berry-pedicel-length-1997": "40",
    "berry-hilum-visibility-1997": "40",
    "berry-must-yield-1997": "40",
    "berry-full-maturity-stage-1997": "41",
    "axillary-shoot-growth-1997": "41",
    "shoot-internode-length-1997": "41",
    "berry-set-percentage-1997": "41",
    "single-bunch-weight-1997": "41",
}
EXPECTED_SCALES = {
    "bunch-length-1997": [1, 3, 5, 7, 9],
    "berry-skin-thickness-1997": [3, 5, 7],
    "berry-pedicel-length-1997": [3, 5, 7],
    "berry-hilum-visibility-1997": [1, 2, 3],
    "berry-must-yield-1997": [1, 2, 3, 4, 5],
    "berry-full-maturity-stage-1997": [1, 3, 5, 7, 9],
    "axillary-shoot-growth-1997": [1, 3, 5, 7, 9],
    "shoot-internode-length-1997": [1, 3, 5, 7, 9],
    "berry-set-percentage-1997": [1, 3, 5, 7, 9],
    "single-bunch-weight-1997": [1, 3, 5, 7, 9],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand020Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 020-era
        # assertions stay pinned to suffix <= 104.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 104)
        self.assertEqual(self.baseline["before_records"], 64)
        self.assertEqual(self.baseline["after_records"], 104)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 16)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 26)
        self.assertEqual(self.baseline["before_trait_records"], 16)
        self.assertEqual(self.baseline["after_trait_records"], 26)
        self.assertGreaterEqual(len(self.manifest["source_files"]), 1)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in self.records if r["kind"] == "trait"
        }
        self.assertGreaterEqual(len(slugs), 26)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(65, 105)))
        self.assertTrue(all(r["id"].startswith(ID_PREFIX) for r in new))
        self.assertTrue(all(r["namespace"] == "bm-grape-wave3" for r in new))
        self.assertEqual({r["local_code"].rsplit("-", 1)[0] for r in new}, NEW_TRAITS)
        new_rels = [
            rel for rel in self.manifest["record_files"]
            if MARKER in load(BASE / rel)["provenance"]["created_by"]
        ]
        self.assertEqual(len(new_rels), 40)
        for n, rel in zip(range(65, 105), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n:02d}-"), rel)

    def test_preexisting_records_byte_unchanged(self):
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(sha(BASE / rel), expected, f"{rel} changed")
        self.assertEqual(len(self.baseline["before_hashes"]), 64)

    def test_source_metadata_unchanged(self):
        srcs = [load(BASE / rel) for rel in self.manifest["source_files"]]
        src = next(s for s in srcs if s["id"] == SOURCE_ID)
        self.assertIn(SHA, src["evidence_locator"])
        self.assertEqual(src["release"], "1997")
        self.assertEqual(src["licence_status"], "unverified")
        self.assertFalse(src["redistribution_allowed"])
        self.assertEqual(
            self.baseline["source"]["retrieved_via"],
            "CGSPACE DSpace REST bitstream 23d2764b-dd2a-419e-b0b8-fd8ace0ed8c8 (item 10568/72784)",
        )
        self.assertTrue(self.baseline["source"]["sha_match"])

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
            self.assertEqual(r["provenance"]["source_release"], "1997", r["local_code"])
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            self.assertIn("sha256", loc, r["local_code"])
            self.assertIn("IPGRI Descriptors for Grapevine (1997)", loc, r["local_code"])
            code = r["local_code"].rsplit("-", 1)[0]
            self.assertIn(f"descriptor {DESCRIPTORS[code]}", loc, r["local_code"])
            self.assertIn(f"printed p.{PAGES[code]}.", loc, r["local_code"])
            self.assertEqual(r["scope"]["taxon"], "Vitis spp.", r["local_code"])
            self.assertEqual(r["scope"]["stage"], "89", r["local_code"])
            if r["kind"] == "variable":
                for field in ("trait_ref", "method_ref", "scale_ref"):
                    ref = r["details"][field]
                    self.assertIn((ref["id"], ref["version"]), by_key, r["local_code"])
                    self.assertEqual(
                        ref["id"].split("-")[0], r["id"].split("-")[0], r["local_code"]
                    )
                self.assertEqual(
                    r["details"]["experimental_verification"], "none", r["local_code"]
                )
            if r["kind"] == "trait":
                self.assertEqual(r["details"]["documentation_level"], "D2", r["local_code"])

    def test_scale_semantics_and_units(self):
        for code, allowed in EXPECTED_SCALES.items():
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], "ordinal", code)
            self.assertNotIn("unit", details, code)
            self.assertEqual(details["value_domain"]["allowed_values"], allowed, code)
            self.assertTrue(details["value_domain"]["description"], code)

    def test_method_caveats_preserved(self):
        for code in NEW_TRAITS:
            method = next(load(p) for p in BASE.glob(f"records/*-{code}-method.json"))
            self.assertTrue(method["details"].get("procedure"), code)
            self.assertTrue(method["details"].get("sampling_unit"), code)
            self.assertTrue(method["details"].get("assumptions"), code)
            self.assertTrue(
                any("declare" in a.lower() for a in method["details"]["assumptions"]),
                code,
            )
        expected = {
            "bunch-length-1997": ["no cm thresholds", "peduncle", "6.2.4", "6.2.2"],
            "berry-skin-thickness-1997": ["epidermis", "hypodermis", "Fig. 21", "about 100"],
            "berry-pedicel-length-1997": ["no mm thresholds", "6.2.4", "6.2.13"],
            "berry-hilum-visibility-1997": ["lighting", "10 plants"],
            "berry-must-yield-1997": ["3000 rpm", "without pedicels", "gaps"],
            "berry-full-maturity-stage-1997": ["maximum sugar content", "7.1.17", "7.1.4"],
            "axillary-shoot-growth-1997": ["2 cm", "middle third", "weighting"],
            "shoot-internode-length-1997": ["mm", "which internodes", "gaps"],
            "berry-set-percentage-1997": ["flowers per inflorescence", "gaps", "denominator"],
            "single-bunch-weight-1997": ["10 shoots", "7.1.15", "7.1.16", "weighing device"],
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
        self.assertGreaterEqual(total_records, 3318)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 104)
        self.assertEqual(report["sources_checked"], 1)
        self.assertTrue(any("PACK-EXPAND-020" in note for note in report["unresolved"]))
        self.assertTrue(
            any("source_release '2010'" in note for note in report["unresolved"])
        )
        self.assertIn("PACK-EXPAND-020", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        self.assertIn("PACK-EXPAND-020", (BASE / "README.md").read_text(encoding="utf-8"))
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-020 candidate additions", crosswalk)


if __name__ == "__main__":
    unittest.main()
