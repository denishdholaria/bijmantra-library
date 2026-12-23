#!/usr/bin/env python3
"""PACK-EXPAND-021 regression tests: quinoa evaluation/stress completion.

Offline/deterministic. Proves:
- the 64 pre-existing records are byte-unchanged;
- the pack reaches 26 distinct trait slugs / 104 records with the same single
  source (no new source file);
- the 40 new records continue the ID/file sequences at suffixes 65-104,
  resolve their variable chains, and cite 2013 evaluation/stress descriptors
  with the exact manual SHA-256 and printed pages;
- ordinal, integer-day and continuous-%DW scales preserve source semantics;
- method and caveat records preserve unstated sample sizes, missing maturity
  criterion, saponin foam-test details, four-week drought rule and the
  section 9 susceptibility direction;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 021 snapshot total.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-021"
BASE = PHENO / "crops/quinoa/0.1.0"
MARKER = "PACK-EXPAND-021"
SHA = "ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d"
SOURCE_ID = "c3670000-0000-4000-8000-000000000001"
ID_PREFIX = "c3670001-0000-4000-8000-"
NEW_TRAITS = {
    "emergence-vigour-2013",
    "days-to-end-of-flowering-2013",
    "days-to-milk-stage-2013",
    "days-to-soft-dough-stage-2013",
    "days-to-50pct-physiological-maturity-2013",
    "saponin-effusion-2013",
    "seed-protein-content-2013",
    "reaction-to-frost-2013",
    "reaction-to-drought-2013",
    "reaction-to-hail-2013",
}
DESCRIPTORS = {
    "emergence-vigour-2013": "8.2",
    "days-to-end-of-flowering-2013": "8.6",
    "days-to-milk-stage-2013": "8.7",
    "days-to-soft-dough-stage-2013": "8.8",
    "days-to-50pct-physiological-maturity-2013": "8.9",
    "saponin-effusion-2013": "8.11",
    "seed-protein-content-2013": "8.13",
    "reaction-to-frost-2013": "9.1",
    "reaction-to-drought-2013": "9.3",
    "reaction-to-hail-2013": "9.5",
}
PAGES = {
    "emergence-vigour-2013": "37",
    "days-to-end-of-flowering-2013": "37",
    "days-to-milk-stage-2013": "37",
    "days-to-soft-dough-stage-2013": "37",
    "days-to-50pct-physiological-maturity-2013": "37",
    "saponin-effusion-2013": "38",
    "seed-protein-content-2013": "38",
    "reaction-to-frost-2013": "39",
    "reaction-to-drought-2013": "39",
    "reaction-to-hail-2013": "39",
}
ORDINAL_SCALES = {
    "emergence-vigour-2013": [1, 2, 3],
    "saponin-effusion-2013": [0, 3, 5, 7],
    "reaction-to-frost-2013": [1, 3, 5, 7, 9],
    "reaction-to-drought-2013": [1, 3, 5, 7, 9],
    "reaction-to-hail-2013": [1, 3, 5, 7, 9],
}
INTEGER_DAY_SCALES = {
    "days-to-end-of-flowering-2013",
    "days-to-milk-stage-2013",
    "days-to-soft-dough-stage-2013",
    "days-to-50pct-physiological-maturity-2013",
}
CONTINUOUS_SCALES = {"seed-protein-content-2013": ("% DW", 0, 100)}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand021Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 021-era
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
        self.assertTrue(all(r["namespace"] == "bm-quinoa-wave3" for r in new))
        self.assertEqual({r["local_code"].rsplit("-", 1)[0] for r in new}, NEW_TRAITS)
        for code in NEW_TRAITS:
            self.assertTrue(code.endswith("-2013"), code)
            self.assertIn(code, slugs, code)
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
        self.assertEqual(
            src["release"],
            "IPGRI quinoa descriptors book (descriptor numbering as printed)",
        )
        self.assertEqual(src["licence_status"], "unverified")
        self.assertFalse(src["redistribution_allowed"])
        self.assertIn("10568/69165", self.baseline["source"]["retrieved_via"])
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
            self.assertEqual(r["provenance"]["source_release"], "2013", r["local_code"])
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            self.assertIn("sha256", loc, r["local_code"])
            self.assertIn("Descriptors for quinoa", loc, r["local_code"])
            self.assertIn("2013", loc, r["local_code"])
            code = r["local_code"].rsplit("-", 1)[0]
            self.assertIn(f"descriptor {DESCRIPTORS[code]}", loc, r["local_code"])
            self.assertIn(f"printed p.{PAGES[code]}", loc, r["local_code"])
            if DESCRIPTORS[code].startswith("9."):
                self.assertIn("section 9 susceptibility scale printed p.38", loc)
            self.assertEqual(r["scope"]["taxon"], "Chenopodium quinoa Willd.", r["local_code"])
            if r["kind"] == "variable":
                for field in ("trait_ref", "method_ref", "scale_ref"):
                    ref = r["details"][field]
                    self.assertIn((ref["id"], ref["version"]), by_key, r["local_code"])
                    target = by_key[(ref["id"], ref["version"])]
                    self.assertEqual(
                        target["local_code"].rsplit("-", 1)[0],
                        code,
                        r["local_code"],
                    )
                self.assertEqual(
                    r["details"]["experimental_verification"], "none", r["local_code"]
                )
            if r["kind"] == "trait":
                self.assertEqual(r["details"]["documentation_level"], "D2", r["local_code"])

    def test_scale_semantics_and_units(self):
        for code, allowed in ORDINAL_SCALES.items():
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], "ordinal", code)
            self.assertNotIn("unit", details, code)
            self.assertEqual(details["value_domain"]["allowed_values"], allowed, code)
            self.assertTrue(details["value_domain"]["description"], code)
        for code in INTEGER_DAY_SCALES:
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], "integer", code)
            self.assertEqual(details["unit"], "days", code)
            self.assertEqual(details["value_domain"]["minimum"], 0, code)
            self.assertTrue(details["value_domain"]["description"], code)
            self.assertNotIn("allowed_values", details["value_domain"], code)
        for code, (unit, minimum, maximum) in CONTINUOUS_SCALES.items():
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], "continuous", code)
            self.assertEqual(details["unit"], unit, code)
            self.assertEqual(details["value_domain"]["minimum"], minimum, code)
            self.assertEqual(details["value_domain"]["maximum"], maximum, code)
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
            "emergence-vigour-2013": ["no sample size", "germination and emergence", "do not average"],
            "days-to-end-of-flowering-2013": ["100% of plants", "sowing date", "declare the plant population"],
            "days-to-milk-stage-2013": ["whitish liquid", "50% of plants", "which grain or tissue"],
            "days-to-soft-dough-stage-2013": ["soft dough appearance", "50% of plants", "operational definition"],
            "days-to-50pct-physiological-maturity-2013": ["no operational physiological-maturity criterion", "sowing date", "8.5"],
            "saponin-effusion-2013": ["eflusion of saponin", "0.5 g", "5 ml distilled water", "stirring time or speed", "8.10"],
            "seed-protein-content-2013": ["dry seed weight", "% dw", "nitrogen-to-protein", "8.14"],
            "reaction-to-frost-2013": ["natural conditions", "cold or warm season", "lower scores mean lower susceptibility", "controlled-environment"],
            "reaction-to-drought-2013": ["diurnal period", "at least four weeks", "lower scores mean lower susceptibility", "managed drought"],
            "reaction-to-hail-2013": ["natural conditions", "hail event/date", "lower scores mean lower susceptibility", "simulated-hail"],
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
        self.assertGreaterEqual(total_records, 3358)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 104)
        self.assertEqual(report["sources_checked"], 1)
        self.assertIn("abiotic-stress", report["coverage_domains"])
        self.assertTrue(any("PACK-EXPAND-021" in note for note in report["unresolved"]))
        self.assertTrue(
            any("legacy local_code year token" in note for note in report["unresolved"])
        )
        self.assertIn("PACK-EXPAND-021", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-021", readme)
        # Append-only: later missions may grow the record/trait totals.
        self.assertRegex(readme, r"holds \d+ records across \d+ trait slugs")
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-021 candidate additions", crosswalk)


if __name__ == "__main__":
    unittest.main()
